"""r4 independent checks for C5-HYB and C5-ADM (written from the statements, not from c5's library).
Held-out rule: every model here relaxes only the design effect; no liars and no false confessions are held on the
list and on the second answer. The second answer R is a known device applied to the true trait.
Parts:
 A. engine eps_list = min_design_effect(d, [NoLiars(), NoFalseConfessions()]) on the population list laws of
    c5's DGMs D0-D3 (c5 could not run the engine); eps_hyb recomputed by brute-force coupling LP per trait group.
 B. independent likelihood-ratio test (EM under the no-design-effect null vs saturated cells) of the full hybrid
    null: size under D0 and power against D1, D2 at b = 1 and b = 0.75.
 C. ACCG real data: admitter permutation chi-square and the stratified hybrid permutation test, own code
    (statistic via scipy chi2_contingency), directs-first only (D pre-treatment); Holm over the 10 directs-first
    admitter cells; placebo splits of control arms with an independent seed and more splits.
"""
import os, sys, json
import numpy as np, pandas as pd
from scipy.stats import chi2 as CHI2, binom
from scipy.optimize import linprog
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(W, 'sandbox/fields/list_experiments/pipeline'))
sys.path.insert(0, os.path.join(W, 'sandbox/bounds'))
import listlp as L
from runstamp import Run

DD = "/mnt/project-files/list-idea-agents/round5/seed/data/"
FILES = {"main": DD + "accg15_main.csv", "replication": DD + "accg15_replication.csv"}
J = 4
PART = sys.argv[1] if len(sys.argv) > 1 else "ABC"
REPS = int(sys.argv[2]) if len(sys.argv) > 2 else 1000


def kernel(kind, f):
    K = np.eye(J + 1)
    if kind == 'none':
        return K
    K = np.zeros((J + 1, J + 1))
    for y in range(J + 1):
        if kind == 'down' and y >= 1:
            K[y, y - 1] = f; K[y, y] = 1 - f
        elif kind == 'up' and y < J:
            K[y, y + 1] = f; K[y, y] = 1 - f
        elif kind == 'spread' and 0 < y < J:
            K[y, y - 1] = K[y, y + 1] = f / 2; K[y, y] = 1 - f
        else:
            K[y, y] = 1
    return K


def dgm(name):
    pi, t0, dt = 0.3, .45, .1
    k0, k1 = kernel('none', 0), kernel('none', 0)
    if name == 'D0b':
        pi, t0 = 0.1, 0.2
    if name == 'D1':
        k1 = kernel('down', 0.3)
        p0 = binom.pmf(np.arange(J + 1), J, t0); p1 = binom.pmf(np.arange(J + 1), J, t0 + dt)
        # f' so that E[Y1] = E[Y0]: holders lose 0.3*pi*P(Y0>=1|Z=1); non-holders gain f'(1-pi)P(Y0<=J-1|Z=0)
        fp = 0.3 * pi * (1 - p1[0]) / ((1 - pi) * (1 - p0[J]))
        k0 = kernel('up', fp)
    if name == 'D2':
        k1 = kernel('spread', 0.4)
    if name == 'D3':
        k1 = kernel('down', 0.3)
    P = [binom.pmf(np.arange(J + 1), J, t0 + dt * z) for z in (0, 1)]
    joint = [(1 - pi if z == 0 else pi) * P[z][:, None] * (k0 if z == 0 else k1) for z in (0, 1)]
    return pi, joint


def list_law(joint):
    q0 = joint[0].sum(1) + joint[1].sum(1)
    q1 = np.zeros(J + 2); q1[:J + 1] += joint[0].sum(0); q1[1:] += joint[1].sum(0)
    return q0, q1


def min_coupling(a, b):
    """min P(Y1 != Y0) over couplings with marginals a (Y0) and b (Y1), by LP (independent of the TV formula)."""
    n = len(a); c = np.ones((n, n)) - np.eye(n)
    Aeq = []; beq = []
    for i in range(n):
        r = np.zeros((n, n)); r[i, :] = 1; Aeq.append(r.ravel()); beq.append(a[i])
    for j in range(n):
        r = np.zeros((n, n)); r[:, j] = 1; Aeq.append(r.ravel()); beq.append(b[j])
    return linprog(c.ravel(), A_eq=np.array(Aeq), b_eq=beq, bounds=(0, None), method='highs').fun


