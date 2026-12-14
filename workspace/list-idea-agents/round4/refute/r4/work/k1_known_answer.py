"""r4 known-answer tests (refuter brief). Li 2019 keeps NoDesignEffect and NoFalseConfessions (design effect not
relaxed); every other computation keeps NoLiars and NoFalseConfessions."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, common as C
import listdata as D, listlp as L, runstamp

out = {}
with runstamp.Run(__file__, data=[C.LISTS], root=C.RESULTS) as run:
    # 1. Blair-Imai shares on 3 lists
    t1 = {}
    for key in ["AALL1", "HM09", "BIL14", "ACCG15_1", "RIS16"]:
        d = D.load(key, "engine")
        tr = L.type_ranges(d, L.blair_imai())
        bi = L.blair_imai_shares(d)
        h1, h0 = C.bi_shares(d.q0, d.q1)
        if tr is None:
            t1[key] = dict(feasible=False, min_hand_share=float(min(h1 + h0)))
            continue
        diff = max(max(abs(tr[k][0] - bi[k]), abs(tr[k][1] - bi[k])) for k in bi)
        diff_hand = max(max(abs(bi[(y, 1)] - h1[y]), abs(bi[(y, 0)] - h0[y])) for y in range(d.J + 1))
        t1[key] = dict(feasible=True, max_diff_lp_vs_closed=diff, max_diff_closed_vs_hand=diff_hand)
    out["blair_imai_shares"] = t1
    # 2. Li 2019 vs hand formula: lambda = 1 - q1(J+1)/q0(J); upper = sum_y min(t_y/(1-lambda), q0(y)),
    #    t_y = F0(y) - F1(y); lower = DiM (NoDesignEffect, NoFalseConfessions; liars allowed with stratum cap)
    t2 = {}
    for key in ["HM09", "FGMR16_2", "BIL14"]:
        d = D.load(key, "engine")
        res, lam = L.li2019(d)
        J = d.J
        F0, F1 = np.cumsum(d.q0), np.cumsum(d.q1)
        t = F0 - F1[:J + 1]
        if res.feasible and np.all(t >= -1e-12):
            lam_h = 1 - d.q1[J + 1] / d.q0[J]
            up_h = float(sum(min(t[y] / (1 - lam_h), d.q0[y]) for y in range(J + 1)))
            t2[key] = dict(lam_engine=lam, lam_hand=lam_h, lo_engine=res.lower, lo_hand=d.dim,
                           up_engine=res.upper, up_hand=up_h)
        else:
            t2[key] = dict(feasible=res.feasible, min_t=float(t.min()))
    out["li2019"] = t2
    # 3. m15_summary.csv
    out["m15_summary_csv_present"] = os.path.exists(os.path.join(C.BOUNDS, "data", "m15_summary.csv"))
    out["validate_py_present"] = os.path.exists(os.path.join(C.BOUNDS, "validate.py"))
    # 4. coding: no-coded list mirrored by hand; RIS16 + RIS16_yes DiM sum to 1
    t4 = {}
    raws = {x["key"]: x for x in json.load(open(C.LISTS))["lists"]}
    for key in [k for k, v in raws.items() if not v.get("affirmative", True)][:3]:
        r = raws[key]; d = D.load(key, "engine")
        n0 = np.array(r["n0"], float)[::-1]; n1 = np.array(r["n1"], float)[::-1]
        t4[key] = float(max(np.abs(d.q0 - n0 / n0.sum()).max(), np.abs(d.q1 - n1 / n1.sum()).max()))
    out["mirror_max_diff"] = t4
    a, b = D.load("RIS16", "engine"), D.load("RIS16_yes", "engine")
    out["RIS16_dim_plus_RIS16_yes_dim"] = a.dim + b.dim
    out["RIS16_raw_vs_yes_counts"] = dict(RIS16=raws["RIS16"]["n0"], RIS16_yes=raws["RIS16_yes"]["n0"])
    out["n_datasets"] = len(D.datasets())
    run.save("known_answer.json", out)
    print(run.stamp); print(json.dumps(out, indent=1, default=float))
