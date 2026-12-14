"""Library for idea C5-HYB: a list experiment crossed, within respondent, with a known-probability question on the
same item (forced-response randomized response, crosswise, or a truthful direct question as the case b = 1).

Model (held on every component: no liars and no false confessions; only the design effect is relaxed):
    T ~ Bernoulli(1/2) list arm, independent of (Y0, Y1, Z, device)
    list answer Y = Y0 if T = 0, Y1 + Z if T = 1             (Y1 != Y0 is a design effect)
    second answer R with P(R = 1 | Z, Y0, Y1, T) = a + b Z    (a, b known, b != 0; the device is independent)
Identification (Proposition 1): for each arm t and count y,
    h_t(y) := P(Y = y, Z = 1 | T = t) = ((1 - a) P(Y = y, R = 1 | t) - a P(Y = y, R = 0 | t)) / b
    k_t(y) := P(Y = y, Z = 0 | T = t) = P(Y = y | t) - h_t(y).
So P(Y0 = y, Z = z) and P(Y1 = y, Z = z) are identified: the design effect is identified in its within-trait
marginals. No design effect holds iff k_1(y) = k_0(y) and h_1(y) = h_0(y - 1) for all y.
"""
import numpy as np
import mstats


def rr_params(kind, b=None, p=None):
    """(a, b) of P(R=1|Z) = a + b Z. kind 'forced': symmetric forced response a = (1-b)/2; 'direct': (0, 1);
    'crosswise': R = 1{Z == W}, W ~ Bernoulli(p) known, a = 1 - p, b = 2p - 1."""
    if kind == "direct":
        return 0.0, 1.0
    if kind == "forced":
        return (1 - b) / 2, b
    if kind == "crosswise":
        return 1 - p, 2 * p - 1
    raise ValueError(kind)


# ------------------------------------------------------------------ cells and linear functionals

def cell_counts(Y, R, T, J):
    """Counts n_t[y, r] for t = 0, 1; y = 0..J+1, r = 0, 1 (control y = J+1 is structurally empty)."""
    out = []
    for t in (0, 1):
        m = T == t
        c = np.zeros((J + 2, 2))
        np.add.at(c, (Y[m].astype(int), R[m].astype(int)), 1)
        out.append(c)
    return out


def _hk_rows(J, a, b, t):
    """Rows (over the stacked cell vector p = [p_0 (J+2)*2, p_1 (J+2)*2]) giving h_t(y) and k_t(y)."""
    L = (J + 2) * 2
    H = np.zeros((J + 2, 2 * L))
    K = np.zeros((J + 2, 2 * L))
    off = t * L
    for y in range(J + 2):
        i0, i1 = off + 2 * y, off + 2 * y + 1
        H[y, i1] = (1 - a) / b
        H[y, i0] = -a / b
        K[y, i0] = 1 - H[y, i0]
        K[y, i1] = 1 - H[y, i1]
    return H, K


def constraint_matrices(J, a, b, w=(0.5, 0.5)):
    """Linear maps A p for the three hybrid nulls.
    full:   [k_1(y) - k_0(y), y = 0..J+1] + [h_1(y) - h_0(y-1), y = 0..J+1]
    trait:  Delta_1 = sum (y-1) h_1(y) - sum y h_0(y);  Delta_0 = sum y k_1(y) - sum y k_0(y)
    mean:   DiM - pi_pooled, pi_pooled = w0 sum h_0 + w1 sum h_1 (w = arm shares)"""
    H0, K0 = _hk_rows(J, a, b, 0)
    H1, K1 = _hk_rows(J, a, b, 1)
    ys = np.arange(J + 2)
    full = [K1[y] - K0[y] for y in range(J + 2)]
    full += [H1[y] - (H0[y - 1] if y >= 1 else 0 * H0[0]) for y in range(J + 2)]
    full = np.array(full)
    D1 = (ys - 1) @ H1 - ys @ H0
    D0 = ys @ K1 - ys @ K0
    trait = np.array([D0, D1])
    L = (J + 2) * 2
    f = np.zeros(2 * L)
    for y in range(J + 2):
        f[L + 2 * y] += y; f[L + 2 * y + 1] += y        # E[Y | T=1]
        f[2 * y] -= y; f[2 * y + 1] -= y                # - E[Y | T=0]
    pi = w[0] * H0.sum(0) + w[1] * H1.sum(0)
    mean = np.array([f - pi])
    return dict(full=full, trait=trait, mean=mean, H0=H0, H1=H1, K0=K0, K1=K1)


