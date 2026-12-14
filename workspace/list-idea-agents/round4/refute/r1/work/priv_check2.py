"""r1 B1-PRIV, part 2 (independent of b1/scripts):
A. frontier among laws CERTIFIED positively dependent (Var(Y) > mu(1-mu/J) >= sum_j p_j(1-p_j), so the sum of
   pairwise item covariances is > 0) vs the PB frontier from priv_check.py run b0fc258d: does 'negatively dependent
   items are necessary' hold?
B. 'independent within respondent' (conditional independence given the respondent) vs population independence.
C. bootstrap 95% lower bound of the variance ratio for the five flagged arms (independent seed per arm).
D. size of the audit rule at Bin(J,1/2) (the unique PB law with gap 0 at delta = 2^-J), each arm's n,
   independent seed per arm, PB frontier for delta < 2^-J: J=3 closed form (eps_PB = eps_dep for delta <= 1/8,
   b1's claim, reproduced in run b0fc258d), J=4 interpolated from an own differential-evolution grid.
No list assumptions are relaxed here (control arm only)."""
import os, sys, json, zlib
import numpy as np
from scipy.optimize import linprog, brentq, differential_evolution
from scipy.stats import betabinom
R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, R4 + "/sandbox/fields/list_experiments/pipeline")
import listdata as D
from runstamp import Run
HERE = os.path.dirname(os.path.abspath(__file__))
PRIOR = HERE + "/results/20261213T212543747105Z-b0fc258d/priv_check.json"

def pb(p):
    J = len(p); q = np.zeros(J + 1); q[0] = 1.0
    for pj in p:
        q[1:] = q[1:] * (1 - pj) + q[:-1] * pj; q[0] *= (1 - pj)
    return q

def eps(q):
    q = np.asarray(q, float)
    if np.any(q <= 0): return np.inf
    return float(np.max(np.abs(np.diff(np.log(q)))))

def eps_dep(J, d):
    f = lambda k: d * sum(k ** min(y, J - y) for y in range(J + 1)) - 1
    if f(1.0) >= 0: return 0.0
    return float(np.log(brentq(f, 1.0, 1e6)))

def feas_pos(J, d, k, mu, margin=1e-6):
    y = np.arange(J + 1); A = []; b = []
    for i in range(1, J + 1):
        r = np.zeros(J + 1); r[i - 1] = 1; r[i] = -k; A.append(r); b.append(0)
        r = np.zeros(J + 1); r[i] = 1; r[i - 1] = -k; A.append(r); b.append(0)
    A.append(-(y ** 2).astype(float)); b.append(-(mu ** 2 + mu * (1 - mu / J) + margin))
    bounds = [(0, None)] * (J + 1); bounds[0] = (0, d); bounds[J] = (0, d)
    r = linprog(np.zeros(J + 1), A_ub=np.array(A), b_ub=b, A_eq=np.vstack([np.ones(J + 1), y]), b_eq=[1, mu],
                bounds=bounds, method="highs")
    return r.status == 0, (r.x if r.status == 0 else None)

def eps_pos(J, d):
    best = (np.inf, None, None)
    for mu in np.linspace(0.05, J - 0.05, 4 * 40 + 1):
        lo, hi = 0.0, 12.0
        ok, _ = feas_pos(J, d, np.exp(hi), mu)
        if not ok: continue
        for _ in range(45):
            m = (lo + hi) / 2
            if feas_pos(J, d, np.exp(m), mu)[0]: hi = m
            else: lo = m
        if hi < best[0]: best = (hi, mu, feas_pos(J, d, np.exp(hi), mu)[1])
    return best

def eps_pb_min(J, d, seed):
    if d >= 2.0 ** -J: return float(np.log(J))
    def obj(x):
        q = pb(x); pen = max(0, np.log(q[0] / d)) + max(0, np.log(q[J] / d))
        return eps(q) + 1e3 * pen
    best = np.inf
    for s in range(3):
        r = differential_evolution(obj, [(1e-5, 1 - 1e-5)] * J, seed=seed + s, tol=1e-12, maxiter=3000, polish=True)
        q = pb(r.x)
        if q[0] <= d * (1 + 1e-6) and q[J] <= d * (1 + 1e-6): best = min(best, eps(q))
    return best

def seed_of(key, tag):
    return zlib.crc32(f"{key}|{tag}".encode())

