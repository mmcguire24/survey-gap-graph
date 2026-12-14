"""b2 helpers: design-based (randomization) tests and bounds for list experiments, and anytime-valid e-processes.

Coordinates: everything works in the engine coordinate (the sensitive answer adds 1 to the treated count; NO-coded
lists are mirrored), i.e. counts n0[y], y=0..J (control) and n1[y], y=0..J+1 (treated).

Potential outcomes: unit i has Y_i(0) (control count, 0..J) and Y_i(1) (treated count, 0..J+1); its list effect is
tau_i = Y_i(1) - Y_i(0).

Design effect side: deflation cells y = 0..J-1 (BI inequality pi(y,1) = F0(y) - F1(y) >= 0),
inflation cells y = 1..J (BI inequality pi(y,0) = F1(y) - F0(y-1) >= 0). 2J non-trivial cells.
"""
import os, sys
import numpy as np
from scipy.stats import norm, hypergeom

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "..", "sandbox", "fields", "list_experiments", "pipeline"))
BOUNDS = os.path.abspath(os.path.join(HERE, "..", "..", "sandbox", "bounds"))
LISTS = os.path.join(BOUNDS, "data", "lists.json")
sys.path.insert(0, PIPE)
sys.path.insert(0, BOUNDS)
import listdata as D  # noqa: E402
import listlp as L  # noqa: E402


def counts(key):
    """Engine-coordinate integer counts (n0, n1, J)."""
    d = D.load(key, coordinate="engine")
    n0, n1 = np.asarray(d.n0, int), np.asarray(d.n1, int)
    if not d.affirmative:
        n0, n1 = n0[::-1].copy(), n1[::-1].copy()
    return n0, n1, d.J


def counts_of(listdata):
    n0, n1 = np.asarray(listdata.n0, int), np.asarray(listdata.n1, int)
    if not listdata.affirmative:
        n0, n1 = n0[::-1].copy(), n1[::-1].copy()
    return n0, n1, listdata.J


# ------------------------------------------------------------------ Blair-Imai (2012) asymptotic test

def bi_test(n0, n1):
    """Per-inequality one-sided z p-values for the 2J non-trivial BI inequalities, and two summaries:
    kict = min(1, 2 * min p)  (the 'Bonferroni' p printed by Tsai's kict deff; reproduces 0.0439 on KCG97_1)
    bonf = min(1, 2J * min p) (Bonferroni over all 2J non-trivial inequalities)."""
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    J = len(n0) - 1
    N0, N1 = n0.sum(), n1.sum()
    F0, F1 = np.cumsum(n0) / N0, np.cumsum(n1) / N1
    ps = {}
    for y in range(J):                       # deflation cells
        a = F0[y] - F1[y]
        se = np.sqrt(F0[y] * (1 - F0[y]) / N0 + F1[y] * (1 - F1[y]) / N1)
        ps[("defl", y)] = float(norm.cdf(a / se)) if se > 0 else (0.0 if a < 0 else 1.0)
    for y in range(1, J + 1):                # inflation cells
        b = F1[y] - F0[y - 1]
        se = np.sqrt(F0[y - 1] * (1 - F0[y - 1]) / N0 + F1[y] * (1 - F1[y]) / N1)
        ps[("infl", y)] = float(norm.cdf(b / se)) if se > 0 else (0.0 if b < 0 else 1.0)
    mp = min(ps.values())
    return dict(cells=ps, minp=mp, kict=min(1.0, 2 * mp), bonf=min(1.0, 2 * J * mp))


# ------------------------------------------------------------------ exact (randomization) cell tests

def _cell_obs(n0, n1, side, y):
    """Return (oc, ot): control and treated counts at or below the cell threshold.
    deflation y: oc = #control <= y, ot = #treated <= y.
    inflation y: oc = #control <= y-1, ot = #treated <= y."""
    c0, c1 = np.cumsum(n0), np.cumsum(n1)
    if side == "defl":
        return int(c0[y]), int(c1[y])
    return int(c0[y - 1]), int(c1[y])


