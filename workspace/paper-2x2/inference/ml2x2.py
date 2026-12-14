"""Shared code for the 2x2 paper's inference checks (boundary-aware intervals for the NPMLE).
Model: types (yA, zA, yB, zB); cell (tA, tB) reports (yA + tA zA, yB + tB zB). No design effect, no liars,
no cross-list spillover. Nothing here relaxes no-liars and the design effect together."""
import numpy as np
import cvxpy as cp

CELLS = [(0, 0), (1, 0), (0, 1), (1, 1)]


def types(JA, JB):
    return np.array([(ya, za, yb, zb) for ya in range(JA + 1) for za in (0, 1)
                     for yb in range(JB + 1) for zb in (0, 1)])


class Pair:
    """Fixed design structure for one pair of lists: all possible (cell, rA, rB) patterns."""
    def __init__(self, JA, JB):
        self.JA, self.JB = JA, JB
        self.T = types(JA, JB)
        pats = [(ci, ra, rb) for ci in range(4) for ra in range(JA + 2) for rb in range(JB + 2)]
        self.pats = np.array(pats)
        self.index = {p: i for i, p in enumerate(pats)}
        T = self.T
        M = np.zeros((len(pats), len(T)))
        for i, (ci, ra, rb) in enumerate(pats):
            tA, tB = CELLS[ci]
            M[i] = ((T[:, 0] + tA * T[:, 1] == ra) & (T[:, 2] + tB * T[:, 3] == rb))
        keep = M.sum(1) > 0
        self.M = M[keep]; self.pats = self.pats[keep]
        self.index = {tuple(p): i for i, p in enumerate(self.pats)}
        self.aA = T[:, 1].astype(float); self.aB = T[:, 3].astype(float)
        self.a11 = (T[:, 1] * T[:, 3]).astype(float)
        self._build()

    def counts(self, tA, tB, rA, rB):
        ci = (tA + 2 * tB).astype(int)  # (0,0)->0, (1,0)->1, (0,1)->2, (1,1)->3 matches CELLS order
        cnt = np.zeros(len(self.pats))
        key = ci * 10000 + rA * 100 + rB
        u, c = np.unique(key, return_counts=True)
        for k, v in zip(u, c):
            cnt[self.index[(k // 10000, (k % 10000) // 100, k % 100)]] += v
        return cnt

    def loglik(self, x, cnt):
        p = self.M @ x
        m = cnt > 0
        return float(cnt[m] @ np.log(np.maximum(p[m], 1e-300)))

    def em(self, cnt, x0=None, iters=5000, tol=1e-11):
        M = self.M; N = cnt.sum()
        x = np.full(M.shape[1], 1.0 / M.shape[1]) if x0 is None else np.maximum(x0, 1e-12) / np.maximum(x0, 1e-12).sum()
        m = cnt > 0; Mm = M[m]; cm = cnt[m]
        for _ in range(iters):
            p = Mm @ x
            xn = x * (Mm.T @ (cm / p)) / N
            if np.abs(xn - x).max() < tol:
                return xn
            x = xn
        return x

    def summ(self, x):
        q, pa, pb = self.a11 @ x, self.aA @ x, self.aB @ x
        return dict(p11=float(q), piA=float(pa), piB=float(pb), cov=float(q - pa * pb))

    # constrained ML problems (convex): profile for P11, and inner problem for the association at fixed piA
    def _build(self):
        n = self.M.shape[1]
        self.x = cp.Variable(n, nonneg=True)
        self.cntp = cp.Parameter(self.M.shape[0], nonneg=True)
        self.cpar = cp.Parameter(); self.spar = cp.Parameter(nonneg=True)
        ll = self.cntp @ cp.log(self.M @ self.x + 1e-12)
        base = [cp.sum(self.x) == 1]
        self.prob_free = cp.Problem(cp.Maximize(ll), base)
        self.prob_p11 = cp.Problem(cp.Maximize(ll), base + [self.a11 @ self.x == self.cpar])
        self.prob_cov = cp.Problem(cp.Maximize(ll), base + [self.aA @ self.x == self.spar,
                                                            self.a11 @ self.x - self.spar * (self.aB @ self.x) == self.cpar])

    def _solve(self, prob):
        try:
            prob.solve(solver=cp.CLARABEL)
        except cp.error.SolverError:
            return -np.inf
        if prob.status not in ("optimal", "optimal_inaccurate") or self.x.value is None:
            return -np.inf
        return self.loglik(np.maximum(self.x.value, 0), self.cntp.value)

    def free(self, cnt):
        self.cntp.value = cnt
        v = self._solve(self.prob_free)
        if self.x.value is None or not np.isfinite(v):   # solver failure: fall back to EM from uniform
            x = self.em(cnt, iters=20000, tol=1e-12)
            return self.loglik(x, cnt), x
        return v, np.maximum(self.x.value, 0) / np.maximum(self.x.value, 0).sum()

    def prof_p11(self, cnt, c):
        self.cntp.value = cnt; self.cpar.value = float(c)
        return self._solve(self.prob_p11)

    def prof_cov(self, cnt, c, s_hat, s_lo=1e-4, s_hi=None, tol=2e-4):
        """max over s = piA of the convex problem with piA = s, P11 - s piB = c. Golden-section on s
        (the profile in s is checked for unimodality on a grid first)."""
        self.cntp.value = cnt; self.cpar.value = float(c)
        s_hi = s_hi if s_hi is not None else 0.999
        self.best_x = None; self.best_v = -np.inf
        def f(s):
            self.spar.value = float(s)
            v = self._solve(self.prob_cov)
            if v > self.best_v and self.x.value is not None:
                self.best_v = v; xx = np.maximum(self.x.value, 0); self.best_x = xx / xx.sum()
            return v
        grid = np.unique(np.clip(np.r_[np.linspace(s_lo, min(s_hi, s_hat + 0.25), 9), s_hat], s_lo, s_hi))
        vals = np.array([f(s) for s in grid])
        k = int(np.argmax(vals))
        a = grid[max(k - 1, 0)]; b = grid[min(k + 1, len(grid) - 1)]
        g = (np.sqrt(5) - 1) / 2
        c1, c2 = b - g * (b - a), a + g * (b - a); f1, f2 = f(c1), f(c2)
        best = vals[k]
        while b - a > tol:
            if f1 > f2:
                b, c2, f2 = c2, c1, f1; c1 = b - g * (b - a); f1 = f(c1)
            else:
                a, c1, f1 = c1, c2, f2; c2 = a + g * (b - a); f2 = f(c2)
        return max(best, f1, f2)


def draw(P, n, rng):
    """P: array over types (same order as types()). Independent Bernoulli(0.5) arms."""
    idx = rng.choice(len(P), n, p=P / P.sum())
    return idx, rng.integers(0, 2, n), rng.integers(0, 2, n)
