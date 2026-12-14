"""Refuter r3: per-partition adversarial search of log W + J*eps over (control law m, prevalence pi) jointly
(the idea fixed pi = 0.3). Single treated arm, NoDesignEffect/NoLiars/NoFalseConfessions kept."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b31_refute import partitions, _any_ho, eps_indep, width_lp, D, runstamp, R4  # noqa


def run(J, starts, seed):
    rng = np.random.default_rng(seed)
    parts = [B for B in partitions(list(range(J + 2))) if not _any_ho(J, B) and len(B) > 1]
    res = []
    for B in parts:
        def f(t):
            m = np.exp(t[:-1] - t[:-1].max()); m /= m.sum(); pi = 1 / (1 + np.exp(-t[-1]))
            e = eps_indep(m, B)
            if not np.isfinite(e): return 50.0
            w = width_lp(J, B, np.c_[(1 - pi) * m, pi * m])
            return 50.0 if w is None else float(np.log(max(w, 1e-300)) + J * e)
        best = (np.inf, None)
        for _ in range(starts):
            t0 = np.r_[rng.normal(0, 3, J + 1), rng.normal(0, 2)]
            r = minimize(f, t0, method="Nelder-Mead", options=dict(maxiter=1500, xatol=1e-9, fatol=1e-12))
            if r.fun < best[0]: best = (float(r.fun), r.x)
        m = np.exp(best[1][:-1] - best[1][:-1].max()); m /= m.sum()
        res.append(dict(partition=B, min=best[0], m=m.tolist(), pi=float(1 / (1 + np.exp(-best[1][-1])))))
    res.sort(key=lambda r: r["min"])
    return dict(J=J, partitions=len(parts), starts=starts, overall_min=res[0]["min"], worst5=res[:5],
                n_negative_below_1e9=sum(r["min"] < -1e-9 for r in res))


if __name__ == "__main__":
    with runstamp.Run(__file__, data=[D.LISTS_PATH], seed=11, root=os.path.join(R4, "refute/r3/work/results")) as rr:
        out = [run(2, 12, 1), run(3, 8, 2), run(4, 3, 3)]
        rr.save("frontier_per_partition.json", out)
        print(json.dumps([{k: v for k, v in o.items() if k != "worst5"} | {"worst": o["worst5"][:2]} for o in out], indent=1, default=str))
