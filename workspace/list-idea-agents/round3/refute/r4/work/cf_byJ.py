"""Where the a4 closed form for eps_min fails: failure rate by J on random instances, smallest J with a failure,
a minimal J=2/3 counterexample if any, and failures among near-model instances (eps_min < 0.1)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
with Run(__file__, data=[LISTS], seed=8, root=OUT) as run:
    rng = np.random.default_rng(8)
    out = {}
    first = {}
    for J in range(1, 7):
        fails, near_n, near_fail, n = 0, 0, 0, 600
        for it in range(n):
            if it % 2 == 0:
                alpha = rng.choice([0.2, 1.0])
                q0 = rng.dirichlet(np.full(J + 1, alpha)); q1 = rng.dirichlet(np.full(J + 2, alpha))
            else:   # near-model: BI-model population with a small random perturbation of q1
                g = rng.dirichlet(np.ones(J + 1)); h = rng.random(J + 1) * rng.random()
                q0 = g.copy(); q1 = np.zeros(J + 2)
                for y in range(J + 1):
                    q1[y] += g[y] * (1 - h[y]); q1[y + 1] += g[y] * h[y]
                q1 = np.abs(q1 + rng.normal(0, 0.03, J + 2)); q1 /= q1.sum()
            d = L.ListData(J, q0.tolist(), q1.tolist())
            lp = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
            cf = C.eps_min_cf(d.q0, d.q1)
            if lp is None:
                continue
            bad = abs(lp - cf) > 1e-7
            fails += bad
            if lp < 0.1:
                near_n += 1; near_fail += bad
            if bad and J not in first:
                first[J] = dict(q0=np.round(q0, 4).tolist(), q1=np.round(q1, 4).tolist(), lp=lp, cf=cf)
            assert cf <= lp + 1e-7, "closed form above LP"
        out[J] = dict(n=n, fail_rate=fails / n, near_n=near_n, near_fail=near_fail)
        print(J, out[J], flush=True)
    out["first_counterexample_by_J"] = first
    for J, v in first.items(): print(J, v)
    run.save("cf_byJ.json", out)
