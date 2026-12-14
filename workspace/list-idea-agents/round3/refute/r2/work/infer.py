"""Inference for three engine quantities from list counts (two independent multinomial arms).

Objects (all under NoLiars + NoFalseConfessions for prevalence; eps_min is the same with or without liars):
  eps_min      smallest design-effect share (P(y1 != y0)) that fits the counts       -> one-sided LCB
  b(c)         breakdown design effect of the claim pi > c                         -> one-sided LCB
  [L, U](eps)  sharp prevalence bounds under DesignEffectTV(eps)                  -> CI for the identified set

Methods:
  plugin       engine value at the sample shares (current practice)
  boot_pct     naive multinomial bootstrap, alpha-quantile of the re-computed plug-in (common repair)
  widen        (eps_min only) widen the CDF band by simultaneous one-sided max-t bounds and recompute: valid
               because eps_min is monotone in the band (proved in NOTES.md, Prop. 1)
  project      LP over a simultaneous two-sided max-t box for (F0, F1): valid by projection
"""
import numpy as np
import rlp


def counts_to_q(n):
    n = np.asarray(n, float)
    return n / n.sum()


def _cov_cdf(q, n, upto):
    """covariance of the empirical CDF at 0..upto-1 (variance uses a 0.5 pseudo-count so no se is 0)."""
    qs = (q * n + 0.5) / (n + 0.5 * len(q))
    F = np.cumsum(qs)[:upto]
    m = np.minimum.outer(F, F)
    return (m - np.outer(F, F)) / n


def _maxq(C, sides, alpha, rng, draws=10000):
    """1-alpha quantile of max_k s_k Z_k / sd_k with Z ~ N(0, C); sides +1/-1 per row, or 0 for |.|"""
    sd = np.sqrt(np.diag(C))
    Cn = C / np.outer(sd, sd)
    w, V = np.linalg.eigh(Cn)
    Z = rng.standard_normal((draws, len(sd))) @ (V * np.sqrt(np.clip(w, 0, None))).T
    S = np.where(np.asarray(sides) == 0, np.abs(Z), Z * np.asarray(sides))
    return float(np.quantile(S.max(axis=1), 1 - alpha))


def contrasts(q0, n0, q1, n1):
    """l_y = F1(y) - F0(y), u_y = F1(y+1) - F0(y), y = 0..J-1, with their joint covariance."""
    J = len(q0) - 1
    C0 = _cov_cdf(q0, n0, J)            # F0(0..J-1)
    C1 = _cov_cdf(q1, n1, J + 1)        # F1(0..J)
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    # g = M1 F1 - M0 F0
    M0 = np.vstack([np.eye(J), np.eye(J)])
    M1 = np.zeros((2 * J, J + 1))
    for y in range(J):
        M1[y, y] = 1; M1[J + y, y + 1] = 1
    g = M1 @ F1[:J + 1] - M0 @ F0[:J]
    C = M1 @ C1 @ M1.T + M0 @ C0 @ M0.T
    return g, C


def eps_min_from_band(l, u):
    """min positive variation of a path D(-1)=0, D(y) in [l_y, u_y] (y<J), D(J)=0 (taut string via LP)."""
    from scipy.optimize import linprog
    J = len(l)
    # vars D(0..J-1), p(0..J) >= 0 with p_k >= D(k) - D(k-1)
    n = 2 * J + 1
    A, b = [], []
    for k in range(J + 1):
        row = np.zeros(n)
        if k < J: row[k] += 1
        if k - 1 >= 0: row[k - 1] -= 1
        row[J + k] = -1
        A.append(row); b.append(0.0)
    c = np.r_[np.zeros(J), np.ones(J + 1)]
    bnds = [(l[y], max(l[y], u[y])) for y in range(J)] + [(0, None)] * (J + 1)
    r = linprog(c, A_ub=np.array(A), b_ub=b, bounds=bnds, method="highs")
    return float(r.fun)


def eps_min_lcb_widen(n0, n1, alpha=0.05, rng=None):
    rng = rng or np.random.default_rng(0)
    q0, q1 = counts_to_q(n0), counts_to_q(n1)
    N0, N1 = sum(n0), sum(n1)
    J = len(q0) - 1
    g, C = contrasts(q0, N0, q1, N1)
    sd = np.sqrt(np.diag(C))
    sides = [1] * J + [-1] * J        # l-hat - l <= c sd ; u - u-hat <= c sd
    c = _maxq(C, sides, alpha, rng)
    l = g[:J] - c * sd[:J]
    u = g[J:] + c * sd[J:]
    return eps_min_greedy(l, u), c


