"""a4core: moment-inequality inference tools imported into list experiments (round 3, agent a4).

Everything works on the two arms' count distributions in engine coordinates (listdata.load(key, 'engine')).

Moments  mu = (F0(0..J-1), F1(0..J))  (2J+1 free CDF values; F0(J) = F1(J+1) = 1).

Reduced model (exactly equivalent to the engine's types with NoLiars + NoFalseConfessions + DesignEffectTV(eps);
checked against the engine LP in verify.py):
    nuisance  M(0..J-1)  CDF of the treated-condition control count y1 (M(J) = 1)
              t(0..J)    |q0(y) - m(y)| <= t(y),  sum t <= 2 eps   (TV(q0, m) <= eps, maximal coupling)
    band      F1(y) <= M(y) <= F1(y+1),  y = 0..J-1           (holder shares a_y = M(y) - F1(y) >= 0,
                                                                non-holder shares F1(y+1) - M(y) >= 0)
    target    pi = 1 - F1(J) + sum_{y<J} (M(y) - F1(y))
    model     q0(y) >= 0, q1(y) >= 0                            (the moments are probabilities)
At eps = 0 the band with M = F0 is the Blair-Imai (2012) inequality set.

Tools
    cc_test(...)       Cox and Shi (2023) conditional chi-square (CC) test, with nuisance parameters entering
                       linearly; df = rank([A B]_J) - rank(B_J) over the implicit equalities J of the fiber.
    eps_min_cf(q0,q1)  closed form of the smallest TV design effect: (max_y a_y)^+ + (max_y b_y)^+,
                       a_y = F1(y) - F0(y), b_y = F0(y) - F1(y+1)   (checked against listlp.min_design_effect)
    clr_lcb(...)       Chernozhukov, Lee and Rosen (2013) precision-corrected lower confidence bound for a max
                       of linear functionals (eps_min is one), and its half-median-unbiased version (p = 0.5).
    bi_gms_test(...)   reconstruction of the Blair-Imai (2012) design-effect test from its description (record
                       le-W2092564267 R5): per trait value a chi-bar-square LR test of pi(., z) >= 0 with GMS
                       moment selection (kappa = sqrt(log n)), simulated p-values, Bonferroni over z = 0, 1.
Standard library + numpy + scipy only.
"""
import os, sys
import numpy as np
from scipy.optimize import nnls, linprog
from scipy.stats import chi2, norm

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.normpath(os.path.join(HERE, "..", "sandbox", "fields", "list_experiments", "pipeline"))
sys.path.insert(0, PIPE)
import listdata as D  # noqa: E402

LISTS = os.path.join(D.ROOT, "bounds", "data", "lists.json")


# ---------------------------------------------------------------- data

def counts(key):
    """Engine-coordinate counts (control J+1 cells, treated J+2 cells) and J."""
    d = D.load(key, coordinate="engine")
    n0, n1 = float(np.sum(d.n0)), float(np.sum(d.n1))
    return d.J, np.rint(d.q0 * n0), np.rint(d.q1 * n1)


def cdf_moments(c0, c1):
    q0, q1 = c0 / c0.sum(), c1 / c1.sum()
    J = len(c0) - 1
    return np.concatenate([np.cumsum(q0)[:J], np.cumsum(q1)[:J + 1]])


def cdf_cov(c0, c1, smooth=0.5):
    """Covariance of the CDF moments, from cell shares smoothed by `smooth` counts (avoids a singular matrix
    when a cell is empty)."""
    J = len(c0) - 1
    out = np.zeros((2 * J + 1, 2 * J + 1))
    for c, sl, k in ((c0, slice(0, J), J), (c1, slice(J, 2 * J + 1), J + 1)):
        n = c.sum()
        qs = (c + smooth) / (n + smooth * len(c))
        F = np.cumsum(qs)[:k]
        V = np.minimum.outer(F, F) - np.outer(F, F)
        out[sl, sl] = V / n
    return out


# ---------------------------------------------------------------- least-distance QP (Lawson-Hanson LDP)

