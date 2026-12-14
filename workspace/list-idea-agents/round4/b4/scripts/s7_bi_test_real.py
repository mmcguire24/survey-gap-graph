"""b4 / RB1 comparator: the Bonferroni one-sided type-share test at 5% (s3_coverage.bi_test_rejects; our own simple
test, not the Blair-Imai 2012 R implementation) on the 31 datasets and on the same 155 placebo splits as s2
(seeds 100-104)."""
import numpy as np, otlib as O
import runstamp, artefact_check as A
from s3_helpers import bi_test_rejects

with runstamp.Run(__file__, data=[O.LISTS], seed=0, root=O.RESULTS) as run:
    real = {}
    for key in O.D.datasets():
        raw = O.D.load(key, coordinate="raw"); d = O.D.load(key, coordinate="engine")
        real[key] = bool(bi_test_rejects(d.q0, d.q1, sum(raw["n0"]), sum(raw["n1"])))
    plac = []
    for key in O.D.datasets():
        for r in range(5):
            p = A.placebo_split(key, seed=100 + r)
            plac.append(bool(bi_test_rejects(p.q0, p.q1, sum(p.n0), sum(p.n1))))
    summ = dict(real_rejections=f"{sum(real.values())} of {len(real)}", rejected=[k for k, v in real.items() if v],
                placebo_rejection_rate=float(np.mean(plac)), n_placebo=len(plac))
    run.save("summary.json", summ)
    print(run.stamp, summ)