def cell_p(n0, n1, side, y, j=0):
    """Exact randomization p-value (complete randomization, arm sizes fixed) for the composite null
    'at most j units cross the cell threshold the wrong way':
      deflation y: #{i: Y_i(0) >= y+1, Y_i(1) <= y} <= j   (j = 0 is implied by tau_i >= 0 for all i)
      inflation y: #{i: Y_i(0) <= y-1, Y_i(1) >= y+1} <= j (j = 0 is implied by tau_i <= 1 for all i)
    With j = 0 this is a one-sided Fisher exact test on the 2x2 table arm x 1{count at/below threshold}."""
    n0, n1 = np.asarray(n0, int), np.asarray(n1, int)
    N0, N = int(n0.sum()), int(n0.sum() + n1.sum())
    oc, ot = _cell_obs(n0, n1, side, y)
    if side == "defl":
        U = max(0, oc + ot - j)
        U = min(U, N)
        return float(hypergeom.cdf(oc, N, U, N0))          # P(S <= oc), S ~ #controls among U
    U = min(N, oc + ot + j)
    return float(hypergeom.sf(oc - 1, N, U, N0))           # P(S >= oc)


def cells(J):
    return [("defl", y) for y in range(J)] + [("infl", y) for y in range(1, J + 1)]


def exact_test(n0, n1):
    """Exact design-based test of the bounded null 0 <= tau_i <= 1 for all i (testable content of 'no design
    effect' whatever the sensitive answers): Bonferroni over the 2J one-sided Fisher cell tests."""
    J = len(n0) - 1
    ps = {c: cell_p(n0, n1, c[0], c[1]) for c in cells(J)}
    mp = min(ps.values())
    return dict(cells=ps, minp=mp, bonf=min(1.0, 2 * J * mp), kict_style=min(1.0, 2 * mp))


def cell_lcb(n0, n1, side, y, alpha):
    """Smallest j whose cell p-value exceeds alpha: an exact 1-alpha lower confidence bound on the number of units
    crossing the cell threshold the wrong way (p is increasing in j)."""
    N = int(np.sum(n0) + np.sum(n1))
    if cell_p(n0, n1, side, y, 0) > alpha:
        return 0
    lo, hi = 0, N
    while hi - lo > 1:          # invariant: p(lo) <= alpha < p(hi)  (p(N) = 1)
        mid = (lo + hi) // 2
        if cell_p(n0, n1, side, y, mid) > alpha:
            hi = mid
        else:
            lo = mid
    return hi


def movers_lcb(n0, n1, alpha=0.05):
    """Exact 1-alpha lower confidence bound on #{i: tau_i < 0} + #{i: tau_i > 1}, the smallest number of sample
    respondents whose control-item count must differ between arms (under no liars and no false confessions).
    Bonferroni over the 2J cells; within each side the max over cells."""
    J = len(n0) - 1
    a = alpha / (2 * J)
    d = max(cell_lcb(n0, n1, "defl", y, a) for y in range(J))
    u = max(cell_lcb(n0, n1, "infl", y, a) for y in range(1, J + 1))
    return dict(deflation=d, inflation=u, total=d + u)


def two_gap_plugin(n0, n1):
    """Plug-in two-gap quantity N*(max_y [F1(y)-F0(y)]^+ + max_y [F0(y-1)-F1(y)]^+) / N as a share."""
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    J = len(n0) - 1
    F0, F1 = np.cumsum(n0) / n0.sum(), np.cumsum(n1) / n1.sum()
    d = max([0.0] + [F1[y] - F0[y] for y in range(J)])
    u = max([0.0] + [F0[y - 1] - F1[y] for y in range(1, J + 1)])
    return d + u


def eps_min_engine(n0, n1, J):
    ld = L.ListData(J, list(map(float, n0)), list(map(float, n1)), True, "x")
    return L.min_design_effect(ld, [L.NoLiars(), L.NoFalseConfessions()])


