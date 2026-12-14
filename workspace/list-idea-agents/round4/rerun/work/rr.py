"""Round 4 re-run helpers (own code). Engine coordinate: sensitive answer adds 1; NO-coded lists mirrored.

Contents
- paths, counts(key) (engine-coordinate integer counts), placebo(key, rep) with independent seeds per list
- bi_shares(q0, q1): Blair-Imai type shares pi(y,1)=F0(y)-F1(y), pi(y,0)=F1(y)-F0(y-1), y=0..J
- ict_test(n0, n1): own implementation of R list::ict.test (standard design), as printed by the package
- z_bonf / exact_bonf: per-cell one-sided z and Fisher (hypergeometric) cell p-values, Bonferroni over 2J cells
"""
import os, sys, zlib
import numpy as np
from scipy.stats import norm, hypergeom, chi2, t as tdist, multivariate_normal
from scipy.optimize import nnls

R4 = "/mnt/project-files/list-idea-agents/round4"
PIPE = os.path.join(R4, "sandbox", "fields", "list_experiments", "pipeline")
BOUNDS = os.path.join(R4, "sandbox", "bounds")
LISTS = os.path.join(BOUNDS, "data", "lists.json")
RESULTS = os.path.join(R4, "rerun", "work", "results")
sys.path.insert(0, PIPE)
sys.path.insert(0, BOUNDS)
import listdata as D  # noqa: E402
import listlp as L  # noqa: E402
from runstamp import Run  # noqa: E402,F401


def counts(key):
    raw = D.load(key, "raw")
    n0, n1 = np.asarray(raw["n0"], int), np.asarray(raw["n1"], int)
    if not raw.get("affirmative", True):
        n0, n1 = n0[::-1].copy(), n1[::-1].copy()
    # cross-check with the engine's own mirroring
    e = D.load(key, "engine")
    assert np.allclose(e.q0, n0 / n0.sum()) and np.allclose(e.q1, n1 / n1.sum())
    return n0, n1, raw["J"]


def placebo(key, rep, salt=4242):
    """Random half split of the raw control arm; seed depends on (list, rep) so lists are independent.
    Pseudo-treated arm padded with an empty top cell (as artefact_check.placebo_split does)."""
    raw = D.load(key, "raw")
    n0 = np.asarray(raw["n0"], int)
    ss = np.random.SeedSequence([salt, zlib.crc32(key.encode()), rep])
    rng = np.random.default_rng(ss)
    people = rng.permutation(np.repeat(np.arange(len(n0)), n0))
    h = len(people) // 2
    a = np.bincount(people[:h], minlength=len(n0))
    b = np.concatenate([np.bincount(people[h:], minlength=len(n0)), [0]])
    return a, b, raw["J"]


def bi_shares(q0, q1):
    """Arrays (..., J+1): s1[y] = F0(y) - F1(y), s0[y] = F1(y) - F0(y-1). Works on stacked draws."""
    F0, F1 = np.cumsum(q0, -1), np.cumsum(q1, -1)
    J = q0.shape[-1] - 1
    s1 = F0 - F1[..., :J + 1]
    F0m = np.concatenate([np.zeros(F0.shape[:-1] + (1,)), F0[..., :J]], -1)
    s0 = F1[..., :J + 1] - F0m
    return s1, s0


# ------------------------------------------------------------------ R list::ict.test (own implementation)

def _welch_less(x_mean, nx, y_mean, ny):
    vx = x_mean * (1 - x_mean) * nx / (nx - 1); vy = y_mean * (1 - y_mean) * ny / (ny - 1)
    a, b = vx / nx, vy / ny
    se2 = a + b
    if se2 <= 0:
        return np.nan
    df = se2 ** 2 / (a ** 2 / (nx - 1) + b ** 2 / (ny - 1))
    return float(tdist.cdf((x_mean - y_mean) / np.sqrt(se2), df))


def _cov_moments(F0, F1, N0, N1, J):
    """Moments m=0..2J-1: first J are pi_y1(y)=F0(y)-F1(y), y=0..J-1; next J are pi_y0(y)=F1(y)-F0(y-1), y=1..J.
    Multinomial covariance: Cov(F(a),F(b)) = F(min)(1-F(max))/n within an arm, arms independent."""
    G0 = lambda y: 0.0 if y < 0 else F0[y]
    def cv(F, a, b, n):
        lo, hi = min(a, b), max(a, b)
        f = (lambda y: 0.0 if y < 0 else F[y])
        return f(lo) * (1 - f(hi)) / n
    mom = [("1", y) for y in range(J)] + [("0", y) for y in range(1, J + 1)]
    # represent each moment as (+F0 at a, -F1 at b) or (+F1 at b, -F0 at a)
    def parts(m):
        s, y = m
        return ((+1, 0, y), (-1, 1, y)) if s == "1" else ((+1, 1, y), (-1, 0, y - 1))
    M = len(mom)
    C = np.zeros((M, M))
    for i in range(M):
        for j in range(M):
            c = 0.0
            for (si, ai, yi) in parts(mom[i]):
                for (sj, aj, yj) in parts(mom[j]):
                    if ai != aj or yi < 0 or yj < 0:
                        continue
                    c += si * sj * (cv(F0, yi, yj, N0) if ai == 0 else cv(F1, yi, yj, N1))
            C[i, j] = c
    return C


def _pcor(r):
    P = np.linalg.inv(r); d = np.sqrt(np.diag(P)); pc = -P / np.outer(d, d); np.fill_diagonal(pc, 1.0)
    return pc


