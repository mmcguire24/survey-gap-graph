"""CC vs BI (a4 reconstruction) vs BI-pub (variant reproducing published p values) on the a4 DGMs, same samples.
REPS env (default 500), ndraw 500 for the BI simulations."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from bi_pub import bi_var
import numpy as np
REPS, N = int(os.environ.get("REPS", 500)), 600
with Run(__file__, data=[LISTS], seed=21, root=OUT) as run:
    rng = np.random.default_rng(21)
    out = {}
    for name in ("N-int", "N-bnd", "A2", "A4"):
        q0, q1, pi = dgm.DGMS[name]()
        R = dict(cc=[], a4=[], pub2=[])
        for r in range(REPS):
            c0, c1 = dgm.sample(q0, q1, N, N, rng)
            m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
            R["cc"].append(C.cc_eps(c0, c1, 0.0)["p"])
            R["a4"].append(bi_var(m, S, 3, 2 * N, "a4", ndraw=500, rng=rng)["p"])
            R["pub2"].append(bi_var(m, S, 3, 2 * N, "pub2", ndraw=500, rng=rng)["p"])
        res = {k: float(np.mean(np.array(v) < 0.05)) for k, v in R.items()}
        res["mcse_max"] = float(max(np.sqrt(p * (1 - p) / REPS) for p in res.values()))
        res["reps"] = REPS
        out[name] = res
        print(name, res, flush=True)
    run.save("power_sim.json", out)
