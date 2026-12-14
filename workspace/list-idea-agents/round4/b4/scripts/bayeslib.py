"""Robust-Bayes (Giacomini-Kitagawa) and frequentist comparators for the W1-budget list model (no liars, no false
confessions). The identified set for prevalence is [l(phi), u(phi)] in closed form (otlib.vec_bounds), so GK's
posterior quantities are exact functions of Dirichlet draws of phi = (q0, q1)."""
import numpy as np
from scipy.stats import norm
import otlib as O


def dirichlet(rng, counts, R, a=0.5):
    g = rng.gamma(np.asarray(counts, float) + a, size=(R, len(counts)))
    return g / g.sum(1, keepdims=True)


def multinom_boot(rng, counts, R):
    counts = np.asarray(counts, int)
    return rng.multinomial(counts.sum(), counts / counts.sum(), size=R) / counts.sum()


def smallest_region(lo, hi, alpha=0.95, grid=80):
    """Shortest [a, b] with share >= alpha of draws having a <= lo and hi <= b (GK robust credible region).
    lo, hi: nonempty draws only. Returns (a, b) or None."""
    N = len(lo)
    if N == 0:
        return None
    k = int(np.ceil(alpha * N))
    best = None
    for a in np.quantile(lo, np.linspace(0, 1 - alpha, grid)):
        m = lo >= a - 1e-15
        if m.sum() < k:
            continue
        b = np.partition(hi[m], k - 1)[k - 1]
        if best is None or b - a < best[1] - best[0]:
            best = (float(a), float(b))
    return best


def gk(Q0, Q1, w, alpha=0.95):
    lo, hi, wm = O.vec_bounds(Q0, Q1, w)
    ne = lo <= hi + 1e-12
    out = dict(p_empty=float(1 - ne.mean()))
    if ne.sum() == 0:
        out.update(mean_set=None, region=None)
        return out
    out["mean_set"] = (float(lo[ne].mean()), float(hi[ne].mean()))
    out["region"] = smallest_region(lo[ne], hi[ne], alpha)
    return out


def wilson_lcb(p, n, z):
    den = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (c - r) / den)


def bonferroni_projection(q0, q1, n0, n1, w, alpha=0.95):
    """Valid (conservative) CI for the W1-budget identified set: simultaneous Bonferroni intervals for the 2J CDF
    differences and one-sided Wilson bounds for q1[J+1] and q1[0], then the extreme bounds over that box."""
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    m = 2 * J + 2
    z2 = norm.ppf(1 - (1 - alpha) / (2 * m)); z1 = norm.ppf(1 - (1 - alpha) / m)
    def mindist(dvals, v):
        return float(np.clip(np.abs(dvals) - z2 * np.sqrt(v), 0, None).sum())
    d = F0[:J] - F1[:J]; vd = F0[:J] * (1 - F0[:J]) / n0 + F1[:J] * (1 - F1[:J]) / n1
    e = F0[:J] - F1[1:J + 1]; ve = F0[:J] * (1 - F0[:J]) / n0 + F1[1:J + 1] * (1 - F1[1:J + 1]) / n1
    top = wilson_lcb(q1[J + 1], n1, z1); bot = wilson_lcb(q1[0], n1, z1)
    lo = max(top, top + mindist(d, vd) - w)
    hi = min(1 - bot, 1 - bot - mindist(e, ve) + w)
    return (lo, hi) if lo <= hi else None


def bi_projection(q0, q1):
    """BI type shares of (q0, q1) with negative shares set to 0 and renormalised; returns (q0, q1, n_zero, shares)."""
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    s1 = np.array([F0[y] - F1[y] for y in range(J + 1)])
    s0 = np.array([F1[y] - (F0[y - 1] if y else 0.0) for y in range(J + 1)])
    s1, s0 = np.clip(s1, 0, None), np.clip(s0, 0, None)
    tot = s1.sum() + s0.sum(); s1, s0 = s1 / tot, s0 / tot
    Q0 = s0 + s1
    Q1 = np.zeros(J + 2); Q1[:J + 1] += s0; Q1[1:] += s1
    return Q0, Q1, int((s1 < 1e-12).sum() + (s0 < 1e-12).sum()), (s0, s1)
