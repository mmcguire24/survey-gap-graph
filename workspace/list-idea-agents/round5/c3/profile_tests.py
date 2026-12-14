"""Stratum misreport profiles for respondents whose trait status is verified (c3-2), and their tests.
No design effect is HELD throughout (y1 = y0); nothing here allows a design effect.
Verified holders, treated answer T = y0 + 1 - w:   m_y = P(w=1, y0=y) = F_T(y) - F_C(y-1),  lambda_y = m_y / p_y
Verified non-holders, treated answer T = y0 + w:    g_y = P(w=1, y0=y) = F_C(y) - F_T(y),    gamma_y = g_y / p_y
(the Blair-Imai 'non-holder' / 'holder' type-share formulas, read inside a verified stratum).
Inference: cell frequencies of the two arms are independent multinomials; delta method with exact Jacobians."""
import math
import numpy as np
from statistics import NormalDist

N01 = NormalDist()


def chi2_sf(x, k):
    """Upper tail of chi-square with k df (regularized upper incomplete gamma Q(k/2, x/2))."""
    a, x = k / 2.0, x / 2.0
    if x <= 0:
        return 1.0
    if x < a + 1:
        s, term, n = 1.0 / a, 1.0 / a, a
        for _ in range(10000):
            n += 1; term *= x / n; s += term
            if abs(term) < abs(s) * 1e-15:
                break
        return max(0.0, 1.0 - s * math.exp(-x + a * math.log(x) - math.lgamma(a)))
    b, c, d = x + 1 - a, 1e300, 1.0 / (x + 1 - a)
    h = d
    for i in range(1, 10000):
        an = -i * (i - a); b += 2
        d = an * d + b; d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c; c = 1e-300 if abs(c) < 1e-300 else c
        d = 1.0 / d; de = d * c; h *= de
        if abs(de - 1) < 1e-15:
            break
    return min(1.0, math.exp(-x + a * math.log(x) - math.lgamma(a)) * h)


def freqs(vals, K):
    return np.bincount(np.asarray(vals, int), minlength=K)[:K] / len(vals)


def mn_cov(q, n):
    return (np.diag(q) - np.outer(q, q)) / n