# ------------------------------------------------------------------ faithful port of list::ict.test (R package)
# Port of SensitiveQuestions/list R/ict.test.R (standard design, one sensitive item, J <= 4 so no Monte Carlo
# weights): Welch one-sided t-test per inequality, GMS screening with the package's var-of-vector rule,
# chi-bar-squared LR test per family (lambda by QP), package weights for 2, 3, 4 kept inequalities, and the
# printed 'Bonferroni-corrected p-value' = min(1, 2 * min(p.y1, p.y0)).

from scipy.stats import t as _tdist, chi2 as _chi2, multivariate_normal as _mvn
from scipy.optimize import nnls as _nnls


def _welch_less(xm, xn, ym, yn):
    """p of t.test(x, y, alternative='less') for 0/1 vectors with means xm, ym and sizes xn, yn."""
    vx = xm * (1 - xm) * xn / (xn - 1)
    vy = ym * (1 - ym) * yn / (yn - 1)
    se2 = vx / xn + vy / yn
    if se2 <= 0:
        return float("nan")
    tt = (xm - ym) / np.sqrt(se2)
    df = se2 ** 2 / ((vx / xn) ** 2 / (xn - 1) + (vy / yn) ** 2 / (yn - 1))
    return float(_tdist.cdf(tt, df))


def _pcor(rho):
    P = np.linalg.inv(rho)
    d = np.sqrt(np.diag(P))
    pc = -P / np.outer(d, d)
    np.fill_diagonal(pc, 1.0)
    return pc


def _family_p(pi, tp, cov, rho):
    k = len(pi)
    if k == 0:
        return None
    if k == 1:
        return tp[0]
    W = np.linalg.pinv(cov)
    if np.any(pi < 0):
        ev, V = np.linalg.eigh((W + W.T) / 2)
        Lt = (V * np.sqrt(np.clip(ev, 0, None))).T          # Lt' Lt = W
        mu, _ = _nnls(Lt, Lt @ pi)
        lam = float((mu - pi) @ W @ (mu - pi))
    else:
        lam = 0.0
    w = np.full(k + 1, np.nan)
    ac = lambda r: np.arccos(np.clip(r, -1, 1))
    pi_ = np.pi
    if k == 2:
        w[2] = .5 / pi_ * ac(rho[0, 1]); w[1] = .5; w[0] = .5 - .5 / pi_ * ac(rho[0, 1])
    elif k == 3:
        r = rho
        p12 = (r[0, 1] - r[0, 2] * r[1, 2]) / (np.sqrt(1 - r[0, 2] ** 2) * np.sqrt(1 - r[1, 2] ** 2))
        p13 = (r[0, 2] - r[0, 1] * r[2, 1]) / (np.sqrt(1 - r[0, 1] ** 2) * np.sqrt(1 - r[2, 1] ** 2))
        p23 = (r[1, 2] - r[1, 0] * r[2, 0]) / (np.sqrt(1 - r[1, 0] ** 2) * np.sqrt(1 - r[2, 0] ** 2))
        w[0] = .25 / pi_ * (2 * pi_ - ac(r[0, 1]) - ac(r[0, 2]) - ac(r[1, 2]))
        w[1] = .25 / pi_ * (3 * pi_ - ac(p12) - ac(p13) - ac(p23))
        w[2] = .5 - w[0]; w[3] = .5 - w[1]
    elif k == 4:
        r = rho; pc = _pcor(rho)
        w[3] = .125 / pi_ * (-4 * pi_ + ac(r[3, 2]) + ac(r[2, 1]) + ac(r[3, 1]))
        w[2] = .25 / pi_ ** 2 * (ac(r[3, 2]) * (pi_ - ac(pc[1, 0])))
        w[1] = .125 / pi_ * (8 * pi_ - ac(r[3, 2]) + ac(r[2, 1]) + ac(r[3, 1]))
        w[0] = float(_mvn(mean=-pi, cov=cov, allow_singular=True).cdf(np.zeros(4)))   # P(X >= 0), X ~ N(pi, cov)
        w[4] = .5 - w[0] - w[2]
    else:
        raise NotImplementedError("J > 4 needs the package's Monte Carlo weights")
    p = 0.0
    for kk in range(k + 1):
        tail = 0.0 if kk == 0 else float(_chi2.sf(lam, kk))      # R: pchisq(lambda, df = 0, lower.tail = FALSE) = 0
        p += w[kk] * tail
    return float(p)