def ldp(G, h):
    """min ||u|| s.t. G u <= h. Returns u, or None if infeasible."""
    G, h = np.asarray(G, float), np.asarray(h, float)
    m, n = G.shape
    E = np.vstack([-G.T, -h[None, :]])
    f = np.zeros(n + 1); f[-1] = 1.0
    lam, _ = nnls(E, f, maxiter=50 * (m + n + 1))
    r = E @ lam - f
    if np.linalg.norm(r) < 1e-12 or abs(r[-1]) < 1e-14:
        return None
    return -r[:n] / r[-1]


def project(m, Sigma, A, B, b, rho=1e-9):
    """min_{mu, delta} (mu - m)' Sigma^-1 (mu - m) + rho |delta|^2  s.t.  A mu + B delta <= b.
    Returns (T, mu, delta) with T the Mahalanobis part, or (inf, None, None) if the system is empty."""
    W = np.linalg.inv(Sigma)
    L = np.linalg.cholesky(W).T            # W = L' L
    Li = np.linalg.inv(L)
    nd = B.shape[1]
    G = np.hstack([A @ Li, B / np.sqrt(rho)]) if nd else A @ Li
    h = b - A @ m
    u = ldp(G, h)
    if u is None:
        return np.inf, None, None
    k = len(m)
    mu = m + Li @ u[:k]
    delta = u[k:] / np.sqrt(rho) if nd else np.zeros(0)
    return float(u[:k] @ u[:k]), mu, delta


def implicit_active(A, B, b, mu, tol=1e-9, thresh=1e-6):
    """Rows of A mu + B delta <= b that hold with equality for every delta in the fiber {delta: B delta <= b - A mu}.
    Rows with B = 0 are active if A mu = b. One LP per row with B != 0."""
    rhs = b - A @ mu + tol
    act = []
    nd = B.shape[1]
    for i in range(A.shape[0]):
        if nd == 0 or not np.any(np.abs(B[i]) > 0):
            act.append(abs(rhs[i] - tol) <= thresh)
            continue
        r = linprog(B[i], A_ub=B, b_ub=rhs, bounds=[(None, None)] * nd, method="highs")
        if r.status != 0:
            act.append(True)
            continue
        act.append(rhs[i] - tol - r.fun <= thresh)
    return np.array(act, bool)


def _rank(X, tol=1e-8):
    if X.size == 0:
        return 0
    s = np.linalg.svd(X, compute_uv=False)
    return int(np.sum(s > tol * max(1.0, s[0])))


def cc_test(m, Sigma, A, B, b, alpha=0.05):
    """Cox-Shi (2023) CC test of H0: exists delta with A mu + B delta <= b at the true mu.
    Returns dict(T, df, p, reject, mu)."""
    T, mu, delta = project(m, Sigma, A, B, b)
    if mu is None:
        return dict(T=np.inf, df=None, p=0.0, reject=True, mu=None)
    act = implicit_active(A, B, b, mu)
    AB = np.hstack([A, B])[act]
    df = _rank(AB) - (_rank(B[act]) if B.shape[1] else 0)
    if T < 1e-9 or df == 0:
        p = 1.0
    else:
        p = float(chi2.sf(T, df))
    return dict(T=T, df=df, p=p, reject=p < alpha, mu=mu)


# ---------------------------------------------------------------- reduced model constraints

