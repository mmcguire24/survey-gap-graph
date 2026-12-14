"""Library for idea C5-ADM: the full shift-by-one law among direct admitters (distributional Placebo Test I).

Held on every component: no liars and no false confessions on the list and on the direct question; only the
design effect is relaxed. Then a direct admitter (D = 1) holds the trait, a treated admitter reports Y1 + 1, and
with T randomized independently of D (direct asked first), W = Y - T has the law of Y0 | D=1 in control and of
Y1 | D=1 in treatment. No design effect among admitters  <=>  W independent of T given D = 1 (exactly testable
by permuting T among admitters). Aronow, Coppock, Crawford and Green (2015) Placebo Test I tests only
E[W | T=1, D=1] = E[W | T=0, D=1].
"""
import math
import numpy as np
import mstats


def accg_placebo1(y1, y0):
    """ACCG (2015) Placebo Test I: beta = mean(Y | T=1, D=1) - mean(Y | T=0, D=1), SE from the two sample
    variances (ddof=1), two-sided p = 2 Phi(-|beta - 1| / SE)."""
    b = y1.mean() - y0.mean()
    se = math.sqrt(y1.var(ddof=1) / len(y1) + y0.var(ddof=1) / len(y0))
    return b, se, 2 * mstats.norm_sf(abs(b - 1) / se)


def _stats(Tm, oh, Wv):
    """Tm: (B, n) 0/1 treatment matrices; oh: (n, C) one-hot of W; Wv: (n,) values. Returns mean diff,
    Pearson chi-square and KS statistic for each row."""
    n1 = Tm.sum(1, keepdims=True); n0 = Tm.shape[1] - n1
    c1 = Tm @ oh; tot = oh.sum(0, keepdims=True); c0 = tot - c1
    N = Tm.shape[1]
    e1 = n1 * tot / N; e0 = n0 * tot / N
    with np.errstate(divide="ignore", invalid="ignore"):
        chi = np.nansum(np.where(e1 > 0, (c1 - e1) ** 2 / e1, 0) + np.where(e0 > 0, (c0 - e0) ** 2 / e0, 0), 1)
    F1 = np.cumsum(c1, 1) / n1; F0 = np.cumsum(c0, 1) / n0
    ks = np.abs(F1 - F0).max(1)
    md = (Tm @ Wv) / n1[:, 0] - ((1 - Tm) @ Wv) / n0[:, 0]
    return np.abs(md), chi, ks


def perm_tests(W, T, B, rng):
    """Exact permutation p-values (T permuted among admitters) for |mean diff|, chi-square and KS of W by T."""
    cats = np.unique(W)
    oh = (W[:, None] == cats[None, :]).astype(float)
    Wv = W.astype(float)
    obs = _stats(T[None, :].astype(float), oh, Wv)
    P = np.array([rng.permutation(T) for _ in range(B)], float)
    perm = _stats(P, oh, Wv)
    return {k: float((1 + (pv >= ov[0] - 1e-12).sum()) / (B + 1)) for k, ov, pv in
            zip(("mean_perm", "chi2_perm", "ks_perm"), obs, perm)}
