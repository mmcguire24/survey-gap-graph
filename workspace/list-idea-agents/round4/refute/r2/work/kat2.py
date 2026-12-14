"""Known-answer tests on lists where the Blair-Imai model is feasible (all identified shares >= 0)."""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
import listdata as D, listlp as L
from runstamp import Run
out = {}
with Run(__file__, data=[LISTS], seed=0, root=RES) as run:
    feas = []
    for k in D.datasets():
        d = D.load(k, "engine")
        if min(L.blair_imai_shares(d).values()) >= 0:
            feas.append(k)
    out["bi_feasible_datasets"] = feas
    bi = {}
    for k in feas[:3]:
        d = D.load(k, "engine")
        tr = L.type_ranges(d, L.blair_imai()); cf = L.blair_imai_shares(d)
        err = max(max(abs(tr[c][0] - cf[c]), abs(tr[c][1] - cf[c])) for c in cf)
        bi[k] = dict(max_abs_err=float(err), pass_=bool(err < 1e-6))
    out["blair_imai_shares"] = bi
    li = {}
    done = 0
    for k in feas:
        d = D.load(k, "engine")
        res, lam = L.li2019(d)
        if lam is None: continue
        q0, q1, J = d.q0, d.q1, d.J
        # hand: top stratum y1=J; truthful top holders observed = q1[J+1]; liars there at most q0[J]-q1[J+1]
        # (all top-stratum non-holders replaced by liars) but also bounded by BI-feasibility elsewhere -> hand lambda is an upper bound
        lam_hand = 1 - q1[J + 1] / q0[J]
        li[k] = dict(engine_lambda=float(lam), hand_lambda_upper=float(lam_hand), engine=[res.lower, res.upper],
                     hand_lower=float(d.dim), lower_match=bool(abs(res.lower - d.dim) < 1e-6),
                     upper_le_dim_over_1mlam=bool(res.upper <= d.dim / (1 - lam) + 1e-6))
        done += 1
        if done == 2: break
    out["li2019"] = li
    run.save("kat2.json", out)
print(json.dumps(out, indent=1))
