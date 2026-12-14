"""Shared shape tools for b1 (control count as a sum of J binary items).

pb_pmf(p)            Poisson-binomial pmf of independent Bernoulli(p_j), j=1..J (law of a list of independent items)
eps_int(q)           interior privacy loss max_{1<=y<=J} |log q(y-1)/q(y)| (inf if a cell is 0)
pb_mle(n)            maximum-likelihood Poisson-binomial fit to counts n (multistart)
binmix_npmle(n)      NPMLE of a mixture of Binomial(J, p) over a grid of p (EM), i.e. the projection on the
                     binomial moment cone (every binomial / beta-binomial / binomial-logistic control model lives there)
loglik(n, q)         multinomial log-likelihood
"""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom


def pb_pmf(p):
    q = np.array([1.0])
    for pj in p:
        q = np.convolve(q, [1 - pj, pj])
    return q


def eps_int(q):
    q = np.asarray(q, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = q[:-1] / q[1:]
        v = np.abs(np.log(r))
    v[~np.isfinite(v)] = np.inf
    return float(np.max(v))


def loglik(n, q):
    n = np.asarray(n, float); q = np.asarray(q, float)
    m = n > 0
    if np.any(q[m] <= 0):
        return -np.inf
    return float((n[m] * np.log(q[m])).sum())


def pb_mle(n, starts=60, seed=0):
    n = np.asarray(n, float); J = len(n) - 1
    rng = np.random.default_rng(seed)
    def f(th):
        p = 1 / (1 + np.exp(-th))
        q = np.clip(pb_pmf(p), 1e-300, None)
        return -(n * np.log(q)).sum()
    best = None
    for s in range(starts):
        th0 = rng.normal(0, 2, J)
        r = minimize(f, th0, method="L-BFGS-B", bounds=[(-30, 30)] * J)
        if best is None or r.fun < best.fun:
            best = r
    p = np.sort(1 / (1 + np.exp(-best.x)))
    return p, pb_pmf(p)


GRID = np.linspace(0, 1, 401)


def binmix_npmle(n, iters=20000, tol=1e-12):
    n = np.asarray(n, float); J = len(n) - 1
    B = binom.pmf(np.arange(J + 1)[:, None], J, GRID[None, :])   # (J+1) x G
    w = np.full(len(GRID), 1 / len(GRID))
    N = n.sum(); prev = -np.inf
    for it in range(iters):
        q = B @ w
        ll = loglik(n, q)
        if ll - prev < tol and it > 50:
            break
        prev = ll
        # EM: w_g <- w_g * sum_y n_y B_yg / q_y / N
        with np.errstate(divide="ignore", invalid="ignore"):
            ratio = np.where(q > 0, n / q, 0.0)
        w = w * (B.T @ ratio) / N
    q = B @ w
    return w, q


def lr_stat(n, qfit):
    n = np.asarray(n, float)
    qhat = n / n.sum()
    return 2 * (loglik(n, qhat) - loglik(n, qfit))


def binmix_mle(n, K=3, starts=20, seed=0):
    """MLE over mixtures of K binomials (K = 3 reaches every point of the binomial moment cone for J <= 4,
    see NOTES.md); checked against binmix_npmle on the real arms."""
    n = np.asarray(n, float); J = len(n) - 1; y = np.arange(J + 1)
    rng = np.random.default_rng(seed)
    def unpack(th):
        p = 1 / (1 + np.exp(-th[:K])); a = np.r_[th[K:], 0.0]; w = np.exp(a - a.max()); w /= w.sum()
        return p, w
    def qof(th):
        p, w = unpack(th)
        return binom.pmf(y[:, None], J, p[None, :]) @ w
    def f(th):
        return -(n * np.log(np.clip(qof(th), 1e-300, None))).sum()
    best = None
    for s in range(starts):
        th0 = np.r_[rng.normal(0, 2, K), rng.normal(0, 1, K - 1)]
        r = minimize(f, th0, method="L-BFGS-B", bounds=[(-30, 30)] * (2 * K - 1))
        if best is None or r.fun < best.fun:
            best = r
    return unpack(best.x), qof(best.x)
