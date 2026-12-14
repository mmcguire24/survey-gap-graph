"""Functions shared by r4 RB1 scripts (same code as in r1_gk.py)."""
import math
import numpy as np
from scipy.stats import norm

def vb(Q0, Q1, w):
    F0, F1 = np.cumsum(Q0, 1), np.cumsum(Q1, 1); J = Q0.shape[1] - 1
    a = np.abs(F0[:, :J] - F1[:, :J]).sum(1) + Q1[:, J + 1]
    b = np.abs(F0[:, :J] - F1[:, 1:J + 1]).sum(1) + Q1[:, 0]
    return np.maximum(Q1[:, J + 1], a - w), np.minimum(1 - Q1[:, 0], 1 - b + w), (a + b - 1) / 2

def dirich(rng, c, R):
    g = rng.gamma(np.asarray(c, float) + 0.5, size=(R, len(c))); return g / g.sum(1, keepdims=True)

def post_p(rng, c0, c1, R=4000):
    _, _, wm = vb(dirich(rng, c0, R), dirich(rng, c1, R), 0.0); return float((wm > 1e-12).mean())

def bonf_test(q0, q1, n0, n1, alpha=0.05, adjust=True):
    J = len(q0) - 1; F0, F1 = np.cumsum(q0), np.cumsum(q1)
    z = norm.ppf(1 - alpha / (2 * J + 2)) if adjust else norm.ppf(1 - alpha)
    for y in range(J):
        d = F0[y] - F1[y]; v = F0[y] * (1 - F0[y]) / n0 + F1[y] * (1 - F1[y]) / n1
        e = F1[y + 1] - F0[y]; ve = F0[y] * (1 - F0[y]) / n0 + F1[y + 1] * (1 - F1[y + 1]) / n1
        if d + z * math.sqrt(max(v, 0)) < -1e-12 or e + z * math.sqrt(max(ve, 0)) < -1e-12:
            return True
    return False
