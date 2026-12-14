"""Generic multi-arm LP over latent response types, for list-experiment designs with more than two arms.

Same pattern as engine/listlp.py: a type is a tuple of latent components (control counts under each arm's list,
the trait z, misreport flags), each arm's observed count distribution gives linear equalities on the type shares,
assumptions add linear rows or zero out types, and the sharp bounds on P(z = 1) are two LPs (scipy HiGHS).

    m = MLP({"y0": range(J+1), "yP": range(J+1), "z": (0, 1), "w": (0, 1)})
    m.arm(m["y0"], q0)                         # control arm observes y0
    m.arm(m["yP"] + (m["z"] ^ m["w"]), q1)     # treated arm observes yP + reported item
    m.le(m["yP"] != m["y0"], eps)              # TV design effect
    m.bounds(m["z"])

Also: min_value(row) for the smallest violation that makes the data fit (like eps_min), and empirical helpers.
"""
from itertools import product
import numpy as np
from scipy.optimize import linprog


class MLP:
    def __init__(self, comps):
        self.names = list(comps)
        grid = np.array(list(product(*[list(comps[k]) for k in self.names])), dtype=int)
        self.C = {k: grid[:, i] for i, k in enumerate(self.names)}
        self.n = len(grid)
        self.A_eq, self.b_eq, self.A_ub, self.b_ub = [np.ones(self.n)], [1.0], [], []
        self.zero = np.zeros(self.n, bool)

    def __getitem__(self, k):
        return self.C[k]

    def arm(self, obs, q):
        """Observed distribution q (shares, length K) of the integer function obs over types."""
        q = np.asarray(q, float)
        q = q / q.sum()
        for y in range(len(q)):
            self.A_eq.append((obs == y).astype(float)); self.b_eq.append(q[y])
        # values of obs outside the support of q must have zero share
        self.zero |= (obs < 0) | (obs >= len(q))

    def le(self, row, rhs=0.0):
        self.A_ub.append(np.asarray(row, float)); self.b_ub.append(float(rhs))

    def eq(self, row, rhs=0.0):
        self.A_eq.append(np.asarray(row, float)); self.b_eq.append(float(rhs))

    def forbid(self, mask):
        self.zero |= np.asarray(mask, bool)

    def solve(self, c, maximize=False):
        c = np.asarray(c, float)
        bnds = [(0, 0) if zf else (0, None) for zf in self.zero]
        r = linprog(-c if maximize else c,
                    A_ub=np.array(self.A_ub) if self.A_ub else None, b_ub=self.b_ub if self.A_ub else None,
                    A_eq=np.array(self.A_eq), b_eq=self.b_eq, bounds=bnds, method="highs")
        if r.status == 2:
            return None, None
        if r.status != 0:
            raise RuntimeError(r.message)
        return (-r.fun if maximize else r.fun), r.x

    def bounds(self, target):
        lo, xl = self.solve(target)
        if lo is None:
            return None
        hi, xu = self.solve(target, maximize=True)
        return lo, hi

    def min_value(self, row):
        v, _ = self.solve(np.asarray(row, float))
        return v


def width(b):
    return None if b is None else b[1] - b[0]


def empirical(counts_or_draws, K):
    """Shares over 0..K-1 from integer draws."""
    return np.bincount(np.asarray(counts_or_draws, int), minlength=K)[:K] / len(counts_or_draws)
