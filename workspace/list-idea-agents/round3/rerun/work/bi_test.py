"""Own implementation of the Blair-Imai (2012, Political Analysis 20(1), sec. 3.1 and appendix A.2) design-effect test.

Families (J moments each, as in the paper's appendix: p_t = sum_{k=0}^J w(J, J-k, Sigma_t) Pr(chi2_k > lambda_t)):
    pi_{y1} = F0(y) - F1(y),      y = 0..J-1      (y = J is q1[J+1] >= 0 trivially)
    pi_{y0} = F1(y) - F0(y-1),    y = 1..J        (y = 0 is q1[0] >= 0 trivially)
lambda_t = min_{pi >= 0} (pihat - pi)' Sigma^-1 (pihat - pi); p_t from the chi-bar-squared mixture at pi = 0
(weights by Monte Carlo on the active-set count); Bonferroni p = min(1, 2 min(p_0, p_1)).
Sigma: sample-analogue multinomial covariance (appendix A.2), exact linear-map form.
Variants of generalized moment selection (Andrews-Soares 2010, kappa_n = sqrt(log n), n = n0 + n1):
    "none"     : keep every moment
    "as"       : drop moment k if pihat_k / se_k > kappa_n  (se_k = sqrt(Sigma_kk), i.e. sqrt(n) pihat / sigma_k)
    "rpkg"     : list package ict.test: drop if pihat == 0 or sqrt(n) pihat / sd(pihat vector across cut points) > kappa_n
"""
import itertools
import numpy as np
from scipy.stats import chi2


def family_maps(J):
    """Return (A0, A1) per family: pi = A0 q0 + A1 q1 (q0 length J+1, q1 length J+2)."""
    C0 = np.tril(np.ones((J + 1, J + 1)))            # F0 = C0 q0
    C1 = np.tril(np.ones((J + 2, J + 2)))            # F1 = C1 q1
    # family 1: F0(y) - F1(y), y = 0..J-1
    A0_1 = C0[:J]
    A1_1 = -C1[:J]
    # family 0: F1(y) - F0(y-1), y = 1..J
    A1_0 = C1[1:J + 1]
    A0_0 = np.zeros((J, J + 1))
    for i, y in enumerate(range(1, J + 1)):
        A0_0[i] = -C0[y - 1]
    return {"y1": (A0_1, A1_1), "y0": (A0_0, A1_0)}


def mult_cov(q, n):
    return (np.diag(q) - np.outer(q, q)) / n


def proj_stat(X, W):
    """lambda(x) = min_{p >= 0} (x - p)' W (x - p) for each row x of X; and number of active (zero) components.
    Enumerate faces; the global optimum is the feasible face candidate with the smallest objective."""
    X = np.atleast_2d(X)
    N, m = X.shape
    best = np.full(N, np.inf)
    nact = np.zeros(N, int)
    for k in range(m + 1):
        for free in itertools.combinations(range(m), k):
            free = list(free)
            fixed = [i for i in range(m) if i not in free]
            P = np.zeros_like(X)
            if free:
                # minimise over p_free with p_fixed = 0: p_F = x_F + W_FF^-1 W_F,fix x_fix
                WFF = W[np.ix_(free, free)]
                WFx = W[np.ix_(free, fixed)] if fixed else np.zeros((len(free), 0))
                pF = X[:, free] + (np.linalg.solve(WFF, WFx @ X[:, fixed].T)).T if fixed else X[:, free]
                P[:, free] = pF
                feas = np.all(pF >= -1e-12, axis=1)
            else:
                feas = np.ones(N, bool)
            D = X - P
            obj = np.einsum("ij,jk,ik->i", D, W, D)
            upd = feas & (obj < best - 1e-15)
            best[upd] = obj[upd]
            nact[upd] = len(fixed)
    return best, nact


def chibar_p(lam, S, draws=400000, seed=0):
    m = S.shape[0]
    if lam <= 0:
        return 1.0, None
    if m == 1:
        return 0.5 * chi2.sf(lam, 1), np.array([0.5, 0.5])
    rng = np.random.default_rng(seed)
    W = np.linalg.inv(S)
    Z = rng.multivariate_normal(np.zeros(m), S, size=draws)
    _, nact = proj_stat(Z, W)
    w = np.bincount(nact, minlength=m + 1) / draws        # w[k] = P(df = k)
    p = w[0] * (1.0 if lam <= 0 else 0.0) + sum(w[k] * chi2.sf(lam, k) for k in range(1, m + 1))
    return float(p), w


def bi_test(n0, n1, J, gms="as", draws=400000, seed=0, verbose=False):
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    N0, N1 = n0.sum(), n1.sum()
    q0, q1 = n0 / N0, n1 / N1
    n = N0 + N1
    kappa = np.sqrt(np.log(n))
    out = {}
    for fam, (A0, A1) in family_maps(J).items():
        pi = A0 @ q0 + A1 @ q1
        S = A0 @ mult_cov(q0, N0) @ A0.T + A1 @ mult_cov(q1, N1) @ A1.T
        se = np.sqrt(np.diag(S))
        if gms == "none":
            keep = np.ones(J, bool)
        elif gms == "as":
            keep = ~(pi / se > kappa)
        elif gms == "rpkg":
            sdv = np.std(pi, ddof=1)
            keep = ~((pi == 0) | (np.sqrt(n) * pi / sdv > kappa))
        else:
            raise ValueError(gms)
        idx = np.where(keep)[0]
        if len(idx) == 0:
            out[fam] = dict(pi=pi.tolist(), keep=[], lam=0.0, p=None)
            continue
        Sk = S[np.ix_(idx, idx)]
        lam, _ = proj_stat(pi[idx][None, :], np.linalg.inv(Sk))
        lam = float(lam[0])
        p, w = chibar_p(lam, Sk, draws, seed)
        out[fam] = dict(pi=pi.tolist(), se=se.tolist(), keep=idx.tolist(), lam=lam, p=p,
                        w=None if w is None else w.tolist())
    ps = [v["p"] for v in out.values() if v["p"] is not None]
    if not ps:
        pb = 1.0
    else:
        pb = min(1.0, 2 * min(ps))     # list package doubles min even when one family has no moments left
    out["p_min"] = min(ps) if ps else None
    out["p_bonf"] = pb
    return out
