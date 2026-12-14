import numpy as np
from common import *
import rlp
rng = np.random.default_rng(1)
worst = 0
BI = [L.NoLiars(), L.NoFalseConfessions()]
for t in range(400):
    J = int(rng.integers(1, 6))
    q0 = rng.dirichlet(np.ones(J + 1) * rng.uniform(0.3, 3))
    q1 = rng.dirichlet(np.ones(J + 2) * rng.uniform(0.3, 3))
    d = L.ListData(J, q0, q1)
    e1 = L.min_design_effect(d); e2 = rlp.epsmin(d.q0, d.q1)
    worst = max(worst, abs(e1 - e2))
    eps = e1 + rng.uniform(0, 0.2)
    r1 = L.bounds(d, BI + [L.DesignEffectTV(eps)]); r2 = rlp.bounds(d.q0, d.q1, eps)
    worst = max(worst, abs(r1.lower - r2[0]), abs(r1.upper - r2[1]))
    c = rng.uniform(0, 0.5)
    b1 = L.breakdown_design_effect(d, BI, c); b2 = rlp.breakdown(d.q0, d.q1, c)
    if (b1 is None) != (b2 is None):
        print('none mismatch', b1, b2); break
    if b1 is not None: worst = max(worst, abs(b1 - b2))
print('max abs diff reduced LP vs engine', worst)
