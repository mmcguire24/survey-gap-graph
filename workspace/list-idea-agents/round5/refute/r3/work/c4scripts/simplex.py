"""Small dense two-phase simplex (numpy only), written when scipy was not installed in this sandbox (the engine
bounds/listlp.py, which imports scipy.optimize.linprog, could not run then; c4_1_identification.py now cross-checks every LP against scipy HiGHS). min c'x s.t. A_eq x = b_eq,
A_ub x <= b_ub, x >= 0. Dantzig pricing with a switch to Bland's rule after degenerate stalls."""
import numpy as np

TOL = 1e-10


def _pivot(T, r, c):
    T[r] /= T[r, c]
    col = T[:, c].copy(); col[r] = 0.0
    T -= np.outer(col, T[r])


def _run(T, basis, allowed, max_iter=50000):
    """Tableau T: rows 0..m-1 constraints, last row = reduced costs (minimize); last column = rhs."""
    m = T.shape[0] - 1
    stall = 0; last = None
    for _ in range(max_iter):
        rc = T[-1, :-1].copy(); rc[~allowed] = 0.0
        if stall > 50:
            cand = np.where(rc < -1e-9)[0]
            if len(cand) == 0:
                return "optimal"
            c = cand[0]
        else:
            c = int(np.argmin(rc))
            if rc[c] >= -1e-9:
                return "optimal"
        col = T[:m, c]
        pos = col > 1e-9
        if not pos.any():
            return "unbounded"
        ratio = np.full(m, np.inf); ratio[pos] = T[:m, -1][pos] / col[pos]
        rmin = ratio.min()
        ties = np.where(ratio <= rmin + 1e-12)[0]
        r = ties[np.argmin(np.array(basis)[ties])] if stall > 50 else ties[0]
        obj = T[-1, -1]
        _pivot(T, r, c); basis[r] = c
        stall = stall + 1 if abs(T[-1, -1] - obj) < 1e-13 else 0
    return "iteration_limit"


def linprog(c, A_eq=None, b_eq=None, A_ub=None, b_ub=None):
    c = np.asarray(c, float); n = len(c)
    rows, rhs = [], []
    nslack = 0 if A_ub is None else len(A_ub)
    if A_eq is not None:
        for a, b in zip(np.asarray(A_eq, float), np.asarray(b_eq, float)):
            rows.append(np.concatenate([a, np.zeros(nslack)])); rhs.append(b)
    if A_ub is not None:
        for i, (a, b) in enumerate(zip(np.asarray(A_ub, float), np.asarray(b_ub, float))):
            s = np.zeros(nslack); s[i] = 1.0
            rows.append(np.concatenate([a, s])); rhs.append(b)
    A = np.array(rows); b = np.array(rhs); m, N = A.shape
    neg = b < 0; A[neg] *= -1; b[neg] *= -1
    # phase 1
    T = np.zeros((m + 1, N + m + 1)); T[:m, :N] = A; T[:m, N:N + m] = np.eye(m); T[:m, -1] = b
    T[-1, :N] = -A.sum(0); T[-1, -1] = -b.sum()
    basis = list(range(N, N + m))
    allowed = np.ones(N + m, bool)
    st = _run(T, basis, allowed)
    if T[-1, -1] < -1e-7:
        return dict(status="infeasible", fun=np.nan, x=None)
    # drive artificials out of the basis; drop redundant rows
    keep = []
    for r in range(m):
        if basis[r] >= N:
            nz = np.where(np.abs(T[r, :N]) > 1e-9)[0]
            if len(nz):
                _pivot(T, r, nz[0]); basis[r] = nz[0]; keep.append(r)
        else:
            keep.append(r)
    T = np.vstack([T[keep][:, list(range(N)) + [N + m]], np.zeros(N + 1)])
    basis = [basis[r] for r in keep]
    cc = np.concatenate([c, np.zeros(nslack)])
    T[-1, :N] = cc; T[-1, -1] = 0.0
    for i, bj in enumerate(basis):
        T[-1] -= cc[bj] * T[i]
    st = _run(T, basis, np.ones(N, bool))
    x = np.zeros(N)
    for i, bj in enumerate(basis):
        x[bj] = T[i, -1]
    return dict(status=st, fun=float(cc @ x), x=x[:n])