def bi_ict_test(n0, n1, gms=True):
    """Port of list::ict.test for engine-coordinate counts n0 (J+1 cells), n1 (J+2 cells)."""
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    J = len(n0) - 1
    N0, N1 = n0.sum(), n1.sum(); n = N0 + N1
    C0, C1 = np.cumsum(n0) / N0, np.concatenate([np.cumsum(n1) / N1, [1.0]])
    F0 = lambda j: 0.0 if j < 0 else (1.0 if j > J else C0[j])
    F1 = lambda j: 0.0 if j < 0 else (1.0 if j > J + 1 else C1[j])
    pi1 = np.array([F0(j) - F1(j) for j in range(J)])
    t1 = np.array([_welch_less(F0(j), N0, F1(j), N1) for j in range(J)])
    pi0 = np.array([F1(j) - F0(j - 1) for j in range(1, J + 1)])
    t0 = np.array([_welch_less(F1(j), N1, F0(j - 1), N0) for j in range(1, J + 1)])
    yc = list(range(J)) + list(range(1, J + 1)); tc = [1] * J + [0] * J
    m = len(yc)
    # quantities as in the package: for t=1 cells treated<=y and control<=y; for t=0 treated<=y, control<=y-1
    a1 = lambda j: F1(yc[j]); a0 = lambda j: F1(yc[j]) if tc[j] == 1 else F1(yc[j])
    b = lambda j: F0(yc[j]) if tc[j] == 1 else F0(yc[j] - 1)
    sd = np.array([np.sqrt(F1(yc[j]) * (1 - F1(yc[j])) / N1 + b(j) * (1 - b(j)) / N0) for j in range(m)])
    cov = np.zeros((m, m)); rho = np.zeros((m, m))
    for j in range(m):
        for k in range(m):
            if yc[j] > yc[k]:
                continue
            if tc[j] == tc[k]:
                if yc[j] == yc[k]:
                    c = sd[j] ** 2
                else:
                    c = F1(yc[j]) * (1 - F1(yc[k])) / N1 + b(j) * (1 - b(k)) / N0
            elif tc[j] == 0 and tc[k] == 1:
                c = -(F1(yc[j]) * (1 - F1(yc[k])) / N1 + F0(yc[j] - 1) * (1 - F0(yc[k])) / N0)
            else:  # tc[j]==1, tc[k]==0
                if yc[j] < yc[k]:
                    c = -(F1(yc[j]) * (1 - F1(yc[k])) / N1 + F0(yc[j]) * (1 - F0(yc[k] - 1)) / N0)
                else:
                    c = -(F1(yc[j]) * (1 - F1(yc[k])) / N1 + F0(yc[j] - 1) * (1 - F0(yc[j])) / N0)
            cov[j, k] = c
            rho[j, k] = c / (sd[j] * sd[k]) if sd[j] * sd[k] > 0 else 0.0
    for i in range(m):
        for j in range(m):
            if yc[i] > yc[j]:
                rho[i, j] = rho[j, i]; cov[i, j] = cov[j, i]
    def keep(pi):
        cond = pi == 0
        if gms and len(pi) > 1:
            v = np.var(pi, ddof=1)
            if v > 0:
                cond = cond | (np.sqrt(n) * pi / np.sqrt(v) > np.sqrt(np.log(n)))
        return ~cond
    k1, k0 = keep(pi1), keep(pi0)
    i1 = np.where(k1)[0]; i0 = J + np.where(k0)[0]
    p1 = _family_p(pi1[k1], t1[k1], cov[np.ix_(i1, i1)], rho[np.ix_(i1, i1)])
    p0 = _family_p(pi0[k0], t0[k0], cov[np.ix_(i0, i0)], rho[np.ix_(i0, i0)])
    ps = [p for p in (p1, p0) if p is not None and not np.isnan(p)]
    bon = min(1.0, 2 * min(ps)) if ps else 1.0
    return dict(p_y1=p1, p_y0=p0, bonferroni=bon, pi_y1=pi1.tolist(), pi_y0=pi0.tolist())


