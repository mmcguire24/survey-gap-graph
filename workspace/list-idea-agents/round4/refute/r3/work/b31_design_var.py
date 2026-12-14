"""Refuter r3: price in variance of the two-treated-arm designs found in b31_more.py (d).
Control arm + two treated arms, each a count coarsening with no holder-only report, identified (null-space test).
At each dataset's control law, independent of the trait, pi = 0.3 (and 0.1): efficient asymptotic n*Var of pi over
linear unbiased estimators (multinomial arms), best allocation on a grid, vs the standard two-arm count list (50/50,
efficient = DiM, the model is saturated). NoDesignEffect, NoLiars, NoFalseConfessions kept in every arm.
Pairs: (i) the pair with the smallest design eps (from b31_more run d_design_level.json), (ii) top merge + cyclic.
"""
import json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b31_refute import rows_ctrl, rows_treat, eff_var, eps_indep, D, runstamp, R4  # noqa

RUN_D = os.path.join(R4, "refute/r3/work/results/20261214T023056035258Z-2c7c803b/d_design_level.json")


def top(J): return [[v] for v in range(J)] + [[J, J + 1]]
def cyc(J): return [[0, J + 1]] + [[v] for v in range(1, J + 1)]


def best3(theta, J, B1, B2):
    C, T1, T2 = rows_ctrl(J), rows_treat(J, B1), rows_treat(J, B2)
    best = None
    for wc in np.linspace(0.1, 0.8, 36):
        for wt in np.linspace(0.05, 0.85, 41):
            wy = 1 - wc - wt
            if wy < 0.05:
                continue
            v = eff_var(theta, [(wc, C), (wt, T1), (wy, T2)], J)
            if best is None or v < best[0]:
                best = (v, wc, wt, wy)
    return best


if __name__ == "__main__":
    dd = json.load(open(RUN_D))
    with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH, RUN_D], seed=0,
                      root=os.path.join(R4, "refute/r3/work/results")) as run:
        rows = []
        for r in dd["dataset_control_laws"]["rows"]:
            J = r["J"]; m = np.asarray(r["m"]); B1, B2 = r["pair"]
            rec = dict(key=r["key"], J=J, design_eps=r["min_design_eps"], eps_top=eps_indep(m, top(J)))
            for pi in (0.1, 0.3):
                th = np.r_[pi * m, (1 - pi) * m]
                std = eff_var(th, [(0.5, rows_ctrl(J)), (0.5, rows_treat(J, [[v] for v in range(J + 2)]))], J)
                bp = best3(th, J, B1, B2); tc = best3(th, J, top(J), cyc(J))
                rec[f"pi{pi}"] = dict(nvar_standard=std, ratio_min_eps_pair=bp[0] / std, shares_min_eps_pair=bp[1:],
                                      ratio_top_cyclic=tc[0] / std)
            rows.append(rec); print(rec["key"], round(rec["pi0.3"]["ratio_min_eps_pair"], 3),
                                    round(rec["pi0.3"]["ratio_top_cyclic"], 3), flush=True)
        summ = {}
        for pi in (0.1, 0.3):
            a = [x[f"pi{pi}"]["ratio_min_eps_pair"] for x in rows]; b = [x[f"pi{pi}"]["ratio_top_cyclic"] for x in rows]
            summ[f"pi{pi}"] = dict(min_eps_pair=dict(median=float(np.median(a)), min=float(min(a)), max=float(max(a))),
                                   top_cyclic=dict(median=float(np.median(b)), min=float(min(b)), max=float(max(b))))
        summ["n_design_eps_below_top_eps"] = int(sum(x["design_eps"] < x["eps_top"] - 1e-9 for x in rows))
        summ["n"] = len(rows)
        run.save("design_var.json", dict(rows=rows, summary=summ))
        print(json.dumps(summ, indent=1))
