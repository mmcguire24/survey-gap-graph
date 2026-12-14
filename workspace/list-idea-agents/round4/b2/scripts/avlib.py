"""Anytime-valid design-based e-processes for list experiments (idea B2-AV).

Respondents arrive one at a time; respondent t is assigned to the treated list with known probability p
(Bernoulli), independently of everything before. Potential outcomes (Y_t(0), Y_t(1)) may be arbitrary and may
depend on the past (design-based, no sampling model). tau_t = Y_t(1) - Y_t(0).

AIPW pseudo-outcome with predictable (past-only) arm means m1, m0 of an outcome g:
    phi_t = m1 - m0 + W_t (g(Y_t) - m1)/p - (1 - W_t)(g(Y_t) - m0)/(1 - p),
    E[phi_t | past] = g(Y_t(1)) - g(Y_t(0)).
Betting: K_t = prod (1 + lam_s phi_s) with predictable lam_s in [0, c/|L_s|], L_s the (predictable) lower end of
phi_s. Under a bounded null whose unit-level contrasts are <= 0, K is a nonnegative supermartingale, so
P(sup_t K_t >= 1/alpha) <= alpha (Ville), for any stopping rule.

E1 existence: g(y) = y, null tau_t <= 0 for every t (no respondent's count rises when the sensitive item is added).
E2 design effect: average over the 2J cells of cell processes, null 0 <= tau_t <= 1 for every t.
    deflation cell y (0..J-1): contrast 1{Y(1) <= y} - 1{Y(0) <= y}  (<= 0 when tau >= 0)
    inflation cell y (1..J):   contrast 1{Y(0) <= y-1} - 1{Y(1) <= y} (<= 0 when tau <= 1)
"""
import numpy as np
from scipy.special import logsumexp


class Bettor:
    """Vectorised (over replications) betting process with aGRAPA bets (Waudby-Smith and Ramdas 2023)."""

    def __init__(self, R, c=0.5):
        self.logK = np.zeros(R)
        self.maxlogK = np.zeros(R)
        self.s1 = np.zeros(R); self.s2 = np.full(R, 1.0); self.n = np.ones(R)   # prior: mean 0, var 1, weight 1
        self.c = c

    def step(self, phi, L, active):
        mu = self.s1 / self.n
        var = np.maximum(self.s2 / self.n - mu ** 2, 1e-6)
        lam = np.clip(mu / (var + mu ** 2), 0.0, self.c / np.maximum(np.abs(L), 1e-9))
        lam = np.where(active, lam, 0.0)
        self.logK += np.log1p(lam * phi)
        self.maxlogK = np.maximum(self.maxlogK, self.logK)
        self.s1 += np.where(active, phi, 0.0); self.s2 += np.where(active, phi ** 2, 0.0); self.n += active


def aipw(W, g, m1, m0, p):
    return m1 - m0 + W * (g - m1) / p - (1 - W) * (g - m0) / (1 - p)


def lower_end(gmin, gmax, m1, m0, p):
    """Smallest value phi can take given the bounded range [gmin, gmax] of g."""
    a = m1 - m0 + (gmin - m1) / p
    b = m1 - m0 - (gmax - m0) / (1 - p)
    return np.minimum(a, b)


def run_sequence(draw, R, T, J, p=0.5, alpha=0.05, rng=None, cells=True, peek_every=None):
    """Simulate R replications of T arrivals. draw(arm_array, rng) -> outcomes for those arms.
    Returns stopping times (T+1 if never) for E1 and E2, the fixed-n one-sided DiM z-test verdict at each
    checkpoint list, and the naive peeking verdict."""
    rng = np.random.default_rng(0) if rng is None else rng
    thr = np.log(1 / alpha)
    e1 = Bettor(R)
    cl = [("defl", y) for y in range(J)] + [("infl", y) for y in range(1, J + 1)] if cells else []
    ecs = [Bettor(R) for _ in cl]
    # running sums per arm
    n1 = np.zeros(R); n0 = np.zeros(R); s1 = np.zeros(R); s0 = np.zeros(R); q1 = np.zeros(R); q0 = np.zeros(R)
    ind1 = np.zeros((len(cl), R)); ind0 = np.zeros((len(cl), R))        # cell indicator sums per arm (g as used)
    stop1 = np.full(R, T + 1); stop2 = np.full(R, T + 1)
    peek_rej = np.zeros(R, bool)
    for t in range(1, T + 1):
        W = (rng.random(R) < p).astype(float)
        Y = draw(W, rng).astype(float)
        m1 = (s1 + J / 2) / (n1 + 1); m0 = (s0 + J / 2) / (n0 + 1)
        act1 = stop1 > T
        phi = aipw(W, Y, m1, m0, p)
        L = lower_end(0.0, J + 1.0, m1, m0, p)
        e1.step(phi, L, act1)
        stop1 = np.where(act1 & (e1.logK >= thr), t, stop1)
        if cells:
            act2 = stop2 > T
            for k, (side, y) in enumerate(cl):
                if side == "defl":
                    g = (Y <= y).astype(float)
                    a1 = (ind1[k] + .5) / (n1 + 1); a0 = (ind0[k] + .5) / (n0 + 1)
                    ph = aipw(W, g, a1, a0, p)
                else:   # contrast 1{Y0<=y-1} - 1{Y1<=y}: g1 = -1{Y<=y} on treated, g0 = -1{Y<=y-1} on control
                    g = -np.where(W == 1, (Y <= y), (Y <= y - 1)).astype(float)
                    a1 = -(ind1[k] + .5) / (n1 + 1); a0 = -(ind0[k] + .5) / (n0 + 1)
                    ph = aipw(W, g, a1, a0, p)
                Lc = np.minimum(a1 - a0 + (np.where(side == "defl", 0.0, -1.0) - a1) / p,
                                a1 - a0 - (np.where(side == "defl", 1.0, 0.0) - a0) / (1 - p))
                ecs[k].step(ph, Lc, act2)
                ind1[k] += W * np.abs(g); ind0[k] += (1 - W) * np.abs(g)
            if cl:
                avg = logsumexp(np.stack([e.logK for e in ecs]), axis=0) - np.log(len(ecs))
                stop2 = np.where(act2 & (avg >= thr), t, stop2)
        n1 += W; n0 += 1 - W; s1 += W * Y; s0 += (1 - W) * Y; q1 += W * Y ** 2; q0 += (1 - W) * Y ** 2
        if peek_every and t % peek_every == 0:
            z = _z(n1, n0, s1, s0, q1, q0)
            peek_rej |= z > 1.6448536269514722
    zf = _z(n1, n0, s1, s0, q1, q0)
    return dict(stop1=stop1, stop2=stop2, fixed_reject=zf > 1.6448536269514722, peek_reject=peek_rej)


def _z(n1, n0, s1, s0, q1, q0):
    m1 = s1 / np.maximum(n1, 1); m0 = s0 / np.maximum(n0, 1)
    v1 = np.maximum(q1 / np.maximum(n1, 1) - m1 ** 2, 1e-9); v0 = np.maximum(q0 / np.maximum(n0, 1) - m0 ** 2, 1e-9)
    se = np.sqrt(v1 / np.maximum(n1, 1) + v0 / np.maximum(n0, 1))
    return (m1 - m0) / se
