"""Shared helpers for b4: transport-cost design effects for list experiments (no liars, no false confessions).

Closed forms (proved in NOTES.md):
  CDF box:   under NoLiars + NoFalseConfessions, the treated-arm control-count law G is feasible iff
             F1(y) <= F_G(y) <= F1(y+1) for y = 0..J-1, and pi = q1[J+1] + sum_{y<J} (F_G(y) - F1(y)).
  W1 = sum_{y<J} |F0(y) - F_G(y)|  (L1 distance of CDFs on the integers).
  V_dn = sum (F1(y) - F0(y))_+  (negative BI holder shares),  V_up = sum (F0(y) - F1(y+1))_+ (negative non-holder shares)
  W1min = V_dn + V_up;  bounds under E|Y1-Y0| <= w:  [max(q1[J+1], DiM - w + 2 V_dn), min(1 - q1[0], DiM + w - 2 V_up)].
"""
import os, sys
import numpy as np

B4 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R4 = os.path.dirname(B4)
PIPE = os.path.join(R4, "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE)
sys.path.insert(0, os.path.join(R4, "sandbox", "bounds"))
import listdata as D  # noqa
import listlp as L  # noqa

LISTS = os.path.join(R4, "sandbox", "bounds", "data", "lists.json")
RESULTS = os.path.join(B4, "results")


class TransportBudget(L.Assumption):
    """E[c(|Y1 - Y0|)] <= b with c(k) = k**p (p = 0 is the TV budget P(Y1 != Y0) <= b, p = 1 is W1)."""
    relaxes = "A.no_design_effect"

    def __init__(self, b, p=1.0):
        self.b, self.p = b, p

    def apply(self, m):
        k = np.abs(m.y1 - m.y0).astype(float)
        cost = (k > 0).astype(float) if self.p == 0 else k ** self.p
        m.add_le(cost, self.b)


class MaxDisplacement(L.Assumption):
    """|Y1 - Y0| <= k for every respondent."""
    def __init__(self, k):
        self.k = k

    def apply(self, m):
        m.zero |= np.abs(m.y1 - m.y0) > self.k


NOMIS = lambda: [L.NoLiars(), L.NoFalseConfessions()]


def cdfs(q0, q1):
    return np.cumsum(q0), np.cumsum(q1)


def pieces(q0, q1):
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    J = len(q0) - 1
    F0, F1 = cdfs(q0, q1)
    Lo, Up = F1[:J], F1[1:J + 1]
    Vdn = float(np.clip(Lo - F0[:J], 0, None).sum())
    Vup = float(np.clip(F0[:J] - Up, 0, None).sum())
    dim = float(np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0)
    return dict(J=J, Vdn=Vdn, Vup=Vup, W1min=Vdn + Vup, DiM=dim, floor=float(q1[J + 1]), ceil=float(1 - q1[0]))


def w1_bounds(q0, q1, w):
    """Closed-form sharp prevalence bounds under NoLiars, NoFalseConfessions, E|Y1-Y0| <= w; None if empty."""
    s = pieces(q0, q1)
    if w < s["W1min"] - 1e-12:
        return None
    return (max(s["floor"], s["DiM"] - w + 2 * s["Vdn"]), min(s["ceil"], s["DiM"] + w - 2 * s["Vup"]))


def mean_bounds(q0, q1, eta):
    """Closed-form sharp bounds under NoLiars, NoFalseConfessions, |E[Y1-Y0]| <= eta (box argument)."""
    s = pieces(q0, q1)
    lo, hi = max(s["floor"], s["DiM"] - eta), min(s["ceil"], s["DiM"] + eta)
    return None if lo > hi + 1e-12 else (lo, hi)


def lp_bounds(d, extra):
    r = L.bounds(d, NOMIS() + list(extra))
    return (r.lower, r.upper) if r.feasible else None


def w1_dist(p, q):
    """W1 between two distributions on consecutive integers starting at 0 (pad the shorter with zeros)."""
    n = max(len(p), len(q))
    P = np.cumsum(np.pad(np.asarray(p, float), (0, n - len(p))))
    Q = np.cumsum(np.pad(np.asarray(q, float), (0, n - len(q))))
    return float(np.abs(P - Q).sum())


def w1_bounds_transport(q0, q1, w):
    """Transport form of the same bounds: [max(q1[J+1], W1(q0,q1) - w), min(1 - q1[0], 1 - W1(q0+1, q1) + w)]."""
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    J = len(q0) - 1
    a = w1_dist(q0, q1)
    b = w1_dist(np.concatenate([[0.0], q0]), q1)
    lo, hi = max(q1[J + 1], a - w), min(1 - q1[0], 1 - b + w)
    return None if lo > hi + 1e-12 else (lo, hi)


def vec_bounds(Q0, Q1, w):
    """Vectorised closed-form bounds for arrays of draws Q0 (R x J+1), Q1 (R x J+2). Returns lo, hi, w1min."""
    F0 = np.cumsum(Q0, 1); F1 = np.cumsum(Q1, 1)
    J = Q0.shape[1] - 1
    a = np.abs(F0[:, :J] - F1[:, :J]).sum(1) + Q1[:, J + 1]          # W1(q0, q1)
    b = np.abs(F0[:, :J] - F1[:, 1:J + 1]).sum(1) + Q1[:, 0]         # W1(q0 + 1, q1)
    lo = np.maximum(Q1[:, J + 1], a - w)
    hi = np.minimum(1 - Q1[:, 0], 1 - b + w)
    w1min = np.maximum(0.0, (a + b - 1) / 2)
    return lo, hi, w1min


def box_knapsack_bounds(q0, q1, budget, disp=None):
    """Sharp bounds when the feasible treated control-count CDFs are a coordinate box and the budget is an L1 ball
    around F0 (W1 <= budget). disp=k adds |Y1 - Y0| <= k, i.e. F0(y-k) <= F(y) <= F0(y+k). For disp=1 this is also
    the sharp set under TV <= budget plus one-item moves (TV = W1 for moves of at most one item)."""
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    lo, up = F1[:J].copy(), F1[1:J + 1].copy()
    if disp is not None:
        F0x = lambda y: 0.0 if y < 0 else (1.0 if y >= J else F0[y])
        lo = np.maximum(lo, [F0x(y - disp) for y in range(J)])
        up = np.minimum(up, [F0x(y + disp) for y in range(J)])
    if np.any(lo > up + 1e-12):
        return None
    c = np.clip(F0[:J], lo, up)
    base = float(np.abs(c - F0[:J]).sum())
    if budget < base - 1e-12:
        return None
    slack = budget - base
    pi0 = q1[J + 1] + float((c - F1[:J]).sum())
    return (pi0 - min(slack, float((c - lo).sum())), pi0 + min(slack, float((up - c).sum())))