def reduced_constraints(J, eps, pi0=None, pi_side=None):
    """A mu + B delta <= b for the reduced model. mu = (F0(0..J-1), F1(0..J)), delta = (M(0..J-1), t(0..J)).
    pi0: add pi = pi0 (two rows), or with pi_side='le'/'ge' a one-sided row pi <= / >= pi0."""
    k, nd = 2 * J + 1, J + (J + 1)
    rows_A, rows_B, rhs = [], [], []

    def F0(y):  # coefficient vector of F0(y) in mu, plus constant
        a = np.zeros(k); c = 0.0
        if y < 0:
            return a, 0.0
        if y >= J:
            return a, 1.0
        a[y] = 1.0
        return a, c

    def F1(y):
        a = np.zeros(k)
        if y < 0:
            return a, 0.0
        if y >= J + 1:
            return a, 1.0
        a[J + y] = 1.0
        return a, 0.0

    def Mv(y):
        bb = np.zeros(nd)
        if y < 0:
            return bb, 0.0
        if y >= J:
            return bb, 1.0
        bb[y] = 1.0
        return bb, 0.0

    def tv(y):
        bb = np.zeros(nd); bb[J + y] = 1.0
        return bb

    def add(a, bvec, const, rhs_val):
        # a.mu + bvec.delta + const <= rhs_val
        rows_A.append(a); rows_B.append(bvec); rhs.append(rhs_val - const)

    z_b = np.zeros(nd); z_a = np.zeros(k)
    # probabilities nonnegative: F(y) - F(y-1) >= 0
    for y in range(J + 1):
        a1, c1 = F0(y); a2, c2 = F0(y - 1)
        add(-(a1 - a2), z_b, -(c1 - c2), 0.0)
    for y in range(J + 2):
        a1, c1 = F1(y); a2, c2 = F1(y - 1)
        add(-(a1 - a2), z_b, -(c1 - c2), 0.0)
    # band F1(y) <= M(y) <= F1(y+1)
    for y in range(J):
        aF, cF = F1(y); bM, cM = Mv(y)
        add(aF, -bM, cF - cM, 0.0)
        aF, cF = F1(y + 1)
        add(-aF, bM, cM - cF, 0.0)
    # |q0(y) - m(y)| <= t(y)
    for y in range(J + 1):
        a1, c1 = F0(y); a2, c2 = F0(y - 1)
        bM1, cM1 = Mv(y); bM2, cM2 = Mv(y - 1)
        aq, cq = a1 - a2, c1 - c2
        bm, cm = bM1 - bM2, cM1 - cM2
        add(aq, -bm - tv(y), cq - cm, 0.0)
        add(-aq, bm - tv(y), -(cq - cm), 0.0)
    # sum t <= 2 eps
    bb = np.zeros(nd); bb[J:] = 1.0
    add(z_a, bb, 0.0, 2.0 * eps)
    if pi0 is not None:
        # pi = 1 - F1(J) + sum_{y<J} (M(y) - F1(y))
        a = np.zeros(k); bvec = np.zeros(nd)
        a[2 * J] = -1.0
        for y in range(J):
            a[J + y] -= 1.0; bvec[y] += 1.0
        if pi_side in (None, "le"):
            add(a, bvec, 1.0, pi0)
        if pi_side in (None, "ge"):
            add(-a, -bvec, -1.0, -pi0)
    return np.array(rows_A), np.array(rows_B), np.array(rhs)


def reduced_bounds(q0, q1, eps):
    """Sharp prevalence bounds from the reduced model by LP (for checking against the engine)."""
    J = len(q0) - 1
    m = np.concatenate([np.cumsum(q0)[:J], np.cumsum(q1)[:J + 1]])
    A, B, b = reduced_constraints(J, eps)
    c = np.zeros(B.shape[1]); c[:J] = 1.0
    const = 1 - m[2 * J] - m[J:2 * J].sum()
    rhs = b - A @ m
    lo = linprog(c, A_ub=B, b_ub=rhs + 1e-12, bounds=[(None, None)] * B.shape[1], method="highs")
    if lo.status != 0:
        return None
    hi = linprog(-c, A_ub=B, b_ub=rhs + 1e-12, bounds=[(None, None)] * B.shape[1], method="highs")
    return lo.fun + const, -hi.fun + const


# ---------------------------------------------------------------- eps_min closed form and CLR

