"""c2 real data. Respondent files in seed/data loaded with pandas (they are not in listdata).
AMJ 2013 wave 2, list 4 (impossible event) and ACCG 2015 non-sensitive lists 1, 2, 5 (main + replication),
with the direct answer as individual truth of the added item. Reading A unless a block says reading B."""
import os, sys, math
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/sandbox/fields/list_experiments/pipeline")
from runstamp import Run
D = "/mnt/project-files/list-idea-agents/round5/seed/data/"


def binom_cdf(x, n, p):
    if p <= 0: return 1.0
    if p >= 1: return 0.0 if x < n else 1.0
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p)) for i in range(x + 1))


def cp_lower(x, n, alpha=0.05):  # one-sided Clopper-Pearson lower bound
    if x == 0: return 0.0
    lo, hi = 0.0, x / n
    for _ in range(100):
        m = (lo + hi) / 2
        if 1 - binom_cdf(x - 1, n, m) < alpha: lo = m
        else: hi = m
    return lo


def cp_upper(x, n, alpha=0.05):
    if x == n: return 1.0
    lo, hi = x / n, 1.0
    for _ in range(100):
        m = (lo + hi) / 2
        if binom_cdf(x, n, m) < alpha: hi = m
        else: lo = m
    return hi


def p2(z):
    return math.erfc(abs(z) / math.sqrt(2))


def holm(ps):
    o = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(o):
        run = max(run, min(1, (m - r) * ps[i])); adj[i] = run
    return adj.tolist()


def amj(rng):
    d = pd.read_csv(D + "amj13_wave2.csv")
    J = 4; t = d.list4treat == 1; y = d.list4N.astype(int)
    out = {}
    top = d[y == J + 1]
    out["reproduce_ahlquist2018"] = dict(n_at_5=int(len(top)), also_5_on_list1=int((top.list1N == 5).sum()),
                                        published="37 respondents at 5; 9 of 37 also at 5 on voter impersonation (Ahlquist 2018 PA)")
    nT = int(t.sum()); x = int(((y == J + 1) & t).sum())
    out["readingA_support_check"] = dict(n_treated=nT, n_at_J_plus_1=x, share=x / nT, cp_lower_95_one_sided=cp_lower(x, nT),
                                        cp_upper_95_one_sided=cp_upper(x, nT),
                                        control_at_J_plus_1=int(((y == J + 1) & ~t).sum()))
    # by position of the impossible item (1..5): J+1 share, permutation test of homogeneity (one test)
    tt = d[t]; pos = tt.list4sens_pos.values; hit = (tt.list4N.values == J + 1).astype(float)
    by = {int(p): dict(n=int((pos == p).sum()), at_J1=int(hit[pos == p].sum())) for p in range(1, 6)}
    def chi(h, p):
        e = h.mean(); s = 0
        for q in range(1, 6):
            m = p == q; nq = m.sum(); o = h[m].sum(); ex = nq * e
            s += (o - ex) ** 2 / ex + ((nq - o) - (nq - ex)) ** 2 / (nq - ex)
        return s
    c0 = chi(hit, pos); perm = np.array([chi(hit, rng.permutation(pos)) for _ in range(20000)])
    out["by_position"] = dict(counts=by, chi2=c0, perm_p=float((perm >= c0).mean()), n_perm=20000)
    byo = {int(o): dict(n=int((tt.order == o).sum()), at_J1=int(hit[(tt.order == o).values].sum())) for o in (1, 2)}
    out["by_block_order"] = byo
    # Reading B (separate model): no design effect held; the impossible item's count is a false confession.
    yc = y[~t].values; yp = y[t].values
    def readB(yc, yp):
        qc = np.bincount(yc, minlength=J + 2)[:J + 1] / len(yc)
        Fc = np.cumsum(qc); Fp = np.cumsum(np.bincount(yp, minlength=J + 2) / len(yp))[:J + 1]
        g = Fc - Fp  # P(X = y, F = 1) under reading B
        return yp.mean() - yc.mean(), g, qc
    dim, g, qc = readB(yc, yp)
    B = []
    for _ in range(4000):
        a = rng.choice(yc, len(yc)); b = rng.choice(yp, len(yp)); dm, gg, qq = readB(a, b)
        B.append([dm, gg[J] / qq[J] if qq[J] > 0 else np.nan, gg[:J - 1].sum() / qq[:J - 1].sum()])
    B = np.array(B)
    out["readingB_no_DE"] = dict(
        false_confession_share=float(dim), fc_ci95=np.nanpercentile(B[:, 0], [2.5, 97.5]).tolist(),
        fc_rate_given_X_eq_J=float(g[J] / qc[J]), ci95_X_eq_J=np.nanpercentile(B[:, 1], [2.5, 97.5]).tolist(),
        fc_rate_given_X_le_J_minus_2=float(g[:J - 1].sum() / qc[:J - 1].sum()), ci95_X_le_J_minus_2=np.nanpercentile(B[:, 2], [2.5, 97.5]).tolist(),
        inequalities_violated_in_point_estimates=int((g < -1e-12).sum() + (g > qc + 1e-12).sum()), n_inequalities=2 * (J + 1),
        P_X_eq_y_and_F=g.tolist(), q_control=qc.tolist(), bootstrap_reps=4000)
    return out


