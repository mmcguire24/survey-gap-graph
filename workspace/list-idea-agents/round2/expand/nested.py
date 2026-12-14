"""Threshold (nested-item) list experiments: K treated arms share one control arm, item k is z_k = 1{V >= p_k}
with p_1 < ... < p_K, so z_1 >= z_2 >= ... >= z_K for every respondent (WTP at prices, frequency or amount bands,
'ever' vs 'last month').

Block LP: one engine Model per treated arm (types (y0, y1k, zk, wk)), each arm's y0 margin = the control margin,
per-arm assumptions applied with the engine's classes, plus the nesting rows
    for every y0:  P(y0, z_k = 1) >= P(y0, z_{k+1} = 1).
Sharpness of the nesting rows: given per-arm type distributions that agree on the y0 margin and satisfy these
rows, couple z_1..z_K comonotonically within each y0 stratum and draw (y1k, wk) given (y0, zk) independently
across arms; the coupling has nested z and reproduces every arm's marginal. Arms never observe each other, so
no other cross-arm restriction is implied. Engine is imported read-only.
"""
import os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
import listlp as L  # noqa: E402


class Nested:
    def __init__(self, J, q0, q1s, assumptions, nest=True, extra_rows=None):
        """q0: control shares (target coords), q1s: list of K treated share vectors, assumptions: list (per arm)
        of lists of engine assumptions (or one list used for all arms)."""
        K = len(q1s)
        if assumptions and not isinstance(assumptions[0], (list, tuple)):
            assumptions = [assumptions] * K
        self.K, self.J = K, J
        self.models = []
        for k in range(K):
            d = L.ListData(J=J, n0=list(q0), n1=list(q1s[k]))
            m = L.Model(d)
            for a in assumptions[k]:
                a.apply(m)
            self.models.append(m)
        self.nt = len(self.models[0].T)
        N = K * self.nt
        self.N = N
        Aeq, beq, Aub, bub = [], [], [], []
        for k, m in enumerate(self.models):
            for r, b in zip(m.A_eq, m.b_eq):
                Aeq.append(self._embed(k, r)); beq.append(b)
            for r, b in zip(m.A_ub, m.b_ub):
                Aub.append(self._embed(k, r)); bub.append(b)
        if nest:
            for k in range(K - 1):
                a, b = self.models[k], self.models[k + 1]
                for y in range(J + 1):
                    row = -self._embed(k, ((a.y0 == y) & (a.z == 1)).astype(float)) \
                          + self._embed(k + 1, ((b.y0 == y) & (b.z == 1)).astype(float))
                    Aub.append(row); bub.append(0.0)
        if extra_rows:
            for row, rhs in extra_rows(self):
                Aub.append(row); bub.append(rhs)
        self.Aeq, self.beq = np.array(Aeq), np.array(beq)
        self.Aub = np.array(Aub) if Aub else None
        self.bub = np.array(bub) if Aub else None
        self.zero = np.concatenate([m.zero for m in self.models])

    def _embed(self, k, row):
        v = np.zeros(self.K * self.nt)
        v[k * self.nt:(k + 1) * self.nt] = row
        return v

    def pi(self, k):
        return self._embed(k, self.models[k].z.astype(float))

    def solve(self, c, maximize=False):
        bnds = [(0, 0) if z else (0, None) for z in self.zero]
        r = linprog(-c if maximize else c, A_ub=self.Aub, b_ub=self.bub, A_eq=self.Aeq, b_eq=self.beq,
                    bounds=bnds, method="highs")
        if r.status == 2:
            return None
        if r.status != 0:
            raise RuntimeError(r.message)
        return -r.fun if maximize else r.fun

    def bounds(self, c):
        lo = self.solve(c)
        if lo is None:
            return None
        return lo, self.solve(c, maximize=True)

    def feasible(self):
        return self.solve(np.zeros(self.N)) is not None


def arm_bounds(J, q0, q1s, assumptions, nest):
    nm = Nested(J, q0, q1s, assumptions, nest=nest)
    if not nm.feasible():
        return None
    return [nm.bounds(nm.pi(k)) for k in range(nm.K)], nm


def min_param(J, q0, q1s, factory, nest, hi=1.0, tol=1e-5):
    """Smallest scalar s such that Nested(..., factory(s)) is feasible (bisection; feasibility is monotone in s)."""
    if not Nested(J, q0, q1s, factory(hi), nest=nest).feasible():
        return np.inf
    lo = 0.0
    if Nested(J, q0, q1s, factory(0.0), nest=nest).feasible():
        return 0.0
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if Nested(J, q0, q1s, factory(mid), nest=nest).feasible():
            hi = mid
        else:
            lo = mid
    return hi