def gap_functionals(J):
    """Linear functionals (rows over mu) whose max (with 0) is eps_min: a_y, b_y, a_y + b_y'.
    Returns (Lmat, const, labels): value = Lmat @ mu + const."""
    k = 2 * J + 1
    a_rows, a_c, b_rows, b_c = [], [], [], []
    for y in range(J + 1):           # a_y = F1(y) - F0(y)
        r = np.zeros(k); c = 0.0
        r[J + y] += 1.0
        if y < J:
            r[y] -= 1.0
        else:
            c -= 1.0
        a_rows.append(r); a_c.append(c)
    for y in range(J):               # b_y = F0(y) - F1(y+1)
        r = np.zeros(k); c = 0.0
        r[y] += 1.0
        if y + 1 <= J:
            r[J + y + 1] -= 1.0
        else:
            c -= 1.0
        b_rows.append(r); b_c.append(c)
    rows, cs, labels = [], [], []
    for i, (r, c) in enumerate(zip(a_rows, a_c)):
        rows.append(r); cs.append(c); labels.append(f"a{i}")
    for j, (r, c) in enumerate(zip(b_rows, b_c)):
        rows.append(r); cs.append(c); labels.append(f"b{j}")
    for i, (ra, ca) in enumerate(zip(a_rows, a_c)):
        for j, (rb, cb) in enumerate(zip(b_rows, b_c)):
            rows.append(ra + rb); cs.append(ca + cb); labels.append(f"a{i}+b{j}")
    return np.array(rows), np.array(cs), labels


def eps_min_cf(q0, q1):
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    a = max(0.0, max(F1[y] - F0[y] for y in range(J + 1)))
    b = max(0.0, max(F0[y] - F1[y + 1] for y in range(J + 1)))
    return a + b


def clr_lcb(m, Sigma, Lmat, const, p=0.95, ndraw=20000, rng=None, n_total=None):
    """CLR (2013) precision-corrected bound for theta = max(0, max_v l_v' mu + c_v).
    Returns P(theta >= value) >= p asymptotically (lower confidence bound at level p); p = 0.5 gives the
    half-median-unbiased estimate. Uses the adaptive set V_hat with gamma_n = 0.1 / log n."""
    rng = rng or np.random.default_rng(0)
    th = Lmat @ m + const
    Om = Lmat @ Sigma @ Lmat.T
    s = np.sqrt(np.maximum(np.diag(Om), 1e-30))
    C = Om / np.outer(s, s)
    w, V = np.linalg.eigh(C)
    R = V * np.sqrt(np.clip(w, 0, None))
    Z = rng.standard_normal((ndraw, len(s))) @ R.T
    n_total = n_total or 1000
    gamma = 0.1 / np.log(n_total)
    kn = np.quantile(Z.max(axis=1), 1 - gamma)
    best = np.max(th - kn * s)
    keep = th + 2 * kn * s >= best
    kp = np.quantile(Z[:, keep].max(axis=1), p)
    val = max(0.0, float(np.max(th - kp * s)))
    return dict(value=val, k=float(kp), n_selected=int(keep.sum()), plug_in=max(0.0, float(th.max())))


# ---------------------------------------------------------------- Blair-Imai (2012) test, reconstructed

def bi_shares_map(J):
    """Rows over mu giving pi(y,1) = F0(y) - F1(y) and pi(y,0) = F1(y) - F0(y-1), y = 0..J (with constants)."""
    k = 2 * J + 1
    r1, c1, r0, c0 = [], [], [], []
    for y in range(J + 1):
        r = np.zeros(k); c = 0.0
        if y < J:
            r[y] += 1.0
        else:
            c += 1.0
        r[J + y] -= 1.0
        r1.append(r); c1.append(c)
        r = np.zeros(k); c = 0.0
        r[J + y] += 1.0
        if y >= 1:
            r[y - 1] -= 1.0
        r0.append(r); c0.append(c)
    return (np.array(r1), np.array(c1)), (np.array(r0), np.array(c0))


def _orthant_stat(x, S, sel):
    """min_{mu: mu_sel >= 0} (x - mu)' S^-1 (x - mu)."""
    if not np.any(sel):
        return 0.0
    k = len(x)
    A = np.zeros((int(sel.sum()), k))
    A[np.arange(int(sel.sum())), np.where(sel)[0]] = -1.0
    T, _, _ = project(x, S, A, np.zeros((A.shape[0], 0)), np.zeros(A.shape[0]))
    return T