def wald(counts, A, smooth=0.0, tol=1e-9):
    """Wald statistic for A p = 0 with p the two arms' multinomial cell shares; covariance block-diagonal
    multinomial, optionally computed from counts + smooth (the estimate itself is never smoothed).
    Returns (stat, df, pvalue, estimate)."""
    ps, Vs = [], []
    for c in counts:
        n = c.sum()
        p = (c / n).ravel()
        cs = (c + smooth).ravel(); ps_ = cs / cs.sum()
        ps.append(p)
        Vs.append((np.diag(ps_) - np.outer(ps_, ps_)) / n)
    p = np.concatenate(ps)
    L = len(ps[0])
    V = np.zeros((2 * L, 2 * L)); V[:L, :L] = Vs[0]; V[L:, L:] = Vs[1]
    est = A @ p
    S = A @ V @ A.T
    w, U = np.linalg.eigh(S)
    keep = w > tol * max(w.max(), 1e-300)
    if not keep.any():
        return 0.0, 0, 1.0, est
    z = U[:, keep].T @ est
    stat = float(np.sum(z ** 2 / w[keep]))
    df = int(keep.sum())
    return stat, df, float(mstats.chi2_sf(stat, df)), est


# ------------------------------------------------------------------ population DGPs

def binom_rows(J, theta):
    return mstats.binom_pmf(J, theta)


def transition(J, kind, f, trait):
    """Design-effect kernels K[y0, y1] for one trait group."""
    K = np.eye(J + 1)
    if kind == "none" or f == 0:
        return K
    K = np.zeros((J + 1, J + 1))
    for y in range(J + 1):
        if kind == "down" and y >= 1:
            K[y, y - 1] += f; K[y, y] += 1 - f
        elif kind == "up" and y <= J - 1:
            K[y, y + 1] += f; K[y, y] += 1 - f
        elif kind == "spread" and 1 <= y <= J - 1:
            K[y, y - 1] += f / 2; K[y, y + 1] += f / 2; K[y, y] += 1 - f
        elif kind == "polar" and 1 <= y <= J - 1:
            K[y, 0] += f / 2; K[y, J] += f / 2; K[y, y] += 1 - f
        else:
            K[y, y] = 1
    return K


