"""Shared helpers for agent c3 (round 5). Paths, engine import, BI-implied populations."""
import os, sys
import numpy as np

C3 = os.path.dirname(os.path.abspath(__file__))
try:
    import scipy.optimize  # noqa: F401
except ImportError:          # not installed here; use the validated numpy simplex in _shim/
    sys.path.insert(0, os.path.join(C3, "_shim"))
R5 = os.path.dirname(C3)
PIPE = os.path.join(R5, "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE)
import listdata as D          # noqa: E402
import runstamp               # noqa: E402
sys.path.insert(0, os.path.join(D.ROOT, "bounds"))
import listlp as L            # noqa: E402

RESULTS = os.path.join(C3, "results")
LISTS = D.LISTS_PATH
SEED_DATA = os.path.join(R5, "seed", "data")


def bi_population(d):
    """Population of (y0, z) implied by the Blair-Imai shares of ListData d (engine coordinate), negative shares
    set to 0 and renormalised. Returns array P[y, z] (J+1 x 2) and the total negative mass removed."""
    s = L.blair_imai_shares(d)
    P = np.array([[s[(y, 0)], s[(y, 1)]] for y in range(d.J + 1)])
    neg = float(-P[P < 0].sum())
    P = np.clip(P, 0, None)
    P = P / P.sum()
    return P, neg


def q_from_population(P):
    """Control and treated count laws under no design effect, no liars, no false confessions."""
    J = P.shape[0] - 1
    q0 = P.sum(1)
    q1 = np.zeros(J + 2)
    for y in range(J + 1):
        q1[y] += P[y, 0]
        q1[y + 1] += P[y, 1]
    return q0, q1
