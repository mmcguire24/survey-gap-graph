"""Shared helpers for a2 (sampling uncertainty for engine quantities)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
R3 = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
PIPE = os.path.join(R3, "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE)
import listdata as D  # noqa
sys.path.insert(0, os.path.join(D.ROOT, "bounds"))
import listlp as L  # noqa
LISTS = D.LISTS_PATH
RESULTS = os.path.join(HERE, "results")


def cdfs(q0, q1):
    J = len(q0) - 1
    F0 = np.cumsum(q0)[:J + 1]
    F1 = np.cumsum(q1)[:J + 2]
    return F0, F1


def epsmin_closed(q0, q1):
    """Candidate closed form: eps_min = max_y (F1(y)-F0(y))_+ + max_y (F0(y-1)-F1(y))_+ (y = 0..J)."""
    F0, F1 = cdfs(q0, q1)
    J = len(q0) - 1
    a = max(0.0, max(F1[y] - F0[y] for y in range(J + 1)))
    b = max(0.0, max(F0[y - 1] - F1[y] for y in range(1, J + 1)))
    return a + b


def engine_counts(key):
    """Counts in engine coordinates ('no' lists mirrored), from the typed loader."""
    raw = D.load(key, "raw")
    n0, n1 = np.asarray(raw["n0"], int), np.asarray(raw["n1"], int)
    if not raw.get("affirmative", True):
        n0, n1 = n0[::-1].copy(), n1[::-1].copy()
    e = D.load(key, "engine")
    assert np.allclose(n0 / n0.sum(), e.q0) and np.allclose(n1 / n1.sum(), e.q1)
    return n0, n1


def bi_null(q0, q1):
    """Closest-in-spirit Blair-Imai-consistent population: keep q0, set P(z=1 | y0=y) to the clipped plug-in
    ratio (F0(y) - F1(y)) / q0(y) in [0, 1], rebuild q1 = shift. eps_min = 0 by construction."""
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    p = np.zeros(J + 1)
    for y in range(J + 1):
        if q0[y] > 0:
            p[y] = np.clip((F0[y] - F1[y]) / q0[y], 0, 1)
    n1 = np.zeros(J + 2)
    for y in range(J + 1):
        n1[y] += q0[y] * (1 - p[y]); n1[y + 1] += q0[y] * p[y]
    return q0.copy(), n1, p


def shift_arm(q0, p, e, direction):
    """Treated arm with a design effect: a share e of respondents (taken proportionally from those who can move)
    has y1 = y0 - 1 ('down') or y0 + 1 ('up'); trait z ~ Bernoulli(p[y0]) independent of the move.
    Returns q1 and the exact P(y1 != y0) used (= e)."""
    J = len(q0) - 1
    can = np.array([q0[y] if (y >= 1 if direction == 'down' else y <= J - 1) else 0 for y in range(J + 1)])
    m = e * can / can.sum()                       # mass moved from each y0
    q1 = np.zeros(J + 2)
    for y in range(J + 1):
        stay, mv = q0[y] - m[y], m[y]
        y1 = y - 1 if direction == 'down' else y + 1
        for yy, mass in ((y, stay), (y1, mv)):
            if mass > 0:
                q1[yy] += mass * (1 - p[y]); q1[yy + 1] += mass * p[y]
    return q1