class DGP:
    """pi, P(Y0 | Z) binomial(J, theta0 + dtheta Z), kernels per trait group."""

    def __init__(self, J, pi, theta0, dtheta, K0, K1, name=""):
        self.J, self.pi, self.name = J, pi, name
        self.P0 = [binom_rows(J, theta0), binom_rows(J, theta0 + dtheta)]
        self.K = [K0, K1]

    def joint(self):
        """P[z][y0, y1] exact."""
        pz = [1 - self.pi, self.pi]
        return [pz[z] * self.P0[z][:, None] * self.K[z] for z in (0, 1)]

    def list_law(self):
        J = self.J
        Pj = self.joint()
        q0 = Pj[0].sum(1) + Pj[1].sum(1)
        q1 = np.zeros(J + 2)
        q1[:J + 1] += Pj[0].sum(0)
        q1[1:] += Pj[1].sum(0)
        return q0, q1

    def eps_hyb(self):
        """sum_z P(z) TV(L(Y1|z), L(Y0|z)) = sum_z (1/2) sum_y |P(Y1=y,z) - P(Y0=y,z)|."""
        Pj = self.joint()
        return float(sum(0.5 * np.abs(P.sum(0) - P.sum(1)).sum() for P in Pj))

    def deltas(self):
        """Delta_z = E[(Y1 - Y0) 1{Z = z}]."""
        Pj = self.joint()
        ys = np.arange(self.J + 1)
        return [float((P * (ys[None, :] - ys[:, None])).sum()) for P in Pj]

    def sample(self, n, a, b, rng):
        J = self.J
        Z = (rng.random(n) < self.pi).astype(int)
        Y0 = np.empty(n, int)
        for z in (0, 1):
            m = Z == z
            C = np.cumsum(self.P0[z]); C[-1] = 1.0
            Y0[m] = (rng.random(m.sum())[:, None] > C[None, :]).sum(1)
        Y1 = np.empty(n, int)
        for z in (0, 1):
            C = np.cumsum(self.K[z], axis=1); C[:, -1] = 1.0
            m = Z == z
            u = rng.random(m.sum())
            Y1[m] = (u[:, None] > C[Y0[m]]).sum(1)
        T = np.zeros(n, int); T[rng.permutation(n)[: n // 2]] = 1
        Y = np.where(T == 1, Y1 + Z, Y0)
        R = (rng.random(n) < a + b * Z).astype(int)
        return Y, R, T, Z


def bi_shares(J, q0, q1):
    """Blair-Imai (2012) closed form (the engine's blair_imai_shares formula, copied because scipy, which the
    engine imports, is not installed here): pi(y,1) = F0(y) - F1(y), pi(y,0) = F1(y) - F0(y-1). The list-only
    model with no design effect, no liars and no false confessions fits (q0, q1) iff all shares are >= 0, i.e. iff
    the engine's min_design_effect with [NoLiars(), NoFalseConfessions()] is 0."""
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    s1 = np.array([F0[y] - F1[y] for y in range(J + 1)])
    s0 = np.array([F1[y] - (F0[y - 1] if y else 0.0) for y in range(J + 1)])
    return s0, s1


def list_invisible(J, q0, q1, tol=1e-12):
    s0, s1 = bi_shares(J, q0, q1)
    return bool(min(s0.min(), s1.min()) >= -tol), float(min(s0.min(), s1.min()))


def null_fit_cells(counts, J, a, b):
    """Cell probabilities of (Y, R | T) fitted under the no-design-effect null: pool the deconvolved
    P(Y0 = y, Z = z) from both arms (control h_0(y), k_0(y); treated h_1(y+1), k_1(y)), clip at 0, renormalise."""
    p = [c / c.sum() for c in counts]
    n = [c.sum() for c in counts]
    w0, w1 = n[0] / (n[0] + n[1]), n[1] / (n[0] + n[1])
    h = [((1 - a) * q[:, 1] - a * q[:, 0]) / b for q in p]
    k = [q.sum(1) - hh for q, hh in zip(p, h)]
    H = np.clip(w0 * h[0][:J + 1] + w1 * h[1][1:J + 2], 0, None)
    K = np.clip(w0 * k[0][:J + 1] + w1 * k[1][:J + 1], 0, None)
    s = H.sum() + K.sum(); H, K = H / s, K / s
    c0 = np.zeros((J + 2, 2)); c1 = np.zeros((J + 2, 2))
    c0[:J + 1, 1] = a * (H + K) + b * H; c0[:J + 1, 0] = (H + K) - c0[:J + 1, 1]
    tot1 = np.zeros(J + 2); z1 = np.zeros(J + 2)
    tot1[:J + 1] += K; tot1[1:] += H; z1[1:] += H
    c1[:, 1] = a * tot1 + b * z1; c1[:, 0] = tot1 - c1[:, 1]
    return [np.clip(c0, 0, None), np.clip(c1, 0, None)]


def wald_null(counts, A, J, a, b, tol=1e-9):
    """Wald statistic with the covariance evaluated at the null-fitted cells (score-type variant)."""
    nc = null_fit_cells(counts, J, a, b)
    ps, Vs = [], []
    for c, q in zip(counts, nc):
        n = c.sum(); p = (c / n).ravel(); q = q.ravel()
        ps.append(p); Vs.append((np.diag(q) - np.outer(q, q)) / n)
    p = np.concatenate(ps); L = len(ps[0])
    V = np.zeros((2 * L, 2 * L)); V[:L, :L] = Vs[0]; V[L:, L:] = Vs[1]
    est = A @ p; S = A @ V @ A.T
    w, U = np.linalg.eigh(S)
    keep = w > tol * max(w.max(), 1e-300)
    z = U[:, keep].T @ est
    stat = float(np.sum(z ** 2 / w[keep])); df = int(keep.sum())
    return stat, df, float(mstats.chi2_sf(stat, df)), est
