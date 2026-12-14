"""Refuter r3, final pass (round 4): small checks that close the earlier partial runs.
(1) eff_var sanity: on each dataset's control law at independence (pi=0.3), the efficient n*Var of the standard
    50/50 count list equals the DiM variance Var(Y1)/0.5 + Var(Y0)/0.5 (saturated model).
(2) design eps of the top-merge + cyclic three-arm design = max(eps_top, eps_cyc) at the independent law,
    over 31 of 31 datasets, next to its variance ratio from design_var.json.
(3) counts from earlier runs: equivalence on merged data, cyclic-cheapest counts.
No assumption is relaxed anywhere: NoDesignEffect, NoLiars, NoFalseConfessions in every arm.
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b31_refute import rows_ctrl, rows_treat, eff_var, eps_indep, D, runstamp, R4  # noqa

RES = os.path.join(R4, "refute/r3/work/results")
DV = os.path.join(RES, "20261214T023541994899Z-a87973d7/design_var.json")
DL = os.path.join(RES, "20261214T023056035258Z-2c7c803b/d_design_level.json")
EQ = os.path.join(RES, "20261214T023056035258Z-2c7c803b/b_equivalence.json")
CC = os.path.join(RES, "20261214T023056035258Z-2c7c803b/c_cyclic_count.json")

def top(J): return [[v] for v in range(J)] + [[J, J + 1]]
def cyc(J): return [[0, J + 1]] + [[v] for v in range(1, J + 1)]

if __name__ == "__main__":
    with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH, DV, DL, EQ, CC], seed=0, root=RES) as run:
        dv = {r["key"]: r for r in json.load(open(DV))["rows"]}
        laws = {r["key"]: r for r in json.load(open(DL))["dataset_control_laws"]["rows"]}
        rows, maxerr = [], 0.0
        for k, r in laws.items():
            J = r["J"]; m = np.asarray(r["m"]); pi = 0.3
            th = np.r_[pi * m, (1 - pi) * m]
            std = eff_var(th, [(0.5, rows_ctrl(J)), (0.5, rows_treat(J, [[v] for v in range(J + 2)]))], J)
            y = np.arange(J + 1); v0 = m @ y**2 - (m @ y)**2
            v1 = v0 + pi * (1 - pi)          # independence: Var(Y0 + Z) = Var(Y0) + pi(1-pi)
            dim = v0 / 0.5 + v1 / 0.5
            maxerr = max(maxerr, abs(std - dim))
            et, ec = eps_indep(m, top(J)), eps_indep(m, cyc(J))
            rows.append(dict(key=k, J=J, eps_top=et, eps_cyc=ec, eps_top_cyc_design=max(et, ec),
                             ratio_top_cyc=dv[k]["pi0.3"]["ratio_top_cyclic"], eps_min_pair=dv[k]["design_eps"],
                             ratio_min_pair=dv[k]["pi0.3"]["ratio_min_eps_pair"]))
        f = lambda a: dict(median=float(np.median(a)), min=float(np.min(a)), max=float(np.max(a)))
        eq = json.load(open(EQ))["rows"]
        feas = [x for x in eq if x["liar_width_merged"] is not None]
        cc = json.load(open(CC))
        out = dict(
            effvar_vs_dim_max_abs_err=maxerr,
            n=len(rows),
            eps_top=f([x["eps_top"] for x in rows]),
            eps_top_cyc_design=f([x["eps_top_cyc_design"] for x in rows]),
            n_top_cyc_design_eps_le_eps_top=int(sum(x["eps_top_cyc_design"] <= x["eps_top"] + 1e-12 for x in rows)),
            ratio_top_cyc=f([x["ratio_top_cyc"] for x in rows]),
            eps_min_pair=f([x["eps_min_pair"] for x in rows]),
            ratio_min_pair=f([x["ratio_min_pair"] for x in rows]),
            n_min_pair_eps_lt_eps_top=int(sum(x["eps_min_pair"] < x["eps_top"] - 1e-9 for x in rows)),
            equivalence_merged=dict(feasible=len(feas),
                                    match=int(sum(abs(x["liar_width_merged"] - x["q0J"]) < 1e-9 for x in feas)),
                                    fielded_feasible=int(sum(x["liar_width_fielded"] is not None for x in feas)), fielded_narrower=int(sum(x["liar_width_fielded"] is not None and x["liar_width_fielded"] < x["q0J"] - 1e-9 for x in feas))),
            cyclic_cheapest=dict(idea_rule_of_31=cc["real_idea_rule"], both_lp_feasible=cc["real_both_feasible"],
                                 cheaper_when_both_feasible=cc["real_both_rule"],
                                 top_lp_infeasible_among_idea_rule=len(cc["real_idea_rule_but_top_infeasible"]),
                                 placebo=cc["placebo"], placebo_note=cc["placebo_note"]),
            rows=rows)
        run.save("final.json", out)
        print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
