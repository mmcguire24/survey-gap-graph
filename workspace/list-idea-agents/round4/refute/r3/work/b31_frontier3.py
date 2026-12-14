"""Refuter r3: adversarial search of log W + J*eps over (control law m, prevalence pi) JOINTLY, per partition
(the idea fixed pi = 0.3; b31_more (e) shows the single-arm width at an independent law depends on pi for J >= 3).
Single treated arm, every count coarsening with no holder-only report except the trivial one-block partition.
NoDesignEffect / NoLiars / NoFalseConfessions kept. Supersedes b31_frontier2.py (its run was cut off, empty folder).
usage: python3 -I b31_frontier3.py J starts maxiter seed"""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b31_refute import partitions, _any_ho, eps_indep, width_lp, D, runstamp, R4  # noqa

J, starts, maxiter, seed = (int(a) for a in sys.argv[1:5])
rng = np.random.default_rng(seed)
parts = [B for B in partitions(list(range(J + 2))) if not _any_ho(J, B) and len(B) > 1]


def unpack(t):
    m = np.exp(np.clip(t[:-1] - t[:-1].max(), -30, 0)); m /= m.sum()
    pi = 1e-3 + (1 - 2e-3) / (1 + np.exp(-t[-1]))
    return m, pi


with runstamp.Run(__file__, data=[D.LISTS_PATH], seed=seed, root=os.path.join(R4, "refute/r3/work/results")) as rr:
    res = []
    for B in parts:
        def f(t):
            m, pi = unpack(t); e = eps_indep(m, B)
            if not np.isfinite(e): return 50.0
            w = width_lp(J, B, np.c_[(1 - pi) * m, pi * m])
            return 50.0 if w is None else float(np.log(max(w, 1e-300)) + J * e)
        best = (np.inf, None)
        for s in range(starts):
            t0 = np.r_[rng.normal(0, 2, J + 1), rng.choice([-5.0, -2.0, 0.0, 2.0, 5.0])]
            r = minimize(f, t0, method="Nelder-Mead", options=dict(maxiter=maxiter, xatol=1e-9, fatol=1e-12))
            if r.fun < best[0]: best = (float(r.fun), r.x)
        m, pi = unpack(best[1])
        res.append(dict(partition=B, min=best[0], m=m.tolist(), pi=float(pi)))
    res.sort(key=lambda r: r["min"])
    out = dict(J=J, partitions=len(parts), starts=starts, maxiter=maxiter, overall_min=res[0]["min"],
               n_below_minus_1e9=sum(r["min"] < -1e-9 for r in res), worst5=res[:5])
    rr.save(f"frontier_joint_pi_J{J}.json", out)
    print(json.dumps(out, default=str)[:2000])
