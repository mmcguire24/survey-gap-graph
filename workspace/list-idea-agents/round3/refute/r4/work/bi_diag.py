"""Diagnose the a4 BI-GMS reconstruction against published p-values:
BI 2012 (KCG97_1 black family: min p 0.022 -> Bonferroni 0.044; KCG97_2 affirmative action: min p 0.394);
Rosenfeld-Imai-Shapiro 2016 (RIS16: Bonferroni p 0.003)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
from scipy.stats import chi2

def chibar_p(T, S, sel, ndraw, rng):
    # exact-ish chi-bar via simulation, as a4 does
    Lc = np.linalg.cholesky(S)
    Z = rng.standard_normal((ndraw, len(S))) @ Lc.T
    sims = np.array([C._orthant_stat(z, S, sel) for z in Z])
    return (1 + np.sum(sims >= T)) / (1 + ndraw)

def variants(key, ndraw=4000):
    J, c0, c1 = C.counts(key)
    n = c0.sum() + c1.sum()
    out = {}
    for smooth in (0.5, 0.0):
        m = C.cdf_moments(c0, c1); S = C.cdf_cov(c0, c1, smooth=smooth)
        for kname, kappa in (("sqrtlogn", np.sqrt(np.log(n))), ("none", np.inf), ("kappa_sqrtlog_arm", np.sqrt(np.log(c0.sum())))):
            ps = {}
            for name, (R, c) in zip(("z1", "z0"), C.bi_shares_map(J)):
                x = R @ m + c
                Sx = R @ S @ R.T + 1e-12 * np.eye(len(x))
                sd = np.sqrt(np.diag(Sx))
                sel = x / sd <= kappa
                T = C._orthant_stat(x, Sx, np.ones(len(x), bool))
                ps[name] = 1.0 if T < 1e-10 else float(chibar_p(T, Sx, sel, ndraw, np.random.default_rng(1)))
                ps[name + "_T"] = T; ps[name + "_nsel"] = int(sel.sum()); ps[name + "_tmin"] = float(np.min(x / sd))
            ps["bonf"] = min(1, 2 * min(ps["z1"], ps["z0"]))
            out[f"smooth{smooth}_{kname}"] = ps
    # a4 function as shipped
    m = C.cdf_moments(c0, c1); S = C.cdf_cov(c0, c1)
    out["a4_bi_gms_test"] = C.bi_gms_test(m, S, J, n, ndraw=ndraw, rng=np.random.default_rng(2))
    return out

with Run(__file__, data=[LISTS], seed=1, root=OUT) as run:
    res = {k: variants(k) for k in ("KCG97_1", "KCG97_2", "RIS16")}
    for k, v in res.items():
        print(k)
        for vn, ps in v.items(): print("  ", vn, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in ps.items()})
    res["published"] = dict(KCG97_1_min_p=0.022, KCG97_1_bonf=0.044, KCG97_2_min_p=0.394, RIS16_bonf=0.003)
    run.save("bi_diag.json", res)