def cdf_box(n0, n1, alpha=0.05, rng=None):
    rng = rng or np.random.default_rng(0)
    q0, q1 = counts_to_q(n0), counts_to_q(n1)
    N0, N1 = sum(n0), sum(n1)
    J = len(q0) - 1
    C0, C1 = _cov_cdf(q0, N0, J), _cov_cdf(q1, N1, J + 1)
    C = np.zeros((2 * J + 1, 2 * J + 1)); C[:J, :J] = C0; C[J:, J:] = C1
    c = _maxq(C, [0] * (2 * J + 1), alpha, rng)
    sd = np.sqrt(np.diag(C))
    F0, F1 = np.cumsum(q0)[:J], np.cumsum(q1)[:J + 1]
    return (F0 - c * sd[:J], F0 + c * sd[:J], F1 - c * sd[J:], F1 + c * sd[J:]), c


def project(n0, n1, what, alpha=0.05, rng=None, eps=None, c=None):
    box, cval = cdf_box(n0, n1, alpha, rng)
    if what == "eps_min":
        return rlp.solve(None, None, "tv", box=box)
    if what == "breakdown":
        v = rlp.solve(None, None, "tv", c=c, box=box)
        return v
    if what == "bounds":
        lo = rlp.solve(None, None, "pi_min", eps=eps, box=box)
        if lo is None:
            return None
        return lo, rlp.solve(None, None, "pi_max", eps=eps, box=box)
    raise ValueError(what)


def plugin(n0, n1, what, eps=None, c=None):
    q0, q1 = counts_to_q(n0), counts_to_q(n1)
    if what == "eps_min":
        return rlp.epsmin(q0, q1)
    if what == "breakdown":
        return rlp.breakdown(q0, q1, c)
    if what == "bounds":
        return rlp.bounds(q0, q1, eps)
    raise ValueError(what)


def boot(n0, n1, what, B=200, rng=None, **kw):
    rng = rng or np.random.default_rng(0)
    N0, N1 = int(sum(n0)), int(sum(n1))
    q0, q1 = counts_to_q(n0), counts_to_q(n1)
    out = []
    for _ in range(B):
        b0 = rng.multinomial(N0, q0); b1 = rng.multinomial(N1, q1)
        out.append(plugin(b0, b1, what, **kw))
    return out


def eps_min_greedy(l, u):
    """O(J) lazy taut-string: minimal total variation of a path 0 -> boxes [l_y,u_y] -> 0, halved."""
    lo = hi = 0.0
    tv = 0.0
    for a, b in zip(l, u):
        b = max(a, b)
        if b < lo:
            tv += lo - b; lo = hi = b
        elif a > hi:
            tv += a - hi; lo = hi = a
        else:
            lo, hi = max(lo, a), min(hi, b)
    if 0 < lo:
        tv += lo
    elif 0 > hi:
        tv += -hi
    return tv / 2


def eps_min_fast(q0, q1):
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    l = [F1[y] - F0[y] for y in range(J)]
    u = [F1[y + 1] - F0[y] for y in range(J)]
    return eps_min_greedy(l, u)


# ------------------------------------------------------------------ reduced form (l, u, DiM)
# Under NoLiars + NoFalseConfessions, with D(y) = R(y) - F0(y):
#   design-effect share = PV(D) = half the total variation of the path 0, D(0..J-1), 0
#   q1 reachable  <=>  l_y <= D(y) <= u_y,  l_y = F1(y) - F0(y),  u_y = F1(y+1) - F0(y)
#   pi = DiM + sum_y D(y)
# so eps_min, b(c) and [L, U](eps) are LPs in D with data entering only through (l, u, DiM).

def reduced(q0, n0, q1, n1):
    """(l, u, DiM) and their joint covariance (multinomial, 0.5 pseudo-count in variances)."""
    J = len(q0) - 1
    C0 = _cov_cdf(q0, n0, J)
    C1 = _cov_cdf(q1, n1, J + 1)
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    M0 = np.zeros((2 * J + 1, J)); M1 = np.zeros((2 * J + 1, J + 1))
    for y in range(J):
        M0[y, y] = -1; M1[y, y] = 1            # l_y
        M0[J + y, y] = -1; M1[J + y, y + 1] = 1  # u_y
    M0[2 * J, :] = 1; M1[2 * J, :] = -1        # DiM - 1
    g = M1 @ F1[:J + 1] + M0 @ F0[:J]
    g[2 * J] += 1
    C = M1 @ C1 @ M1.T + M0 @ C0 @ M0.T
    return g, C


