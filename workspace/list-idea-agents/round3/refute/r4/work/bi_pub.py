"""BI test variant that reproduces the published p-values: chi-bar LR per z, moments selected only where the
estimate is <= 0 ('pub'), plus a variant with t*sqrt(n) <= kappa ('pub2'). Check on KCG97_1, KCG97_2, RIS16."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np

def bi_var(m, S, J, n, rule, ndraw=2000, rng=None):
    rng = rng or np.random.default_rng(0)
    out = {}
    for name, (R, c) in zip(("z1", "z0"), C.bi_shares_map(J)):
        x = R @ m + c
        Sx = R @ S @ R.T + 1e-12 * np.eye(len(x))
        sd = np.sqrt(np.diag(Sx))
        if rule == "pub":
            sel = x <= 0
        elif rule == "pub2":
            sel = np.sqrt(n) * x / sd <= np.sqrt(np.log(n))
        else:
            sel = x / sd <= np.sqrt(np.log(n))
        T = C._orthant_stat(x, Sx, np.ones(len(x), bool))
        if T < 1e-10 or not sel.any():
            out[name] = 1.0; continue
        Lc = np.linalg.cholesky(Sx)
        Z = rng.standard_normal((ndraw, len(x))) @ Lc.T
        sims = np.array([C._orthant_stat(z, Sx, sel) for z in Z])
        out[name] = float((1 + np.sum(sims >= T)) / (1 + ndraw))
    out["p"] = min(1.0, 2 * min(out["z1"], out["z0"]))
    out["pmin"] = min(out["z1"], out["z0"])
    return out

if __name__ == "__main__":
    with Run(__file__, data=[LISTS], seed=3, root=OUT) as run:
        res = {}
        for k in ("KCG97_1", "KCG97_2", "RIS16"):
            J, c0, c1 = C.counts(k); n = c0.sum() + c1.sum()
            m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
            res[k] = {r: bi_var(m, S, J, n, r, ndraw=20000, rng=np.random.default_rng(3)) for r in ("a4", "pub", "pub2")}
            print(k, res[k])
        res["published"] = dict(KCG97_1_min_p=0.022, KCG97_2_min_p=0.394, RIS16_bonf=0.003)
        # all 31 datasets under pub rule
        rej = []
        for k in D.datasets():
            J, c0, c1 = C.counts(k); n = c0.sum() + c1.sum()
            m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
            r = bi_var(m, S, J, n, "pub", ndraw=5000, rng=np.random.default_rng(4))
            if r["p"] < 0.05: rej.append((k, r["p"]))
        res["pub_rejects_31"] = rej
        print(rej)
        run.save("bi_pub.json", res)
