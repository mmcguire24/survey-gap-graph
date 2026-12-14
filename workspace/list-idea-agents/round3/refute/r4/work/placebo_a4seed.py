"""Re-run a4's placebo LCB>0 statistic exactly (seeds 100..104, all 31 datasets) and list which splits fire."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import artefact_check as AC
import numpy as np
with Run(__file__, data=[LISTS], seed=100, root=OUT) as run:
    fired = []; n = 0; cc = 0
    for k in D.datasets():
        for r in range(5):
            d = AC.placebo_split(k, 100 + r); n += 1
            c0, c1 = np.asarray(d.n0, float), np.asarray(d.n1, float)
            Lm, cst, _ = C.gap_functionals(d.J)
            v = C.clr_lcb(C.cdf_moments(c0, c1), C.cdf_cov(c0, c1), Lm, cst, 0.95, ndraw=5000, n_total=c0.sum() + c1.sum())
            if v["value"] > 1e-9: fired.append((k, 100 + r, v["value"], v["plug_in"], d.n0, d.n1))
    print(len(fired), n)
    for f in fired: print(f)
    run.save("placebo_a4seed.json", dict(n=n, fired=fired))
