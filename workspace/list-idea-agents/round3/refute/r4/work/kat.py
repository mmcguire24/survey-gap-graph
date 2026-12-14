import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np, json
with Run(__file__, data=[LISTS], seed=0, root=OUT) as run:
    out = {}
    keys = D.datasets()
    print(len(keys), keys)
    # 1 BI shares
    bi = []
    for k in keys:
        d = D.load(k, "engine")
        tr = L.type_ranges(d, L.blair_imai())
        sh = L.blair_imai_shares(d)
        if tr is None:
            bi.append((k, "infeasible", min(sh.values())))
            continue
        diff = max(max(abs(tr[c][0]-sh[c]), abs(tr[c][1]-sh[c])) for c in sh)
        bi.append((k, diff, min(sh.values())))
    out["bi"] = bi
    for r in bi: print("BI", r)
    # 2 li2019 vs hand
    li = []
    for k in keys:
        d = D.load(k, "engine")
        if not L.bounds(d, L.blair_imai()).feasible: continue
        res, lam = L.li2019(d)
        J = d.J
        lam_hand = 1 - d.q1[J+1]/d.q0[J]
        up_hand = d.dim/(1-lam_hand)
        li.append(dict(key=k, lam=lam, lam_hand=lam_hand, lo=res.lower, dim=d.dim, up=res.upper, up_hand=up_hand))
    out["li"] = li
    for r in li: print("LI", r)
    # 3 RIS16 codings
    a = D.load("RIS16", "engine"); b = D.load("RIS16_yes", "engine")
    ra = D.load("RIS16", "raw"); rb = D.load("RIS16_yes", "raw")
    out["ris"] = dict(dim_ris16=a.dim, dim_yes=b.dim, sum=a.dim+b.dim, aff=(ra.get("affirmative",True), rb.get("affirmative",True)),
                      raw_n0=(ra["n0"], rb["n0"]), raw_n1=(ra["n1"], rb["n1"]))
    # hand mirror
    n0, n1 = np.array(ra["n0"], float), np.array(ra["n1"], float)
    if not ra.get("affirmative", True):
        out["ris"]["mirror_ok"] = bool(np.allclose(a.q0, n0[::-1]/n0.sum()) and np.allclose(a.q1, n1[::-1]/n1.sum()))
    print(out["ris"])
    run.save("kat.json", out)