def band_lp(l, u, dim, objective, eps=None, c=None):
    """objective 'pv' (min design-effect share; with c: subject to pi <= c), 'pi_min', 'pi_max' (with eps)."""
    from scipy.optimize import linprog
    J = len(l)
    n = 2 * J + 1
    A, b = [], []
    for k in range(J + 1):
        row = np.zeros(n)
        if k < J: row[k] += 1
        if k - 1 >= 0: row[k - 1] -= 1
        row[J + k] = -1
        A.append(row); b.append(0.0)
    pv = np.r_[np.zeros(J), np.ones(J + 1)]
    sumD = np.r_[np.ones(J), np.zeros(J + 1)]
    if eps is not None:
        A.append(pv); b.append(eps)
    if c is not None:
        A.append(sumD); b.append(c - dim)
    if any(l[y] > u[y] + 1e-12 for y in range(J)):
        return None
    bnds = [(l[y], u[y]) for y in range(J)] + [(0, None)] * (J + 1)
    cvec = {"pv": pv, "pi_min": sumD, "pi_max": -sumD}[objective]
    r = linprog(cvec, A_ub=np.array(A), b_ub=b, bounds=bnds, method="highs")
    if r.status == 2:
        return None
    if r.status != 0:
        raise RuntimeError(r.message)
    if objective == "pv":
        return float(r.fun)
    return float(dim + r.fun) if objective == "pi_min" else float(dim - r.fun)


def plug_reduced(n0, n1, what, eps=None, c=None):
    q0, q1 = counts_to_q(n0), counts_to_q(n1)
    g, _ = reduced(q0, sum(n0), q1, sum(n1))
    J = len(q0) - 1
    l, u, dim = g[:J], g[J:2 * J], g[2 * J]
    if what == "breakdown":
        return band_lp(l, u, dim, "pv", c=c)
    if what == "bounds":
        lo = band_lp(l, u, dim, "pi_min", eps=eps)
        return None if lo is None else (lo, band_lp(l, u, dim, "pi_max", eps=eps))
    if what == "eps_min":
        return eps_min_greedy(l, u)
    raise ValueError(what)


def widen(n0, n1, what, alpha=0.05, rng=None, eps=None, c=None):
    """Band-widening confidence bounds (Prop. 1-2 in NOTES.md).
    eps_min  -> LCB;  breakdown -> LCB of b(c);  bounds -> (LCB of L(eps), UCB of U(eps)), joint level 1-alpha,
    or None when even the widened band is inconsistent with DesignEffectTV(eps) (a level-alpha rejection)."""
    rng = rng or np.random.default_rng(0)
    q0, q1 = counts_to_q(n0), counts_to_q(n1)
    g, C = reduced(q0, sum(n0), q1, sum(n1))
    J = len(q0) - 1
    sd = np.sqrt(np.diag(C))
    if what == "eps_min":
        idx, sides = list(range(2 * J)), [1] * J + [-1] * J
    elif what == "breakdown":
        idx, sides = list(range(2 * J + 1)), [1] * J + [-1] * J + [1]
    elif what == "bounds":
        idx, sides = list(range(2 * J + 1)), [1] * J + [-1] * J + [0]
    cv = _maxq(C[np.ix_(idx, idx)], sides, alpha, rng)
    l = g[:J] - cv * sd[:J]
    u = g[J:2 * J] + cv * sd[J:2 * J]
    if what == "eps_min":
        return eps_min_greedy(l, u)
    if what == "breakdown":
        return band_lp(l, u, g[2 * J] - cv * sd[2 * J], "pv", c=c)
    lo = band_lp(l, u, g[2 * J] - cv * sd[2 * J], "pi_min", eps=eps)
    hi = band_lp(l, u, g[2 * J] + cv * sd[2 * J], "pi_max", eps=eps)
    if lo is None or hi is None:
        return None
    return lo, hi


def widen_dkw(n0, n1, what, alpha=0.05, eps=None, c=None):
    """Finite-sample version: two-sided DKW-Massart bands for each arm's CDF at level alpha/2 each
    (sup|F-hat - F| <= sqrt(log(4/alpha) / (2n)) jointly with prob >= 1-alpha). Every contrast l, u, DiM is then
    bounded deterministically: |l-hat - l| <= d0 + d1, |DiM-hat - DiM| <= J d0 + (J+1) d1."""
    N0, N1 = sum(n0), sum(n1)
    q0, q1 = counts_to_q(n0), counts_to_q(n1)
    g, _ = reduced(q0, N0, q1, N1)
    J = len(q0) - 1
    d0, d1 = np.sqrt(np.log(4 / alpha) / (2 * N0)), np.sqrt(np.log(4 / alpha) / (2 * N1))
    l, u = g[:J] - (d0 + d1), g[J:2 * J] + (d0 + d1)
    dd = J * d0 + (J + 1) * d1
    if what == "eps_min":
        return eps_min_greedy(l, u)
    if what == "breakdown":
        return band_lp(l, u, g[2 * J] - dd, "pv", c=c)
    lo = band_lp(l, u, g[2 * J] - dd, "pi_min", eps=eps)
    hi = band_lp(l, u, g[2 * J] + dd, "pi_max", eps=eps)
    return None if lo is None or hi is None else (lo, hi)
