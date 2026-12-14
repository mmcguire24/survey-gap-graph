"""A4-2 on the 31 datasets at eps in {0, 0.02, 0.05} (NoLiars, NoFalseConfessions, DesignEffectTV(eps)):
plug-in sharp bounds (engine-equivalent reduced LP), CC confidence set (grid inversion, step 0.0025, with the
accepted-point count to check it is an interval), CC specification test, and the DiM t-interval."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a4core as C
sys.path.insert(0, C.PIPE)
from runstamp import Run
from idea2_sim_util import dim_se

with Run(__file__, data=[C.LISTS], seed=0, root=os.path.join(C.HERE, "results")) as run:
    rows = []
    for k in C.D.datasets():
        J, c0, c1 = C.counts(k)
        d, se = dim_se(c0, c1)
        for eps in (0.0, 0.02, 0.05):
            pb = C.reduced_bounds(c0 / c0.sum(), c1 / c1.sum(), eps)
            spec = C.cc_eps(c0, c1, eps)
            lo0 = max(0.0, (pb[0] if pb else d) - 0.35); hi0 = min(1.0, (pb[1] if pb else d) + 0.35)
            g = C.cc_ci(c0, c1, eps, step=0.0025, lo=np.floor(lo0 * 400) / 400, hi=hi0)
            contiguous = g[0] is not None and abs((g[1] - g[0]) / 0.0025 + 1 - g[2]) < 0.5
            rows.append(dict(key=k, eps=eps, dim=d, dim_lo=d - 1.96 * se, dim_hi=d + 1.96 * se,
                             plug=pb, cc=(g[0], g[1]), cc_contiguous=contiguous, spec_p=spec["p"]))
            print(rows[-1], flush=True)

    def S(eps):
        R = [r for r in rows if r["eps"] == eps]
        out = dict(n=len(R),
                   plug_empty=sum(r["plug"] is None for r in R),
                   cc_empty=sum(r["cc"][0] is None for r in R),
                   plug_empty_cc_nonempty=sum(r["plug"] is None and r["cc"][0] is not None for r in R),
                   spec_reject=sum(r["spec_p"] < 0.05 for r in R),
                   noncontiguous=sum(r["cc"][0] is not None and not r["cc_contiguous"] for r in R),
                   plug_lower_pos=sum(r["plug"] is not None and r["plug"][0] > 0.005 for r in R),
                   cc_lower_pos=sum(r["cc"][0] is not None and r["cc"][0] > 0.005 for r in R),
                   dim_lower_pos=sum(r["dim_lo"] > 0 for r in R))
        ws = [(r["cc"][1] - r["cc"][0]) / (r["dim_hi"] - r["dim_lo"]) for r in R if r["cc"][0] is not None]
        out["median_width_ratio_cc_over_dim"] = float(np.median(ws))
        out["n_cc_narrower_than_dim_by_10pct"] = int(sum(w < 0.9 for w in ws))
        out["n_cc_wider_than_dim_by_10pct"] = int(sum(w > 1.1 for w in ws))
        return out
    summ = {str(e): S(e) for e in (0.0, 0.02, 0.05)}
    print(summ)
    run.save("idea2_real.json", dict(rows=rows, summary=summ))
