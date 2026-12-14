"""strata_perm_chi2 shared by real_accg.py and placebo_accg.py."""
import numpy as np
import adm as A


def strata_perm_chi2(W, T, D, Bp, rng):
    """Exact permutation of T within each D stratum; statistic = sum over strata of the W x T chi-square."""
    obs, perm = 0.0, np.zeros(Bp)
    for s in (0, 1):
        m = D == s
        w, t = W[m], T[m]
        cats = np.unique(w); oh = (w[:, None] == cats[None, :]).astype(float)
        obs += A._stats(t[None, :].astype(float), oh, w.astype(float))[1][0]
        P = np.array([rng.permutation(t) for _ in range(Bp)], float)
        perm += A._stats(P, oh, w.astype(float))[1]
    return obs, float((1 + (perm >= obs - 1e-9).sum()) / (Bp + 1))