def bi_gms_test(m, Sigma, J, n_total, ndraw=4000, rng=None):
    """Returns dict(p, p_z1, p_z0). Per z: LR statistic for pi(., z) >= 0, chi-bar-square p value simulated
    under the GMS-selected least favourable null; Bonferroni over the two values of z."""
    rng = rng or np.random.default_rng(0)
    kappa = np.sqrt(np.log(n_total))
    out = {}
    for name, (R, c) in zip(("p_z1", "p_z0"), bi_shares_map(J)):
        x = R @ m + c
        S = R @ Sigma @ R.T + 1e-12 * np.eye(len(x))
        sd = np.sqrt(np.diag(S))
        sel = x / sd <= kappa
        T = _orthant_stat(x, S, np.ones(len(x), bool))
        if T < 1e-10:
            out[name] = 1.0
            continue
        Lc = np.linalg.cholesky(S)
        Z = rng.standard_normal((ndraw, len(x))) @ Lc.T
        sims = np.array([_orthant_stat(z, S, sel) for z in Z])
        out[name] = float((1 + np.sum(sims >= T)) / (1 + ndraw))
    out["p"] = min(1.0, 2 * min(out["p_z1"], out["p_z0"]))
    return out


# ---------------------------------------------------------------- CC wrappers for the list model

def cc_eps(c0, c1, eps, alpha=0.05):
    """CC test of H0: the counts fit no liars, no false confessions and a TV design effect <= eps."""
    J = len(c0) - 1
    m, S = cdf_moments(c0, c1), cdf_cov(c0, c1)
    A, B, b = reduced_constraints(J, eps)
    return cc_test(m, S, A, B, b, alpha)


def cc_ci(c0, c1, eps, alpha=0.05, step=0.0025, lo=0.0, hi=1.0):
    """CC confidence set for pi under NoLiars + NoFalseConfessions + DesignEffectTV(eps), by test inversion on a
    grid of pi0; returns (min accepted, max accepted, n accepted, n grid) or (None, None, 0, n grid)."""
    J = len(c0) - 1
    m, S = cdf_moments(c0, c1), cdf_cov(c0, c1)
    grid = np.arange(lo, hi + 1e-12, step)
    acc = []
    for p0 in grid:
        A, B, b = reduced_constraints(J, eps, pi0=p0)
        r = cc_test(m, S, A, B, b, alpha)
        if not r["reject"]:
            acc.append(p0)
    if not acc:
        return None, None, 0, len(grid)
    return min(acc), max(acc), len(acc), len(grid)


def pi_of(J, mu, delta):
    return float(1 - mu[2 * J] + np.sum(delta[:J] - mu[J:2 * J]))


def cc_ci_fast(c0, c1, eps, alpha=0.05, tol=0.001):
    """CC confidence set by bisection outward from the pi of the projection point (assumes the accepted set is an
    interval, which the grid version checks on real data). Falls back to a 0.01 grid when that pi is rejected."""
    J = len(c0) - 1
    m, S = cdf_moments(c0, c1), cdf_cov(c0, c1)

    def acc(p0):
        A, B, b = reduced_constraints(J, eps, pi0=p0)
        return not cc_test(m, S, A, B, b, alpha)["reject"]

    A, B, b = reduced_constraints(J, eps)
    T, mu, de = project(m, S, A, B, b)
    if mu is None:
        return None, None
    c = min(1.0, max(0.0, pi_of(J, mu, de)))
    if not acc(c):
        grid = [p for p in np.arange(0, 1.0001, 0.01) if acc(p)]
        return (min(grid), max(grid)) if grid else (None, None)
    ends = []
    for target in (0.0, 1.0):
        if acc(target):
            ends.append(target); continue
        inside, out = c, target
        while abs(out - inside) > tol:
            mid = (inside + out) / 2
            if acc(mid):
                inside = mid
            else:
                out = mid
        ends.append(inside)
    return ends[0], ends[1]
