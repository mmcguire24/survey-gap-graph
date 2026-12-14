"""A4-2 coverage, independent seeds: P(CC accepts true pi) (test-inversion coverage, REPS reps) for N-bnd, N-int and
near-boundary DGMs (holders at y0 = 2, 3 with small share delta each; NoDesignEffect, NoLiars, NoFalseConfessions
hold), plus CI widths (cc_ci_fast, bisection) vs DiM on WREPS reps. J = 3, n = 600 per arm, eps = 0."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from idea2_sim_util import dim_se
import numpy as np
from scipy.stats import binom
REPS, WREPS, N = int(os.environ.get("REPS", 1000)), int(os.environ.get("WREPS", 200)), 600

def near(delta, pi=0.08):
    g = binom.pmf(np.arange(4), 3, 0.5)
    sh = {(0, 0, 1): (pi - 2 * delta) * 0.25, (1, 1, 1): (pi - 2 * delta) * 0.75, (2, 2, 1): delta, (3, 3, 1): delta}
    non = g.copy()
    for (y, _, _), s in list(sh.items()): non[y] -= s
    for y in range(4): sh[(y, y, 0)] = non[y]
    assert min(sh.values()) >= 0
    return dgm._q(sh)

DG = {"N-bnd": dgm.DGMS["N-bnd"], "N-int": dgm.DGMS["N-int"],
      "near-0.003": lambda: near(0.003), "near-0.01": lambda: near(0.01), "near-0.02": lambda: near(0.02)}
with Run(__file__, data=[LISTS], seed=31, root=OUT) as run:
    rng = np.random.default_rng(31)
    out = {}
    for name, f in DG.items():
        q0, q1, pi = f()
        acc, dimc = [], []
        for r in range(REPS):
            c0, c1 = dgm.sample(q0, q1, N, N, rng)
            A, B, b = C.reduced_constraints(3, 0.0, pi0=pi)
            m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
            acc.append(not C.cc_test(m, S, A, B, b)["reject"])
            d, se = dim_se(c0, c1); dimc.append(abs(d - pi) <= 1.96 * se)
        wc, wd, fastcov = [], [], []
        for r in range(WREPS):
            c0, c1 = dgm.sample(q0, q1, N, N, rng)
            lo, hi = C.cc_ci_fast(c0, c1, 0.0)
            d, se = dim_se(c0, c1)
            if lo is not None: wc.append(hi - lo)
            fastcov.append(lo is not None and lo - 1e-9 <= pi <= hi + 1e-9)
            wd.append(2 * 1.96 * se)
        res = dict(pi=pi, reps=REPS, cc_test_coverage=float(np.mean(acc)), dim_coverage=float(np.mean(dimc)),
                   mcse=float(np.sqrt(0.05 * 0.95 / REPS)), wreps=WREPS, cc_fast_coverage=float(np.mean(fastcov)),
                   cc_median_width=float(np.median(wc)), dim_median_width=float(np.median(wd)))
        out[name] = res
        print(name, res, flush=True)
    run.save("cc_cov.json", out)
