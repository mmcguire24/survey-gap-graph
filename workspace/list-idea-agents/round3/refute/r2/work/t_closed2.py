import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
BI2 = [L.NoLiars(), L.NoFalseConfessions()]
rng = np.random.default_rng(2026)
for t in range(2000):
    J = int(rng.integers(1, 7)); a = rng.uniform(.1, 3)
    q0 = rng.dirichlet(np.ones(J + 1) * a); q1 = rng.dirichlet(np.ones(J + 2) * rng.uniform(.1, 3))
    d = L.ListData(J, q0, q1)
    em = L.min_design_effect(d, BI2); g = infer.eps_min_fast(d.q0, d.q1); ks = epsmin_closed(d.q0, d.q1)
    if ks > em + 1e-9: print("ks>engine", J, ks - em, "greedy-ks", g - ks)
    if ks > g + 1e-12: print("ks>greedy", J, ks-g)
