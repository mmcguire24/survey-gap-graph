import numpy as np
from common import *
import infer, rlp
rng = np.random.default_rng(11); w = 0; nn = 0
BI = [L.NoLiars(), L.NoFalseConfessions()]
for t in range(400):
    J = int(rng.integers(1, 6))
    n0 = rng.multinomial(500, rng.dirichlet(np.ones(J + 1))); n1 = rng.multinomial(500, rng.dirichlet(np.ones(J + 2)))
    d = L.ListData(J, n0, n1)
    eps = L.min_design_effect(d) + rng.uniform(0, .1); c = rng.uniform(0, .4)
    a = L.bounds(d, BI + [L.DesignEffectTV(eps)]); b = infer.plug_reduced(n0, n1, "bounds", eps=eps)
    w = max(w, abs(a.lower - b[0]), abs(a.upper - b[1]))
    a = L.breakdown_design_effect(d, BI, c); b = infer.plug_reduced(n0, n1, "breakdown", c=c)
    if (a is None) != (b is None): print("none mismatch", a, b); nn += 1
    elif a is not None: w = max(w, abs(a - b))
    w = max(w, abs(L.min_design_effect(d) - infer.plug_reduced(n0, n1, "eps_min")))
print("reduced form vs engine: max abs diff", w, "none mismatches", nn)
