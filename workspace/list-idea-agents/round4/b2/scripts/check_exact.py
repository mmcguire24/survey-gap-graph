"""Brute-force check of the exact cell tests and cell lower bounds (idea B2-RI).

For small finite populations (N units, J control items) with fixed potential outcomes, enumerate every complete
randomization (n0 controls) and compute the exact rejection probability of each cell test at several alpha, and the
coverage of each cell lower confidence bound. Populations are drawn at random: half inside the bounded null
0 <= tau_i <= 1, half with arbitrary design effects (for LCB coverage). Reports the worst case found.
"""
import itertools, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b2lib as B
from runstamp import Run

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "results"))


def arm_counts(y0, y1, ctrl_mask, J):
    n0 = np.bincount(y0[ctrl_mask], minlength=J + 1)
    n1 = np.bincount(y1[~ctrl_mask], minlength=J + 2)
    return n0, n1


def crossers(y0, y1, side, y):
    if side == "defl":
        return int(np.sum((y0 >= y + 1) & (y1 <= y)))
    return int(np.sum((y0 <= y - 1) & (y1 >= y + 1)))


with Run(__file__, data=[B.LISTS], seed=11, root=ROOT) as run:
    rng = np.random.default_rng(11)
    alphas = [0.05, 0.1, 0.2, 0.3]
    worst_size = {a: 0.0 for a in alphas}      # max over null populations and cells of P(p <= alpha)
    worst_cov_def = {a: 0.0 for a in alphas}   # max over populations and cells of P(LCB > truth)
    worst_cov_lcb_movers = 0.0                 # P(movers LCB > true movers) at alpha=0.2
    npop = 0
    for N, n0c, J in [(8, 4, 2), (9, 4, 3), (10, 5, 3), (10, 6, 2)]:
        assigns = [np.isin(np.arange(N), c) for c in itertools.combinations(range(N), n0c)]
        for rep in range(60):
            y0 = rng.integers(0, J + 1, N)
            if rep % 2 == 0:       # inside the bounded null: tau in {0,1}, respecting ranges
                tau = rng.integers(0, 2, N)
                tau[y0 + tau > J + 1] = 0
            else:                  # arbitrary effects
                y1 = rng.integers(0, J + 2, N)
                tau = y1 - y0
            y1 = y0 + tau
            npop += 1
            inside = bool(np.all((tau >= 0) & (tau <= 1)))
            true_mov = int(np.sum((tau < 0) | (tau > 1)))
            for side, y in B.cells(J):
                truth = crossers(y0, y1, side, y)
                ps = []
                lcbs = {a: [] for a in alphas}
                for m in assigns:
                    n0, n1 = arm_counts(y0, y1, m, J)
                    ps.append(B.cell_p(n0, n1, side, y, truth))
                    for a in alphas:
                        lcbs[a].append(B.cell_lcb(n0, n1, side, y, a))
                ps = np.array(ps)
                for a in alphas:
                    rej = float(np.mean(ps <= a))      # test of the TRUE count j = truth (valid if <= a)
                    worst_size[a] = max(worst_size[a], rej - a)
                    cov = float(np.mean(np.array(lcbs[a]) > truth))
                    worst_cov_def[a] = max(worst_cov_def[a], cov - a)
            exceed = []
            for m in assigns:
                n0, n1 = arm_counts(y0, y1, m, J)
                exceed.append(B.movers_lcb(n0, n1, 0.2)["total"] > true_mov)
            worst_cov_lcb_movers = max(worst_cov_lcb_movers, float(np.mean(exceed)))
    out = dict(populations=npop,
               max_excess_rejection_over_alpha_at_true_j={str(a): v for a, v in worst_size.items()},
               max_excess_lcb_noncoverage_over_alpha={str(a): v for a, v in worst_cov_def.items()},
               max_movers_lcb_noncoverage_alpha_0p2=worst_cov_lcb_movers,
               verdict="exact validity holds in every enumerated population if all excesses <= 0 (up to 1e-12)")
    run.save("check_exact.json", out)
    print(json.dumps(out, indent=1))
