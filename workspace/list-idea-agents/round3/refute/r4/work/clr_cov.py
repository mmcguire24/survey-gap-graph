"""A4-1 CLR LCB exceedance P(LCB > true eps_min), independent seed, a4's DGMs plus harder ones: A0.5/A1 (deflate
0.005/0.01: eps_min just above 0) and P0 (pi = 0: treated = control, every a_y binds, as in a placebo split).
J = 3, n = 600 per arm, ndraw 5000 as in a4."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
from scipy.stats import binom
REPS, N = int(os.environ.get("REPS", 1000)), 600
def p0():
    g = binom.pmf(np.arange(4), 3, 0.5)
    return g, np.concatenate([g, [0.0]]), 0.0
DG = {"N-bnd": dgm.DGMS["N-bnd"], "A0.5": lambda: dgm.boundary(deflate=0.005), "A1": lambda: dgm.boundary(deflate=0.01),
      "A2": dgm.DGMS["A2"], "A4": dgm.DGMS["A4"], "P0": p0}
with Run(__file__, data=[LISTS], seed=41, root=OUT) as run:
    rng = np.random.default_rng(41)
    Lm, cst, _ = C.gap_functionals(3)
    out = {}
    for name, f in DG.items():
        q0, q1, pi = f()
        truth = L.min_design_effect(L.ListData(3, q0.tolist(), q1.tolist()), [L.NoLiars(), L.NoFalseConfessions()])
        lcb, hmu, plug = [], [], []
        for r in range(REPS):
            c0, c1 = dgm.sample(q0, q1, N, N, rng)
            m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
            a = C.clr_lcb(m, S, Lm, cst, 0.95, ndraw=5000, rng=rng, n_total=2 * N)
            h = C.clr_lcb(m, S, Lm, cst, 0.5, ndraw=5000, rng=rng, n_total=2 * N)
            lcb.append(a["value"]); hmu.append(h["value"]); plug.append(a["plug_in"])
        lcb, hmu, plug = map(np.array, (lcb, hmu, plug))
        ex = float(np.mean(lcb > truth + 1e-9))
        res = dict(eps_min=truth, reps=REPS, lcb_exceeds=ex, mcse=float(np.sqrt(max(ex, 0.05) * (1 - ex) / REPS)),
                   lcb_pos=float(np.mean(lcb > 1e-9)), hmu_mean_minus_truth=float(hmu.mean() - truth),
                   hmu_over=float(np.mean(hmu > truth + 1e-9)), plug_mean_minus_truth=float(plug.mean() - truth))
        out[name] = res
        print(name, res, flush=True)
    run.save("clr_cov.json", out)
