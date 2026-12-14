"""Own Python port of R list::ict.test (standard design, one treatment), written from the package source
(R/ict.test.R, GitHub SensitiveQuestions/list), quirks kept: Welch t for single inequalities, GMS screen with
sqrt(var(pi vector)), the package's chi-bar weights (incl. its J=4 formulas), df-0 tail = 0, p = min(1, 2 min)."""
import numpy as np
from scipy.stats import t as tdist, chi2, multivariate_normal


def _welch_less(x_mean, nx, y_mean, ny):
    vx = x_mean * (1 - x_mean) * nx / (nx - 1)
    vy = y_mean * (1 - y_mean) * ny / (ny - 1)
    s = vx / nx + vy / ny
    if s <= 0:
        return np.nan                       # R t.test errors ('data are essentially constant'); try() leaves NA
    se = np.sqrt(s)
    df = s ** 2 / ((vx / nx) ** 2 / (nx - 1) + (vy / ny) ** 2 / (ny - 1))
    return float(tdist.cdf((x_mean - y_mean) / se, df))


def _qp_value(p, A):
    """min_{t >= 0} (t - p)' A (t - p) by enumerating free sets (dim <= 4)."""
    k = len(p)
    best = np.inf
    for mask in range(1 << k):
        F = [i for i in range(k) if mask >> i & 1]
        B = [i for i in range(k) if not mask >> i & 1]
        t = np.zeros(k)
        if F:
            AFF = A[np.ix_(F, F)]
            rhs = AFF @ p[F] + (A[np.ix_(F, B)] @ p[B] if B else 0)
            try:
                tF = np.linalg.solve(AFF, rhs)
            except np.linalg.LinAlgError:
                tF = np.linalg.pinv(AFF) @ rhs
            if np.any(tF < -1e-12):
                continue
            t[F] = tF
        d = t - p
        best = min(best, float(d @ A @ d))
    return best


def _pcor(rho):
    P = np.linalg.pinv(rho)
    d = np.sqrt(np.diag(P))
    pc = -P / np.outer(d, d)
    np.fill_diagonal(pc, 1.0)
    return pc


def _side_p(pi, cov, single_p):
    k = len(pi)
    if k == 0:
        return None
    if k == 1:
        return single_p[0]
    sd = np.sqrt(np.diag(cov))
    rho = cov / np.outer(sd, sd)
    lam = _qp_value(pi, np.linalg.pinv(cov)) if np.any(pi < 0) else 0.0
    ac = lambda r: np.arccos(np.clip(r, -1, 1))
    w = np.full(k + 1, np.nan)
    if k == 2:
        w[2] = .5 / np.pi * ac(rho[0, 1]); w[1] = .5; w[0] = .5 - .5 / np.pi * ac(rho[0, 1])
    elif k == 3:
        r12, r13, r23 = rho[0, 1], rho[0, 2], rho[1, 2]
        p12 = (r12 - r13 * r23) / (np.sqrt(1 - r13 ** 2) * np.sqrt(1 - r23 ** 2))
        p13 = (r13 - r12 * r23) / (np.sqrt(1 - r12 ** 2) * np.sqrt(1 - r23 ** 2))
        p23 = (r23 - r12 * r13) / (np.sqrt(1 - r12 ** 2) * np.sqrt(1 - r13 ** 2))
        w[0] = .25 / np.pi * (2 * np.pi - ac(r12) - ac(r13) - ac(r23))
        w[1] = .25 / np.pi * (3 * np.pi - ac(p12) - ac(p13) - ac(p23))
        w[2] = .5 - w[0]; w[3] = .5 - w[1]
    elif k == 4:
        pc = _pcor(rho)
        w[3] = .125 / np.pi * (-4 * np.pi + ac(rho[3, 2]) + ac(rho[2, 1]) + ac(rho[3, 1]))
        w[2] = .25 / np.pi ** 2 * (ac(rho[3, 2]) * (np.pi - ac(pc[1, 0])))
        w[1] = .125 / np.pi * (8 * np.pi - ac(rho[3, 2]) + ac(rho[2, 1]) + ac(rho[3, 1]))
        w[0] = float(multivariate_normal(mean=-pi, cov=cov, allow_singular=True).cdf(np.zeros(4)))
        w[4] = .5 - w[0] - w[2]
    else:
        raise NotImplementedError("more than 4 inequalities")
    p = 0.0
    for d in range(k + 1):
        tail = (0.0 if lam >= 0 else 1.0) if d == 0 else float(chi2.sf(lam, d))
        p += w[d] * tail
    return p


def ict_test(n0, n1):
    """n0: control counts y = 0..J, n1: treated counts y = 0..J+1 (any coordinate). Returns the printed p."""
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    J = len(n0) - 1
    N0, N1 = n0.sum(), n1.sum(); n = N0 + N1
    F0 = np.cumsum(n0) / N0; F1 = np.cumsum(n1) / N1
    F0m = lambda y: F0[y] if y >= 0 else 0.0
    pi1 = np.array([F0[j] - F1[j] for j in range(J)])
    t1 = [_welch_less(F0[j], N0, F1[j], N1) for j in range(J)]
    pi0 = np.array([F1[j] - F0m(j - 1) for j in range(1, J + 1)])
    t0 = [_welch_less(F1[j], N1, F0m(j - 1), N0) for j in range(1, J + 1)]
    def cond(pi):
        v = np.var(pi, ddof=1)
        with np.errstate(divide="ignore", invalid="ignore"):
            g = np.sqrt(n) * pi / np.sqrt(v) > np.sqrt(np.log(n))
        return (pi == 0) | g
    c1, c0 = cond(pi1), cond(pi0)
    ys = np.arange(J)
    cov1 = np.empty((J, J)); cov0 = np.empty((J, J))
    for a in range(J):
        for b in range(J):
            i, j = min(a, b), max(a, b)
            cov1[a, b] = F1[i] * (1 - F1[j]) / N1 + F0[i] * (1 - F0[j]) / N0
            yi, yj = i + 1, j + 1
            cov0[a, b] = F1[yi] * (1 - F1[yj]) / N1 + F0m(yi - 1) * (1 - F0m(yj - 1)) / N0
    k1, k0 = ~c1, ~c0
    p1 = _side_p(pi1[k1], cov1[np.ix_(k1, k1)], [t for t, k in zip(t1, k1) if k])
    p0 = _side_p(pi0[k0], cov0[np.ix_(k0, k0)], [t for t, k in zip(t0, k0) if k])
    ps = [p for p in (p1, p0) if p is not None]
    if not ps:
        return 1.0
    if any(p is None or (isinstance(p, float) and np.isnan(p)) for p in ps):
        return np.nan
    return float(min(1.0, 2 * min(ps)))
