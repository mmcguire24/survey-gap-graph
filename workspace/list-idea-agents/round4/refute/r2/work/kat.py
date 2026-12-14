"""Known-answer tests (refuter brief) + check of b2's ict.test port against published Blair-Imai 2012 values."""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
import listdata as D, listlp as L
import b2lib as B
from runstamp import Run

out = {}
with Run(__file__, data=[LISTS], seed=0, root=RES) as run:
    # 1. Blair-Imai shares on 3 lists
    bi = {}
    for k in ["KCG97_1", "RIS16", "AMJ14_1"]:
        d = D.load(k, "engine")
        tr = L.type_ranges(d, L.blair_imai())
        cf = L.blair_imai_shares(d)
        if tr is None:
            # BI refuted at population level (negative cell): compare only the closed form sign
            bi[k] = dict(lp="infeasible (data violate BI inequalities)", closed_form_min=float(min(cf.values())))
            continue
        err = max(max(abs(tr[c][0] - cf[c]), abs(tr[c][1] - cf[c])) for c in cf)
        bi[k] = dict(max_abs_err=float(err), pass_=bool(err < 1e-6))
    out["blair_imai_shares"] = bi
    # 2. Li 2019 vs hand formula
    li = {}
    for k in ["KCG97_1", "GLYNN13"]:
        d = D.load(k, "engine")
        res, lam = L.li2019(d)
        q0, q1, J = d.q0, d.q1, d.J
        lam_hand = 1 - q1[J + 1] / q0[J]
        dim = d.dim
        li[k] = dict(engine_lambda=lam, hand_lambda=float(lam_hand),
                     engine=[res.lower, res.upper] if res.feasible else None,
                     hand_lower_dim=float(dim), hand_upper_dim_over_1mlam=float(dim / (1 - lam_hand)))
    out["li2019"] = li
    # 3. coding: RIS16 vs RIS16_yes, and engine vs hand-mirrored
    r_no = D.load("RIS16", "engine"); r_yes = D.load("RIS16_yes", "engine")
    raw = D.load("RIS16", "raw")
    J = raw["J"]
    hm0 = np.array(raw["n0"])[::-1]; hm1 = np.array(raw["n1"])[::-1]
    out["coding"] = dict(dim_RIS16=r_no.dim, dim_RIS16_yes=r_yes.dim, sum=r_no.dim + r_yes.dim,
                         engine_matches_hand_mirror=bool(np.allclose(r_no.q0, hm0 / hm0.sum()) and np.allclose(r_no.q1, hm1 / hm1.sum())),
                         b2_counts_match=bool(np.array_equal(B.counts("RIS16")[0], hm0) and np.array_equal(B.counts("RIS16")[1], hm1)))
    out["m15_summary_csv_present"] = os.path.exists(os.path.join(R4, "sandbox/bounds/data/m15_summary.csv"))
    out["validate_py_present"] = os.path.exists(os.path.join(R4, "sandbox/bounds/validate.py"))
    # 4. ict.test port vs published (Blair & Imai 2012: KCG97 'Bonferroni-corrected' ~0.044? RIS16 0.003)
    ict = {}
    for k in ["KCG97_1", "KCG97_2", "RIS16", "RIS16_yes"]:
        n0, n1, J = B.counts(k)
        r = B.bi_ict_test(n0, n1)
        ict[k] = dict(bonferroni=r["bonferroni"], p_y1=r["p_y1"], p_y0=r["p_y0"], pi_y1=r["pi_y1"], pi_y0=r["pi_y0"])
    out["ict_port"] = ict
    run.save("kat.json", out)
print(json.dumps(out, indent=1, default=str))