def partA():
    out = {}
    for name in ('D0', 'D0b', 'D1', 'D2', 'D3'):
        pi, joint = dgm(name)
        q0, q1 = list_law(joint)
        d = L.ListData(J, q0.tolist(), q1.tolist(), True, name)
        eps_list = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
        eps_hyb = sum(min_coupling(P.sum(1), P.sum(0)) for P in joint)
        bi = L.blair_imai_shares(d)
        ys = np.arange(J + 1)
        deltas = [float((P * (ys[None, :] - ys[:, None])).sum()) for P in joint]
        out[name] = dict(eps_list_engine=float(eps_list), eps_hyb_LP=float(eps_hyb), min_bi=float(min(bi.values())),
                         Delta0=deltas[0], Delta1=deltas[1], dim_bias=float(np.arange(J + 2) @ q1 - ys @ q0 - pi))
    return out


def sample(joint, pi, n, a, b, rng):
    flat = np.concatenate([joint[0].ravel(), joint[1].ravel()])
    idx = rng.choice(len(flat), size=n, p=flat / flat.sum())
    z = idx // ((J + 1) ** 2); rem = idx % ((J + 1) ** 2); y0 = rem // (J + 1); y1 = rem % (J + 1)
    T = np.zeros(n, int); T[rng.permutation(n)[:n // 2]] = 1
    Y = np.where(T == 1, y1 + z, y0)
    R = (rng.random(n) < a + b * z).astype(int)
    return Y, R, T


def lr_test(Y, R, T, a, b, iters=400):
    """LR of the no-design-effect null (latent p(y0, z), pooled across arms) against saturated arm cells."""
    n = [np.zeros((J + 2, 2)), np.zeros((J + 2, 2))]
    for t in (0, 1):
        m = T == t
        np.add.at(n[t], (Y[m], R[m]), 1)
    pr = np.array([[1 - a, a], [1 - a - b, a + b]])  # pr[z, r]
    p = np.full((J + 1, 2), 1 / (2 * (J + 1)))
    for _ in range(iters):
        ex = np.zeros((J + 1, 2))
        for y in range(J + 1):  # control cell (y, r): z posterior
            for r in (0, 1):
                w = p[y, :] * pr[:, r]
                if w.sum() > 0: ex[y] += n[0][y, r] * w / w.sum()
        for y in range(J + 2):  # treated cell (y, r): z=0 -> y0 = y ; z=1 -> y0 = y-1
            for r in (0, 1):
                w = np.array([p[y, 0] * pr[0, r] if y <= J else 0.0, p[y - 1, 1] * pr[1, r] if y >= 1 else 0.0])
                if w.sum() > 0:
                    w = w / w.sum()
                    if y <= J: ex[y, 0] += n[1][y, r] * w[0]
                    if y >= 1: ex[y - 1, 1] += n[1][y, r] * w[1]
        p = ex / ex.sum()
    ll0 = 0.0
    for y in range(J + 1):
        for r in (0, 1):
            pc = p[y, 0] * pr[0, r] + p[y, 1] * pr[1, r]
            if n[0][y, r] > 0: ll0 += n[0][y, r] * np.log(pc)
    for y in range(J + 2):
        for r in (0, 1):
            pc = (p[y, 0] * pr[0, r] if y <= J else 0) + (p[y - 1, 1] * pr[1, r] if y >= 1 else 0)
            if n[1][y, r] > 0: ll0 += n[1][y, r] * np.log(max(pc, 1e-300))
    ll1 = sum((c[c > 0] * np.log(c[c > 0] / c.sum())).sum() for c in n)
    df = 9 if b == 1 else 11
    st = 2 * (ll1 - ll0)
    return st, CHI2.sf(st, df)


def partB(rng):
    rows = []
    cells = [('D0', 1.0, 2000), ('D0', .75, 2000), ('D0b', .75, 4000), ('D1', 1.0, 2000), ('D1', .75, 4000),
             ('D2', 1.0, 4000), ('D2', .75, 4000), ('D3', 1.0, 2000)]
    for name, b, n in cells:
        a = (1 - b) / 2
        pi, joint = dgm(name)
        rej = 0
        for r in range(REPS):
            Y, R, T = sample(joint, pi, n, a, b, rng)
            rej += lr_test(Y, R, T, a, b)[1] < .05
        p = rej / REPS
        rows.append(dict(dgm=name, b=b, n=n, lr_reject=p, mcse=float(np.sqrt(p * (1 - p) / REPS)), reps=REPS))
        print(rows[-1], flush=True)
    return rows


def chi2_stat(w, t):
    """Pearson chi-square of the W x T table (numpy; categories with zero total dropped)."""
    _, wi = np.unique(w, return_inverse=True)
    k = wi.max() + 1
    tab = np.stack([np.bincount(wi[t == 0], minlength=k), np.bincount(wi[t == 1], minlength=k)], 1).astype(float)
    if (tab.sum(0) == 0).any() or k < 2: return 0.0
    e = tab.sum(1, keepdims=True) * tab.sum(0, keepdims=True) / tab.sum()
    return float(((tab - e) ** 2 / e).sum())


def perm_p(strata, Bp, rng):
    """strata: list of (w, t). Sum of stratum chi-squares; T permuted within strata."""
    obs = sum(chi2_stat(w, t) for w, t in strata)
    cnt = 0
    for _ in range(Bp):
        s = sum(chi2_stat(w, rng.permutation(t)) for w, t in strata)
        cnt += s >= obs - 1e-9
    return obs, (1 + cnt) / (Bp + 1)


def holm(p):
    p = np.asarray(p); o = np.argsort(p); m = len(p); adj = np.empty(m); run = 0
    for i, k in enumerate(o):
        run = max(run, (m - i) * p[k]); adj[k] = min(1, run)
    return adj


def partC(rng):
    JS = {1: 4, 2: 3, 3: 4, 4: 3, 5: 4}
    adm, hyb, plc = [], [], []
    for wave, path in FILES.items():
        d = pd.read_csv(path).dropna(); g = d[d.directsfirst == 1]
        for j, Jj in JS.items():
            D = g[f"direct{j}"].values.astype(int); T = g[f"list{j}treat"].values.astype(int)
            Y = g[f"list{j}N"].values.astype(int)
            m = D == 1
            Bp = 4000
            o, p = perm_p([((Y - T)[m], T[m])], Bp, rng)
            adm.append(dict(wave=wave, item=j, chi2=o, p=p, B=Bp))
            if j in (1, 2, 5):
                Wf = Y - T * D
                o2, p2 = perm_p([(Wf[D == s], T[D == s]) for s in (0, 1)], 2000, rng)
                hyb.append(dict(wave=wave, item=j, chi2=o2, p=p2, B=2000))
            # placebo: control arm split at random, D added to pseudo-treated -> test statistic on Yc by split
            c = T == 0; Yc, Dc = Y[c], D[c]
            rf = ra = 0; S = 100
            for s in range(S):
                Tp = np.zeros(len(Yc), int); Tp[rng.permutation(len(Yc))[:len(Yc) // 2]] = 1
                Yp = Yc + Tp * Dc
                rf += perm_p([((Yp - Tp * Dc)[Dc == z], Tp[Dc == z]) for z in (0, 1)], 199, rng)[1] < .05
                ra += perm_p([((Yp - Tp)[Dc == 1], Tp[Dc == 1])], 199, rng)[1] < .05
            plc.append(dict(wave=wave, item=j, splits=S, full_reject=rf / S, adm_reject=ra / S))
            print(adm[-1], plc[-1], flush=True)
    h = holm([r['p'] for r in adm])
    for r, x in zip(adm, h): r['holm10_directs_first'] = float(x)
    for fam in [hyb]:
        hh = holm([r['p'] for r in fam])
        for r, x in zip(fam, hh): r['holm6'] = float(x)
    return dict(admitter_directs_first=adm, hybrid_primary=hyb, placebo=plc,
                placebo_full_mean=float(np.mean([r['full_reject'] for r in plc])),
                placebo_adm_mean=float(np.mean([r['adm_reject'] for r in plc])))


with Run(__file__, data=list(FILES.values()), seed=4404, root=os.path.join(W, 'c5check/results')) as run:
    rng = np.random.default_rng(4404)
    if 'A' in PART:
        a = partA(); run.save('partA_population.json', a); print(json.dumps(a, indent=1))
    if 'B' in PART:
        run.save('partB_lr.json', partB(rng))
    if 'C' in PART:
        run.save('partC_real.json', partC(rng))
    print(run.dir)
