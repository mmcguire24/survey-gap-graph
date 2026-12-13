# run: python3 ei2_sim_check.py  (engine at ../../../../../bounds, or set SGG_ROOT) -- printed on 2026-12-13: see ei2_sim_check.out
"""EI2 population check: design effects of opposite sign in two covariate cells cancel in pooled margins.
Two equal cells, J=4, y0 ~ Bin(4, .5), pi = .05 independent of y0; cell A: 30% of respondents with y0 >= 1 drop one
control item; cell B: 30% with y0 <= 3 add one. eps_min(cells) = mean of the cell eps_min (separable LP with a
population TV budget and no liars); eps_min(pooled) from the pooled margins."""
import os, sys
from math import comb
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("SGG_ROOT") or os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "bounds"))
import listlp as L  # noqa: E402

J, pi, s = 4, 0.05, 0.3
q0 = np.array([comb(J, y) * 0.5**J for y in range(J + 1)])


def cell(direction):
    q1 = np.zeros(J + 2)
    for y, p in enumerate(q0):
        for z, pz in ((0, 1 - pi), (1, pi)):
            m = p * pz
            if direction == "down" and y >= 1:
                q1[y - 1 + z] += s * m; m *= 1 - s
            if direction == "up" and y <= J - 1:
                q1[y + 1 + z] += s * m; m *= 1 - s
            q1[y + z] += m
    return q1


qa, qb = cell("down"), cell("up")
ea = L.min_design_effect(L.ListData(J, q0, qa, True, "A"), [L.NoFalseConfessions(), L.NoLiars()])
eb = L.min_design_effect(L.ListData(J, q0, qb, True, "B"), [L.NoFalseConfessions(), L.NoLiars()])
ep = L.min_design_effect(L.ListData(J, q0, (qa + qb) / 2, True, "P"), [L.NoFalseConfessions(), L.NoLiars()])
print(f"true moved share {s * (1 - q0[0]):.3f}; eps_min cell A {ea:.4f}, cell B {eb:.4f}, cells {(ea + eb) / 2:.4f}, pooled {ep:.4f}")