def accg():
    rows = []
    for wave, f in (("main", "accg15_main.csv"), ("replication", "accg15_replication.csv")):
        d = pd.read_csv(D + f)
        for l, J in ((1, 4), (2, 3), (5, 4)):
            s = d[[f"list{l}treat", f"list{l}N", f"direct{l}"]].dropna()
            t = s[f"list{l}treat"] == 1; y = s[f"list{l}N"].astype(int); w = s[f"direct{l}"] == 1
            g = {}
            for ww in (0, 1):
                for tt in (0, 1):
                    v = y[(w == bool(ww)) & (t == bool(tt))]
                    g[(ww, tt)] = (v.mean(), v.var(ddof=1) / len(v), len(v))
            dN = g[(0, 1)][0] - g[(0, 0)][0]; vN = g[(0, 1)][1] + g[(0, 0)][1]
            dH = g[(1, 1)][0] - g[(1, 0)][0] - 1; vH = g[(1, 1)][1] + g[(1, 0)][1]
            gam = dH - dN; se = math.sqrt(vN + vH)
            nH = int((w & t).sum()); nN = int((~w & t).sum())
            x0 = int(((y == 0) & w & t).sum()); xJ = int(((y == J + 1) & ~w & t).sum())
            rows.append(dict(wave=wave, list=l, J=J, n=int(len(s)), dN=dN, se_dN=math.sqrt(vN), dH=dH, se_dH=math.sqrt(vH),
                             gamma=gam, se_gamma=se, z=gam / se, p=p2(gam / se), one_plus_gamma=1 + gam,
                             support_holders_treated=nH, holders_treated_at_0=x0, share_at_0=x0 / nH, cp_lower_at_0=cp_lower(x0, nH),
                             support_nonholders_treated=nN, nonholders_treated_at_J1=xJ, share_at_J1=xJ / nN if nN else None,
                             cp_lower_at_J1=cp_lower(xJ, nN)))
    adj = holm([r["p"] for r in rows])
    for r, a in zip(rows, adj): r["p_holm"] = a
    return rows


if __name__ == "__main__":
    data = [D + "amj13_wave2.csv", D + "accg15_main.csv", D + "accg15_replication.csv"]
    with Run(__file__, data=data, seed=11, root=os.path.join(HERE, "..", "results")) as run:
        rng = np.random.default_rng(11)
        a = amj(rng); c = accg()
        import json
        print(json.dumps(a, indent=1, default=str))
        for r in c:
            print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
        run.save("real_data.json", dict(amj_list4=a, accg_neutral=c))
