import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE)
import listdata as D
from runstamp import Run
sys.path.insert(0, os.path.join(D.ROOT, "bounds"))
import listlp as L

def li_hand(d):
    q0, q1 = d.q0, d.q1; J = d.J
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    T = np.array([F0[y] - F1[y] for y in range(J + 1)])               # truthful holders at y
    N = np.array([F1[y] - (F0[y-1] if y else 0) for y in range(J + 1)])  # non-holders + liars at y
    lam = N[J] / (N[J] + T[J])
    up = T.sum() + sum(min(N[y], T[y] * lam / (1 - lam)) for y in range(J + 1))
    return T.sum(), up, lam

out = {}
with Run(__file__, data=[os.path.join(D.ROOT, "bounds", "data", "lists.json")], root=os.path.join(HERE, "results")) as run:
    keys = D.datasets()
    bi = []
    for k in keys[:3]:
        d = D.load(k, "engine")
        tr = L.type_ranges(d, L.blair_imai()); cf = L.blair_imai_shares(d)
        err = max(max(abs(tr[s][0] - cf[s]), abs(tr[s][1] - cf[s])) for s in cf) if tr else None
        bi.append(dict(key=k, max_err=err, min_share=min(cf.values()), feasible=tr is not None))
    out["blair_imai"] = bi
    li = []
    cands = [k for k in keys if min(L.blair_imai_shares(D.load(k, "engine")).values()) >= 0][:2]
    for k in cands:
        d = D.load(k, "engine")
        res, lam = L.li2019(d)
        lo, up, lamh = li_hand(d)
        li.append(dict(key=k, engine=[res.lower, res.upper, lam], hand=[lo, up, lamh]))
    out["li2019"] = li
    a = D.load("RIS16", "engine"); b = D.load("RIS16_yes", "engine")
    raw = D.load("RIS16", "raw")
    out["coding"] = dict(dim_RIS16=a.dim, dim_RIS16_yes=b.dim, sum=a.dim + b.dim,
                         RIS16_affirmative=raw.get("affirmative", True),
                         mirror_ok=bool(np.allclose(a.q0, (np.array(raw["n0"])[::-1] / sum(raw["n0"])))) if not raw.get("affirmative", True) else None)
    run.save("kat.json", out)
print(json.dumps(out, indent=1, default=float))
