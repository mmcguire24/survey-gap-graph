"""Shared helpers for the a3 scripts: paths, the typed loader, the engine, and two extra assumptions."""
import os, sys
import numpy as np

A3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R3 = "/mnt/project-files/list-idea-agents/round3"
PIPE = os.path.join(R3, "sandbox", "fields", "list_experiments", "pipeline")
BOUNDS = os.path.join(R3, "sandbox", "bounds")
LISTS = os.path.join(BOUNDS, "data", "lists.json")
RESULTS = os.path.join(A3, "results")
sys.path.insert(0, PIPE)
sys.path.insert(0, BOUNDS)
import listdata as D  # noqa: E402
import listlp as L    # noqa: E402
from runstamp import Run  # noqa: E402

MISREPORT_FREE = [L.NoLiars(), L.NoFalseConfessions()]   # only the design effect is ever relaxed in a3


class JumpCap(L.Assumption):
    """Every respondent's control answer moves by at most k items: |y1 - y0| <= k (k = J: no restriction)."""
    relaxes = "A.no_design_effect"

    def __init__(self, k):
        self.k = k

    def apply(self, m):
        m.zero |= np.abs(m.y1 - m.y0) > self.k


def truth(pi):
    return [L.PrevalenceAtMost(pi), L.PrevalenceAtLeast(pi)]


def eps_star(d, pi, extra=()):
    """Smallest share of respondents whose control answer moves, given the counts, prevalence exactly pi,
    no liars, no false confessions and the extra assumptions. None if no model fits."""
    return L.min_share(d, MISREPORT_FREE + list(extra) + truth(pi), lambda m: m.moved)


def dim_se(d):
    """Difference in means (engine coordinates) and its standard error from the raw counts (Neyman)."""
    raw = D.load(d.key, "raw")
    n0, n1 = np.asarray(raw["n0"], float), np.asarray(raw["n1"], float)
    y0, y1 = np.arange(len(n0)), np.arange(len(n1))
    p0, p1 = n0 / n0.sum(), n1 / n1.sum()
    v0 = p0 @ (y0 - p0 @ y0) ** 2
    v1 = p1 @ (y1 - p1 @ y1) ** 2
    return d.dim, float(np.sqrt(v0 / n0.sum() + v1 / n1.sum()))
