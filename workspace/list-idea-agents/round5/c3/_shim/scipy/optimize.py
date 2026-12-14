"""linprog(c, A_ub, b_ub, A_eq, b_eq, bounds, method) for small dense LPs, the subset listlp.py uses.
Bounds must be (0, None) or (0, 0). Returns an object with status (0 ok, 2 infeasible, 3 unbounded), fun, x,
message. Dense tableau, two phases, Bland's rule (no cycling), tolerance 1e-10."""
import numpy as np
from types import SimpleNamespace

TOL = 1e-10


def _pivot(T, r, c):
    T[r] /= T[r, c]
    for i in range(T.shape[0]):
        if i != r and abs(T[i, c]) > 0:
            T[i] -= T[i, c] * T[r]


def _simplex(T, basis, ncols_allowed, max_iter=50000):
    """Minimise the objective in the last row of T (reduced costs; T[-1,-1] = -objective). Bland's rule."""
    m = T.shape[0] - 1
    for _ in range(max_iter):
        cost = T[-1, :ncols_allowed]
        enter = next((j for j in range(ncols_allowed) if cost[j] < -TOL), None)
        if enter is None:
            return 0
        col = T[:m, enter]
        ratios = [(T[i, -1] / col[i], basis[i], i) for i in range(m) if col[i] > TOL]
        if not ratios:
            return 3
        rmin = min(r[0] for r in ratios)
        cands = [r for r in ratios if r[0] <= rmin + 1e-12]
        leave = min(cands, key=lambda r: r[1])[2]
        _pivot(T, leave, enter)
        basis[leave] = enter
    raise RuntimeError("simplex: iteration limit")


def linprog(c, A_ub=None, b_ub=None, A_eq=None, b_eq=None, bounds=None, method=None):
    c = np.asarray(c, float)
    n = len(c)
    free = np.ones(n, bool)
    if bounds is not None:
        for j, b in enumerate(bounds):
            lo, hi = b
            if lo not in (0, 0.0):
                raise NotImplementedError("only lower bound 0")
            if hi is not None:
                if hi != 0:
                    raise NotImplementedError("only upper bound None or 0")
                free[j] = False
    idx = np.where(free)[0]
    rows, rhs, nslack = [], [], 0
    Aub = np.zeros((0, n)) if A_ub is None else np.atleast_2d(np.asarray(A_ub, float))
    Aeq = np.zeros((0, n)) if A_eq is None else np.atleast_2d(np.asarray(A_eq, float))
    bub = np.zeros(0) if b_ub is None else np.asarray(b_ub, float)
    beq = np.zeros(0) if b_eq is None else np.asarray(b_eq, float)
    k = len(idx)
    mu, me = Aub.shape[0], Aeq.shape[0]
    m = mu + me
    A = np.zeros((m, k + mu))
    b = np.zeros(m)
    A[:mu, :k] = Aub[:, idx]
    A[:mu, k:] = np.eye(mu)
    b[:mu] = bub
    A[mu:, :k] = Aeq[:, idx]
    b[mu:] = beq
    neg = b < 0
    A[neg] *= -1
    b[neg] *= -1
    N = k + mu
    # phase 1 tableau with artificials
    T = np.zeros((m + 1, N + m + 1))
    T[:m, :N] = A
    T[:m, N:N + m] = np.eye(m)
    T[:m, -1] = b
    T[-1, :N] = -A.sum(0)
    T[-1, -1] = -b.sum()
    basis = list(range(N, N + m))
    _simplex(T, basis, N + m)
    if -T[-1, -1] > 1e-8 * max(1.0, b.sum()):
        return SimpleNamespace(status=2, fun=None, x=None, message="infeasible")
    # drive artificials out of the basis
    keep = []
    for i in range(m):
        if basis[i] >= N:
            j = next((j for j in range(N) if abs(T[i, j]) > 1e-9), None)
            if j is None:
                continue          # redundant row
            _pivot(T, i, j)
            basis[i] = j
        keep.append(i)
    T2 = np.zeros((len(keep) + 1, N + 1))
    T2[:-1, :N] = T[keep, :N]
    T2[:-1, -1] = T[keep, -1]
    basis = [basis[i] for i in keep]
    cfull = np.zeros(N)
    cfull[:k] = c[idx]
    T2[-1, :N] = cfull
    for i, bj in enumerate(basis):
        T2[-1] -= cfull[bj] * T2[i]
    st = _simplex(T2, basis, N)
    if st == 3:
        return SimpleNamespace(status=3, fun=None, x=None, message="unbounded")
    xs = np.zeros(N)
    for i, bj in enumerate(basis):
        xs[bj] = T2[i, -1]
    x = np.zeros(n)
    x[idx] = xs[:k]
    return SimpleNamespace(status=0, fun=float(c @ x), x=x, message="ok")
