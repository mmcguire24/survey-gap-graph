"""Exact within-stratum permutation tests of no cross-list spillover into list j (sharp null: Y_j depends on own arm
only), and the factorial double-difference estimator of joint prevalence."""
import numpy as np


def dd_joint(Yj, Yk, Tj, Tk):
    m = lambda a, b: (Yj * Yk)[(Tj == a) & (Tk == b)].mean()
    return m(1, 1) - m(1, 0) - m(0, 1) + m(0, 0)


def _contrasts(Yj, Tj, TK):
    """TK: (n,) or (B, n) arm vectors of the sending list. Returns add (effect of TK among Tj=0), int (difference of
    TK effects between Tj arms), pool (TK effect ignoring Tj), each standardized by its Neyman SE."""
    TK = np.atleast_2d(TK)
    out = {}
    cell = {}
    for a in (0, 1):
        for b in (0, 1):
            msk = (Tj == a)[None, :] & (TK == b)
            n = msk.sum(1)
            s1 = (msk * Yj).sum(1); s2 = (msk * Yj ** 2).sum(1)
            mu = s1 / n; var = (s2 - n * mu ** 2) / (n - 1)
            cell[(a, b)] = (mu, var / n)
    add = cell[(0, 1)][0] - cell[(0, 0)][0]; vadd = cell[(0, 1)][1] + cell[(0, 0)][1]
    it = (cell[(1, 1)][0] - cell[(1, 0)][0]) - add; vit = vadd + cell[(1, 1)][1] + cell[(1, 0)][1]
    m1 = (TK == 1); n1 = m1.sum(1); n0 = (~m1).sum(1)
    mu1 = (m1 * Yj).sum(1) / n1; mu0 = ((~m1) * Yj).sum(1) / n0
    v1 = ((m1 * Yj ** 2).sum(1) - n1 * mu1 ** 2) / (n1 - 1) / n1; v0 = (((~m1) * Yj ** 2).sum(1) - n0 * mu0 ** 2) / (n0 - 1) / n0
    out['add'] = add / np.sqrt(vadd); out['int'] = it / np.sqrt(vit); out['pool'] = (mu1 - mu0) / np.sqrt(v1 + v0)
    out['raw_int'] = it; out['raw_add'] = add
    return out


def perm_within(T_other, Tj, B, rng):
    """Permute rows of T_other (n,) or (n, K) within strata of Tj; returns (B, n[, K])."""
    n = len(Tj)
    idx = np.empty((B, n), dtype=int)
    for a in (0, 1):
        pos = np.flatnonzero(Tj == a)
        perm = np.argsort(rng.random((B, len(pos))), axis=1)
        idx[:, pos] = pos[perm]
    return T_other[idx]


def spill_test(Yj, Tj, Tk, B, rng):
    obs = _contrasts(Yj, Tj, Tk)
    P = perm_within(Tk, Tj, B, rng)
    pm = _contrasts(Yj, Tj, P)
    return {k: float((1 + (np.abs(pm[k]) >= np.abs(obs[k][0]) - 1e-12).sum()) / (B + 1)) for k in ('add', 'int', 'pool')}, obs


def spill_test_maxk(Yj, Tj, Tothers, B, rng):
    """Joint test over several sending lists: statistic max_k |standardized contrast|; rows of Tothers (n, K)
    permuted jointly within Tj strata."""
    K = Tothers.shape[1]
    obs = [_contrasts(Yj, Tj, Tothers[:, c]) for c in range(K)]
    P = perm_within(Tothers, Tj, B, rng)  # (B, n, K)
    pm = [_contrasts(Yj, Tj, P[:, :, c]) for c in range(K)]
    res = {}
    for s in ('add', 'int', 'pool'):
        o = max(abs(float(obs[c][s][0])) for c in range(K))
        mx = np.max(np.abs(np.stack([pm[c][s] for c in range(K)])), axis=0)
        res[s] = float((1 + (mx >= o - 1e-12).sum()) / (B + 1))
    return res, obs
