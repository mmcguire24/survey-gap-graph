"""b4 / OT1 artefact check: is the TV(eps) vs one-item TV(eps) width ratio a property of these lists or of the
TV budget itself? Recompute on placebo splits (artefact_check.placebo_split: no sensitive item, prevalence 0),
3 splits per dataset, eps = max(TVmin, W1min) + 0.05."""
import numpy as np, otlib as O
import runstamp, artefact_check as A

with runstamp.Run(__file__, data=[O.LISTS], seed=0, root=O.RESULTS) as run:
    out = []
    for key in O.D.datasets():
        for r in range(3):
            p = A.placebo_split(key, seed=200 + r)
            s = O.pieces(p.q0, p.q1)
            eps = max(O.L.min_design_effect(p, O.NOMIS()), s["W1min"]) + 0.05
            tv = O.lp_bounds(p, [O.L.DesignEffectTV(eps)])
            one = O.box_knapsack_bounds(p.q0, p.q1, eps, disp=1)
            out.append(dict(key=key, rep=r, eps=eps, tv=tv, one=one, ratio=(tv[1] - tv[0]) / (one[1] - one[0])))
    rat = np.array([x["ratio"] for x in out])
    summ = dict(n=len(out), median=float(np.median(rat)), min=float(rat.min()), max=float(rat.max()))
    run.save("placebo_ratio.json", out); run.save("summary.json", summ)
    print(run.stamp, summ)
