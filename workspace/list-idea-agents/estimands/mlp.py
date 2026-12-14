"""Multi-arm latent-type LP for list experiments (estimands agent, 2026-12-13).

Generalises engine/listlp.py: a type is a tuple of named potential outcomes; each randomised arm observes a function
of the type (its count, possibly with a direct answer); observed arm distributions are equalities on type shares;
assumptions are linear rows or zeroed types; the estimand is any linear functional of the type shares.
numpy + scipy (HiGHS) only. Does not import or modify engine/ except for reading lists.json.
"""
import itertools, json, os
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
LISTS = {d["key"]: d for d in json.load(open(os.path.join(HERE, "..", "engine", "data", "lists.json")))["lists"]}


def shares(key):
    """(J, q0, q1) in target coordinates (mirrored when the sensitive answer is 'no')."""
    d = LISTS[key]
    n0, n1 = np.asarray(d["n0"], float), np.asarray(d["n1"], float)
    if not d["affirmative"]:
        n0, n1 = n0[::-1], n1[::-1]
    return d["J"], n0 / n0.sum(), n1 / n1.sum()


class MModel:
    def __init__(self, names, ranges):
        self.names = names
        T = np.array(list(itertools.product(*ranges)), dtype=int)
        self.T = T
        self.v = {n: T[:, i] for i, n in enumerate(names)}
        self.n = len(T)
        self.A_eq, self.b_eq, self.A_ub, self.b_ub = [], [], [], []
        self.zero = np.zeros(self.n, bool)

    def __getitem__(self, k):
        return self.v[k]

    def observe(self, obs, q, weight_rows=None):
        """obs: integer vector over types (observed cell); q: observed shares of the cells 0..len(q)-1."""
        for c, qc in enumerate(q):
            self.A_eq.append((obs == c).astype(float)); self.b_eq.append(float(qc))

    def observe_rows(self, rows, q):
        for r, qc in zip(rows, q):
            self.A_eq.append(np.asarray(r, float)); self.b_eq.append(float(qc))

    def le(self, row, rhs=0.0):
        self.A_ub.append(np.asarray(row, float)); self.b_ub.append(float(rhs))

    def eq(self, row, rhs=0.0):
        self.A_eq.append(np.asarray(row, float)); self.b_eq.append(float(rhs))

    def kill(self, mask):
        self.zero |= np.asarray(mask, bool)

    def solve(self, c, maximize=False):
        c = np.asarray(c, float)
        bnds = [(0, 0) if z else (0, None) for z in self.zero]
        r = linprog(-c if maximize else c,
                    A_ub=np.array(self.A_ub) if self.A_ub else None, b_ub=self.b_ub if self.A_ub else None,
                    A_eq=np.array(self.A_eq), b_eq=self.b_eq, bounds=bnds, method="highs")
        if r.status == 2:
            return None, None
        if r.status != 0:
            raise RuntimeError(r.message)
        return (-r.fun if maximize else r.fun), r.x

    def range(self, c):
        lo, xl = self.solve(c)
        if lo is None:
            return None
        hi, xu = self.solve(c, maximize=True)
        return lo, hi


def bisect(pred, lo, hi, tol=1e-5):
    """Largest p in [lo, hi] with pred(p) True, pred monotone (True then False). inf if True at hi, None if False at lo."""
    if pred(hi):
        return np.inf
    if not pred(lo):
        return None
    while hi - lo > tol:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pred(mid) else (lo, mid)
    return lo