# ------------------------------------------------------------------ exact min-p randomization test (no Bonferroni across cells)
# Statistic per side: min over cells of the cell's hypergeometric p-value computed at U = oc + ot. Each cell p is
# monotone in the outcomes in the direction Caughey, Dafoe, Li and Miratrix (2023, Thm 1a) need (proof in NOTES.md),
# so the Fisher randomization p-value under the sharp null tau = 0 (deflation side) or tau = 1 (inflation side)
# is valid for the bounded null tau >= 0 (resp. tau <= 1). The two sides are combined as 2 * min(p_defl, p_infl).

def _side_minp(c0, c1, N0, N, J, side):
    """c0: (B, J+2) cumulative control counts over values 0..J+1, c1 likewise for treated (as arrays)."""
    ps = []
    if side == "defl":
        for y in range(J):
            oc, ot = c0[:, y], c1[:, y]
            ps.append(hypergeom.cdf(oc, N, np.minimum(N, oc + ot), N0))
    else:
        for y in range(1, J + 1):
            oc, ot = c0[:, y - 1], c1[:, y]
            ps.append(hypergeom.sf(oc - 1, N, np.minimum(N, oc + ot), N0))
    return np.min(ps, 0)


def exact_minp_test(n0, n1, B=2000, rng=None):
    rng = np.random.default_rng(0) if rng is None else rng
    n0, n1 = np.asarray(n0, int), np.asarray(n1, int)
    J = len(n0) - 1
    N0, N1 = int(n0.sum()), int(n1.sum()); N = N0 + N1
    def cum(x, lo, width):                       # x: (B, width) counts over values lo..lo+width-1 -> cum over 0..J+1
        full = np.zeros((x.shape[0], J + 2), int)
        for k in range(width):
            v = lo + k
            if v <= J + 1:
                full[:, max(v, 0)] += x[:, k] if v >= 0 else 0
        out = np.cumsum(full, 1)
        if lo < 0:                               # value -1 counts as <= every threshold
            out += x[:, [0]]
        return out
    out = {}
    # deflation side: sharp null tau = 0, imputed Y(0) = Y; values 0..J+1
    pooled = np.concatenate([n0, [0]]) + n1
    obs_c0 = np.cumsum(np.concatenate([n0, [0]]))[None]; obs_c1 = np.cumsum(n1)[None]
    t_obs = _side_minp(obs_c0, obs_c1, N0, N, J, "defl")[0]
    ctrl = rng.multivariate_hypergeometric(pooled, N0, size=B)
    trt = pooled[None] - ctrl
    t_null = _side_minp(np.cumsum(ctrl, 1), np.cumsum(trt, 1), N0, N, J, "defl")
    out["defl"] = float((1 + np.sum(t_null <= t_obs * (1 + 1e-12))) / (1 + B))
    # inflation side: sharp null tau = 1, imputed Y(0) = Y - Z; values -1..J
    imp = np.zeros(J + 2, int)                    # index k <-> value k-1
    imp[1:J + 2] += n0                            # control values 0..J
    imp[0:J + 2] += n1                            # treated values -1..J
    t_obs_i = _side_minp(np.cumsum(np.concatenate([n0, [0]]))[None], np.cumsum(n1)[None], N0, N, J, "infl")[0]
    ctrl = rng.multivariate_hypergeometric(imp, N0, size=B)        # control outcomes = Y(0)
    trt0 = imp[None] - ctrl                                         # treated outcomes = Y(0) + 1
    c0 = cum(ctrl, -1, J + 2)                                       # control cumulative over 0..J+1 (value -1 folded in)
    trt_vals = np.zeros((B, J + 2), int); trt_vals[:, :] = trt0     # treated value = (k-1)+1 = k for index k
    c1 = np.cumsum(trt_vals, 1)
    t_null_i = _side_minp(c0, c1, N0, N, J, "infl")
    out["infl"] = float((1 + np.sum(t_null_i <= t_obs_i * (1 + 1e-12))) / (1 + B))
    out["p"] = min(1.0, 2 * min(out["defl"], out["infl"]))
    return out