def profile(t, c, J, side="holders", min_cell=30):
    """t, c: treated and control answers of verified respondents (one side). Returns dict with the stratum
    masses, rates, their covariance, overall misreport rate and three tests."""
    t, c = np.asarray(t, int), np.asarray(c, int)
    nt, nc = len(t), len(c)
    qt, qc = freqs(t, J + 2), freqs(c, J + 1)
    # theta = (qt, qc); masses are linear in theta
    K = 2 * J + 3
    Ft = np.tril(np.ones((J + 2, J + 2)))   # Ft[y] = sum_{s<=y} qt[s]
    Fc = np.tril(np.ones((J + 1, J + 1)))
    A = np.zeros((J + 1, K))                 # masses m_y (holders) or g_y (non-holders)
    for y in range(J + 1):
        if side == "holders":
            A[y, :J + 2] = Ft[y]
            if y >= 1:
                A[y, J + 2:] -= Fc[y - 1]
        else:
            A[y, J + 2:] = Fc[y]
            A[y, :J + 2] -= Ft[y]
    theta = np.concatenate([qt, qc])
    S = np.zeros((K, K)); S[:J + 2, :J + 2] = mn_cov(qt, nt); S[J + 2:, J + 2:] = mn_cov(qc, nc)
    m = A @ theta
    p = qc
    keep = [y for y in range(J + 1) if p[y] * nc >= min_cell]
    # rates lambda_y = m_y / p_y : Jacobian
    lam = np.array([m[y] / p[y] if p[y] > 0 else np.nan for y in range(J + 1)])
    Jl = np.zeros((J + 1, K))
    for y in range(J + 1):
        if p[y] > 0:
            Jl[y] = A[y] / p[y]
            Jl[y, J + 2 + y] -= m[y] / p[y] ** 2
    Vl = Jl @ S @ Jl.T
    overall = m.sum()                       # = 1 - DiM (holders) or DiM (non-holders)
    out = dict(n_t=nt, n_c=nc, p=p.tolist(), mass=m.tolist(), rate=lam.tolist(),
               rate_se=np.sqrt(np.clip(np.diag(Vl), 0, None)).tolist(), overall=float(overall),
               overall_se=float(np.sqrt(A.sum(0) @ S @ A.sum(0))), strata_tested=keep)
    # Maintained-model check (no design effect + exact verification): 0 <= mass_y <= p_y for every y.
    # One-sided z for each of the 2(J+1) inequalities, Bonferroni. A rejection refutes the maintained model
    # as a whole; it is not attributed to either part.
    zs_m = []
    for y in range(J + 1):
        for vec in (-A[y], A[y] - np.eye(K)[J + 2 + y]):
            se = math.sqrt(max(vec @ S @ vec, 0))
            val = vec @ theta
            zs_m.append(val / se if se > 0 else (np.inf if val > 1e-12 else 0.0))
    zm = max(zs_m)
    out["model_zmax"] = float(zm)
    out["model_p"] = float(min(1.0, len(zs_m) * (1 - N01.cdf(zm)))) if np.isfinite(zm) else 0.0
    # T_ceil: H0 misreport only at the top stratum y = J  -> sum_{y<J} m_y = 0 (one-sided, > 0 under H1)
    a = A[:J].sum(0)
    se = math.sqrt(max(a @ S @ a, 0))
    stat = (a @ theta) / se if se > 0 else (np.inf if a @ theta > 1e-12 else 0.0)
    out["ceil_z"] = float(stat); out["ceil_p"] = float(1 - N01.cdf(stat)) if np.isfinite(stat) else 0.0
    # T_unif: H0 rate constant. Strata are pooled from the bottom until each pooled group has >= min_cell
    # control respondents (a remainder joins the last group); H0 implies g_G = sum_{y in G} (m_y - overall p_y) = 0
    # for every group, with one exact linear dependency (the g_G sum to 0), so the Wald rank is (#groups - 1).
    groups, cur = [], []
    for y in range(J + 1):
        cur.append(y)
        if p[cur].sum() * nc >= min_cell:
            groups.append(cur); cur = []
    if cur:
        if groups:
            groups[-1] = groups[-1] + cur
        else:
            groups = [cur]
    ov_grad = A.sum(0)
    G = np.array([sum(m[y] - overall * p[y] for y in g) for g in groups])
    JG = np.zeros((len(groups), K))
    for i, g in enumerate(groups):
        for y in g:
            JG[i] += A[y] - p[y] * ov_grad
            JG[i, J + 2 + y] -= overall
    VG = JG @ S @ JG.T
    w, U = np.linalg.eigh(VG)
    tol = 1e-8 * max(w.max(), 1e-300)
    rank = int((w > tol).sum())
    inv = sum(np.outer(U[:, i], U[:, i]) / w[i] for i in range(len(w)) if w[i] > tol) if rank else None
    W = float(G @ inv @ G) if rank else 0.0
    out["unif_groups"] = groups
    out["unif_W"] = W; out["unif_df"] = rank; out["unif_p"] = chi2_sf(W, rank) if rank else 1.0
    # T_li: H0 lambda_y <= lambda_J for every tested y < J (Li 2019 cap = top stratum's rate); Bonferroni
    zs = []
    if J in keep:
        for y in keep:
            if y == J:
                continue
            gvec = Jl[y] - Jl[J]
            se = math.sqrt(max(gvec @ S @ gvec, 0))
            zs.append((lam[y] - lam[J]) / se if se > 0 else 0.0)
    if zs:
        zmax = max(zs)
        out["li_zmax"] = float(zmax); out["li_m"] = len(zs)
        out["li_p"] = float(min(1.0, len(zs) * (1 - N01.cdf(zmax))))
    else:
        out["li_zmax"], out["li_m"], out["li_p"] = None, 0, None
    return out


def holm(ps):
    idx = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, run = [0.0] * len(ps), 0.0
    for r, i in enumerate(idx):
        run = max(run, min(1.0, (len(ps) - r) * ps[i]))
        adj[i] = run
    return adj