def _family(pi, tp, C):
    k = len(pi)
    if k == 0:
        return None
    if k == 1:
        return tp[0]
    sd = np.sqrt(np.diag(C)); r = C / np.outer(sd, sd)
    if np.any(pi < 0):
        W = np.linalg.pinv(C); ev, V = np.linalg.eigh((W + W.T) / 2)
        A = (V * np.sqrt(np.clip(ev, 0, None))).T
        mu, _ = nnls(A, A @ pi)                       # min_{mu>=0} (mu-pi)' W (mu-pi)
        lam = float((mu - pi) @ W @ (mu - pi))
    else:
        lam = 0.0
    ac = lambda x: np.arccos(np.clip(x, -1, 1)); P = np.pi
    w = np.zeros(k + 1)                                # w[d] multiplies pchisq(lam, df=d, upper)
    if k == 2:
        w[2] = .5 / P * ac(r[0, 1]); w[1] = .5; w[0] = .5 - .5 / P * ac(r[0, 1])
    elif k == 3:
        pc = _pcor(r)
        w[0] = .25 / P * (2 * P - ac(r[0, 1]) - ac(r[0, 2]) - ac(r[1, 2]))
        w[1] = .25 / P * (3 * P - ac(pc[0, 1]) - ac(pc[0, 2]) - ac(pc[1, 2]))
        w[2] = .5 - w[0]; w[3] = .5 - w[1]
    elif k == 4:   # as printed in the package source (R indices [4,3],[3,2],[4,2],partial[2,1])
        pc = _pcor(r)
        w[3] = .125 / P * (-4 * P + ac(r[3, 2]) + ac(r[2, 1]) + ac(r[3, 1]))
        w[2] = .25 / P ** 2 * (ac(r[3, 2]) * (P - ac(pc[1, 0])))
        w[1] = .125 / P * (8 * P - ac(r[3, 2]) + ac(r[2, 1]) + ac(r[3, 1]))
        w[0] = float(multivariate_normal(mean=-pi, cov=C, allow_singular=True).cdf(np.zeros(4)))
        w[4] = .5 - w[0] - w[2]
    else:
        raise NotImplementedError
    return float(sum(w[d] * (chi2.sf(lam, d) if d > 0 else 0.0) for d in range(k + 1)))


def ict_test(n0, n1, gms=True):
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    J = len(n0) - 1; N0, N1 = n0.sum(), n1.sum(); n = N0 + N1
    F0 = np.cumsum(n0) / N0; F1 = np.cumsum(n1) / N1
    G0 = lambda y: 0.0 if y < 0 else F0[y]
    pi1 = np.array([F0[y] - F1[y] for y in range(J)])
    pi0 = np.array([F1[y] - G0(y - 1) for y in range(1, J + 1)])
    t1 = np.array([_welch_less(F0[y], N0, F1[y], N1) for y in range(J)])
    t0 = np.array([_welch_less(F1[y], N1, G0(y - 1), N0) for y in range(1, J + 1)])
    C = _cov_moments(F0, F1, N0, N1, J)
    def keep(pi):
        drop = pi == 0
        if gms and len(pi) > 1:
            v = np.var(pi, ddof=1)
            if v > 0:
                drop = drop | (np.sqrt(n) * pi / np.sqrt(v) > np.sqrt(np.log(n)))
        return ~drop
    k1, k0 = keep(pi1), keep(pi0)
    i1 = np.where(k1)[0]; i0 = J + np.where(k0)[0]
    p1 = _family(pi1[k1], t1[k1], C[np.ix_(i1, i1)])
    p0 = _family(pi0[k0], t0[k0], C[np.ix_(i0, i0)])
    ps = [p for p in (p1, p0) if p is not None and not np.isnan(p)]
    return dict(p_y1=p1, p_y0=p0, p=min(1.0, 2 * min(ps)) if ps else 1.0)


# ------------------------------------------------------------------ cell tests, vectorised over rows

def cell_tests(c0, c1, N0, N1, J):
    """c0: (R, J+1) cumulative control counts (<= y), c1: (R, J+2) cumulative treated counts.
    Returns (pz, pe): (R, 2J) one-sided z and exact Fisher p-values for the 2J non-trivial BI cells."""
    N = N0 + N1
    F0, F1 = c0 / N0, c1 / N1
    pz, pe = [], []
    def zp(a, v):
        se = np.sqrt(v)
        return np.where(se > 0, norm.cdf(a / np.where(se > 0, se, 1)), np.where(a < 0, 0.0, 1.0))
    for y in range(J):          # deflation: pi(y,1) = F0(y) - F1(y) >= 0 ; small control count at or below y is evidence
        pz.append(zp(F0[:, y] - F1[:, y], F0[:, y] * (1 - F0[:, y]) / N0 + F1[:, y] * (1 - F1[:, y]) / N1))
        oc, ot = c0[:, y], c1[:, y]
        pe.append(hypergeom.cdf(oc, N, oc + ot, N0))
    for y in range(1, J + 1):   # inflation: pi(y,0) = F1(y) - F0(y-1) >= 0
        pz.append(zp(F1[:, y] - F0[:, y - 1], F0[:, y - 1] * (1 - F0[:, y - 1]) / N0 + F1[:, y] * (1 - F1[:, y]) / N1))
        oc, ot = c0[:, y - 1], c1[:, y]
        pe.append(hypergeom.sf(oc - 1, N, oc + ot, N0))
    return np.stack(pz, 1), np.stack(pe, 1)