out = {}
with Run(__file__, data=[R4 + "/sandbox/bounds/data/lists.json", PRIOR], seed="crc32(key|tag) per arm",
         root=HERE + "/results") as run:
    prior = json.load(open(PRIOR))["T3_frontier_cost"]
    # A
    A = {}
    for J in ("3", "4", "5"):
        rows = []
        for r in prior[J]:
            d = r["delta"]; e, mu, q = eps_pos(int(J), d)
            rows.append(dict(delta=d, eps_dep=r["eps_dep"], eps_pb=r["eps_pb"], eps_posdep=e, mu=mu,
                             q=None if q is None else np.round(q, 5).tolist(),
                             posdep_beats_pb=bool(e < r["eps_pb"] - 1e-6)))
        A[J] = rows
    out["A_posdep_frontier"] = A
    # B
    B = {}
    for J in (3, 4, 5):
        q = betabinom.pmf(np.arange(J + 1), J, 1, 1)
        B[f"uniform_J{J}"] = dict(model="items i.i.d. Bernoulli(U) given respondent propensity U ~ U(0,1): independent within respondent",
                                  q=q.tolist(), eps_int=eps(q), logJ=float(np.log(J)))
    two = 0.5 * pb([.8] * 4) + 0.5 * pb([.2] * 4)
    B["two_class_J4"] = dict(model="half the respondents p=(.8,.8,.8,.8), half p=(.2,.2,.2,.2); independent within respondent",
                             q=two.tolist(), eps_int=eps(two), logJ=float(np.log(4)))
    B["note"] = "a point mass at k is PB(1,..,1,0,..,0), so mixtures of PB laws (within-respondent independence) are all laws on 0..J"
    out["B_within_respondent"] = B
    # C and D
    flagged = ["AALL1", "AMJ14_2", "BIL14", "FGMR16_2", "RTF10"]
    grid = {}
    for J in (4,):
        ds = np.exp(np.linspace(np.log(1e-3), np.log(2.0 ** -J), 14))
        grid[J] = (ds, np.array([eps_pb_min(J, d, 101) for d in ds]))
    out["D_frontier_grid_J4"] = dict(delta=grid[4][0].tolist(), eps_pb=grid[4][1].tolist())
    def thr(J, d):
        d = np.asarray(d, float); t = np.full(d.shape, np.log(J))
        sm = d < 2.0 ** -J
        if J == 3:
            t[sm] = [eps_dep(3, x) if x > 0 else np.inf for x in d[sm]]
        else:
            ds, es = grid[J]
            t[sm] = np.where(d[sm] < ds[0], np.inf, np.interp(np.log(np.clip(d[sm], ds[0], None)), np.log(ds), es))
        return t
    def epsv(Q):
        with np.errstate(divide="ignore"):
            L = np.log(Q)
        e = np.max(np.abs(np.diff(L, axis=1)), axis=1)
        e[np.any(Q <= 0, axis=1)] = np.inf
        return e
    def rule(n_counts, rng, B=400):
        N = n_counts.sum(); J = len(n_counts) - 1
        bs = rng.multinomial(N, n_counts / N, size=B) / N
        g = epsv(bs) - thr(J, np.maximum(bs[:, 0], bs[:, J]))
        g = np.where(np.isnan(g), np.inf, g)
        return np.quantile(g, 0.95) < 0
    C = {}; Dsz = []; seen = set()
    for k in D.datasets():
        raw = D.load(k, "raw"); cid = raw["meta"]["control_arm_id"]
        if cid in seen: continue
        seen.add(cid)
        n = np.array(raw["n0"]); J = raw["J"]; N = int(n.sum()); y = np.arange(J + 1)
        if k in flagged:
            rng = np.random.default_rng(seed_of(k, "varratio"))
            bs = rng.multinomial(N, n / N, size=4000) / N
            mu = bs @ y; var = bs @ (y ** 2) - mu ** 2; vr = var / (mu * (1 - mu / J))
            q = n / N; m0 = q @ y
            C[k] = dict(var_ratio=float((q @ y ** 2 - m0 ** 2) / (m0 * (1 - m0 / J))), lower95=float(np.quantile(vr, 0.05)),
                        rule_rejects_real=bool(rule(n, np.random.default_rng(seed_of(k, "realrule")), B=2000)))
        rng = np.random.default_rng(seed_of(k, "size"))
        q0 = pb([0.5] * J); reps = 300
        rej = sum(rule(rng.multinomial(N, q0), rng) for _ in range(reps))
        Dsz.append(dict(key=k, J=J, n=N, reps=reps, rate=rej / reps))
    out["C_flagged_var_ratio"] = C
    out["D_size_at_Bin_J_half"] = Dsz
    out["D_summary"] = dict(max_rate=max(r["rate"] for r in Dsz), mean_rate=float(np.mean([r["rate"] for r in Dsz])))
    run.save("priv_check2.json", out)
    print(json.dumps({J: [(round(r["delta"], 4), round(r["eps_pb"], 3), round(r["eps_posdep"], 3), r["posdep_beats_pb"]) for r in v] for J, v in A.items()}, indent=0))
    print(json.dumps(B, indent=0)[:800]); print(json.dumps(C, indent=0)); print(out["D_summary"])
