"""r4: is the TV(eps) / one-item TV(eps) width ratio a property of the TV restriction (stable across count laws)?
Random no-design-effect laws (type shares Dirichlet(a), a in {0.3, 1, 3}), J = 3, 4, eps = max(TVmin, W1min) + 0.05.
NoLiars + NoFalseConfessions built in (coupling LP)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, common as C, runstamp
with runstamp.Run(__file__, data=[C.LISTS], seed=5, root=C.RESULTS) as run:
    rng = np.random.default_rng(5); out = {}
    for J in (3, 4):
        for a in (0.3, 1.0, 3.0):
            rs = []
            for t in range(40):
                s = rng.dirichlet(np.ones(2 * (J + 1)) * a); s0, s1 = s[:J + 1], s[J + 1:]
                q0 = s0 + s1; q1 = np.zeros(J + 2); q1[:J + 1] += s0; q1[1:] += s1
                tvmin = C.coupling_lp(q0, q1, "tv", objective="mincost"); w1min = C.coupling_lp(q0, q1, "w1", objective="mincost")
                eps = max(tvmin, w1min) + 0.05
                tv = C.coupling_lp(q0, q1, "tv", budget=eps); d1 = C.coupling_lp(q0, q1, "tv", budget=eps, maxdisp=1)
                if d1[1] - d1[0] > 1e-9:
                    rs.append((tv[1] - tv[0]) / (d1[1] - d1[0]))
            out[f"J{J}_a{a}"] = dict(n=len(rs), median=float(np.median(rs)), p10=float(np.quantile(rs, 0.1)), p90=float(np.quantile(rs, 0.9)))
    run.save("summary.json", out); print(run.stamp); print(json.dumps(out, indent=1))
