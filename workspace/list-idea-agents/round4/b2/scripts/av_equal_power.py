"""Idea B2-AV: expected sample size of the anytime-valid existence e-process versus the fixed-n one-sided DiM z-test
at EQUAL power (like with like). Reads the av_real.json run given on the command line (no new simulation for E1);
for each claim dataset, the fixed-n sample with the power the e-process reaches within the fielded N is
n_fix = 2 (v1 + v0) (z_0.95 + z_power)^2 / dim^2 (normal approximation, Bernoulli 1/2 arms; power capped at 0.995),
and the comparison is E[min(stopping time, N)] / n_fix."""
import json, os, sys
import numpy as np
from scipy.stats import norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b2lib as B
from runstamp import Run

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "results"))
src = sys.argv[1]
with Run(__file__, data=[B.LISTS, src], seed=None, root=ROOT) as run:
    rows = json.load(open(src))["rows"]
    out = []
    for r in rows:
        if not r["claim"]:
            continue
        n0, n1, J = B.counts(r["key"])
        q0, q1 = n0 / n0.sum(), n1 / n1.sum()
        v = lambda q: (np.arange(len(q)) ** 2) @ q - (np.arange(len(q)) @ q) ** 2
        pw = min(r["e1_power_at_N"], 0.995)
        n_fix = 2 * (v(q0) + v(q1)) * (norm.ppf(.95) + norm.ppf(pw)) ** 2 / r["dim"] ** 2
        out.append(dict(key=r["key"], N=r["N"], e1_power_at_N=r["e1_power_at_N"], e1_mean_n=r["e1_mean_stop_capped_at_N"],
                        n_fixed_equal_power=float(n_fix), ratio=float(r["e1_mean_stop_capped_at_N"] / n_fix),
                        share_of_fielded=r["e1_mean_stop_capped_at_N"] / r["N"]))
    rat = [o["ratio"] for o in out]
    summ = dict(n=len(out), ratio_median=float(np.median(rat)), ratio_min=float(min(rat)), ratio_max=float(max(rat)),
                n_ratio_below_1=int(sum(x < 1 for x in rat)),
                share_of_fielded_median=float(np.median([o["share_of_fielded"] for o in out])))
    run.save("av_equal_power.json", dict(rows=out, summary=summ, source=src))
    for o in out:
        print(o)
    print(json.dumps(summ, indent=1))
