import numpy as np, sys
from common import *
rng = np.random.default_rng(0)
worst = 0
for t in range(3000):
    J = rng.integers(1, 6)
    q0 = rng.dirichlet(np.ones(J + 1) * rng.uniform(0.2, 3))
    q1 = rng.dirichlet(np.ones(J + 2) * rng.uniform(0.2, 3))
    d = L.ListData(J, q0, q1)
    lp = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
    lp2 = L.min_design_effect(d)
    cf = epsmin_closed(d.q0, d.q1)
    worst = max(worst, abs(lp - cf), abs(lp2 - cf))
    if abs(lp - cf) > 1e-7 or abs(lp2-cf)>1e-7:
        print("mismatch", J, lp, lp2, cf); break
print("max abs diff", worst)
