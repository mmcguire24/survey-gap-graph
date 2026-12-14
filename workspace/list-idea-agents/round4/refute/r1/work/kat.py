"""Known-answer tests for refuter r1 (round4)."""
import os, sys, json
import numpy as np
R4 = "/mnt/project-files/list-idea-agents/round4"
PIPE = R4 + "/sandbox/fields/list_experiments/pipeline"
sys.path.insert(0, PIPE); sys.path.insert(0, R4 + "/sandbox/bounds")
import listdata as D, listlp as L
from runstamp import Run
out = {}
with Run(__file__, data=[R4 + "/sandbox/bounds/data/lists.json"], seed=None, root=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")) as run:
    # 1. Blair-Imai type_ranges vs closed form on 3 lists
    bi = {}
    for k in ["AALL1", "Eady17", "HM09", "GLYNN13"]:
        d = D.load(k, "engine")
        tr = L.type_ranges(d, L.blair_imai())
        cf = L.blair_imai_shares(d)
        if tr is None:
            bi[k] = dict(refuted=True, min_cf=float(min(cf.values())))
            continue
        err = max(max(abs(tr[c][0] - cf[c]), abs(tr[c][1] - cf[c])) for c in cf)
        bi[k] = dict(max_abs_err=float(err), pass_=bool(err < 1e-7))
    out["blair_imai"] = bi
    # 2. Li 2019 vs hand formula on 2 lists (engine coordinates; NoDE, NoFC)
    li = {}
    for k in ["Coppock17", "GKN15", "AMJ14_1"]:
        d = D.load(k, "engine")
        res, lam = L.li2019(d)
        F0, F1 = np.cumsum(d.q0), np.cumsum(d.q1)
        t = F0 - F1[:d.J + 1]
        J = d.J
        lam_h = 1 - t[J] / d.q0[J]
        up_h = float(sum(min(t[y] / (1 - lam_h), d.q0[y]) for y in range(J + 1)))
        li[k] = dict(engine_lambda=lam, hand_lambda=float(lam_h), engine=[res.lower, res.upper] if res.feasible else None,
                     hand=[float(t.sum()), up_h], t_min=float(t.min()),
                     pass_=bool(res.feasible and abs(lam - lam_h) < 1e-6 and abs(res.lower - t.sum()) < 1e-6 and abs(res.upper - up_h) < 1e-6))
    out["li2019"] = li
    # 3. RIS16 / RIS16_yes DiM sum to 1
    a, b = D.load("RIS16", "engine"), D.load("RIS16_yes", "engine")
    out["ris16"] = dict(dim_no=a.dim, dim_yes=b.dim, sum=a.dim + b.dim, pass_=bool(abs(a.dim + b.dim - 1) < 1e-9))
    raw = D.load("RIS16", "raw")
    out["ris16_mirror_check"] = bool(np.allclose(a.q0, np.array(raw["n0"][::-1]) / sum(raw["n0"])))
    out["m15_summary_csv_present"] = os.path.exists(R4 + "/sandbox/bounds/data/m15_summary.csv")
    out["validate_py_present"] = os.path.exists(R4 + "/sandbox/bounds/validate.py")
    run.save("kat.json", out)
    print(json.dumps(out, indent=1, default=str))
