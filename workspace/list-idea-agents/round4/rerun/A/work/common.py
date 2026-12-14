"""Shared helpers for the round-4 second-agent re-run (A). Own code; only the sandbox engine/loader/runstamp are imported."""
import os, sys
import numpy as np

SANDBOX = "/mnt/project-files/list-idea-agents/round4/sandbox"
PIPE = os.path.join(SANDBOX, "fields/list_experiments/pipeline")
for p in (PIPE, os.path.join(SANDBOX, "bounds")):
    if p not in sys.path:
        sys.path.insert(0, p)
import listdata as D          # noqa: E402
import listlp as L            # noqa: E402
from runstamp import Run      # noqa: E402

LISTS = os.path.join(SANDBOX, "bounds/data/lists.json")
RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def engine_counts(key):
    """Integer counts in engine coordinate (NO-coded lists mirrored)."""
    r = D.load(key, "raw")
    n0, n1 = np.asarray(r["n0"], int), np.asarray(r["n1"], int)
    if not r.get("affirmative", True):
        n0, n1 = n0[::-1].copy(), n1[::-1].copy()
    return n0, n1, r["J"]


def w1min(q0, q1):
    """Smallest E|Y1-Y0| consistent with (q0,q1) under no liars / no false confessions (vectorised over rows):
    sum_y distance of F0(y) to the box [F1(y), F1(y+1)], y = 0..J-1."""
    q0, q1 = np.atleast_2d(q0), np.atleast_2d(q1)
    J = q0.shape[1] - 1
    F0, F1 = np.cumsum(q0, 1), np.cumsum(q1, 1)
    lo, hi, f = F1[:, :J], F1[:, 1:J + 1], F0[:, :J]
    return (np.clip(lo - f, 0, None) + np.clip(f - hi, 0, None)).sum(1)


def dirichlet(rng, counts, R, a=0.5):
    g = rng.gamma(np.asarray(counts, float) + a, size=(R, len(counts)))
    return g / g.sum(1, keepdims=True)


def placebo(n0_raw, rng):
    """Random half split of a control arm; pseudo-treated arm padded with an empty top cell."""
    n0 = np.asarray(n0_raw, int)
    people = np.repeat(np.arange(len(n0)), n0)
    rng.shuffle(people)
    h = len(people) // 2
    a = np.bincount(people[:h], minlength=len(n0))
    b = np.bincount(people[h:], minlength=len(n0))
    return a, np.concatenate([b, [0]])
