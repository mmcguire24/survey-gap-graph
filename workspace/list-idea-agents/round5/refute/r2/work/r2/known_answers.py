"""Refuter r2 known-answer tests (real scipy, no shim)."""
import sys, os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(HERE)
PIPE = os.path.join(WORK, "sandbox/fields/list_experiments/pipeline")
sys.path.insert(0, PIPE); sys.path.insert(0, os.path.join(WORK, "sandbox/bounds"))
import scipy, listdata as D, listlp as L
from runstamp import Run

ROOT = os.path.join(WORK, "r2", "results")
with Run(__file__, data=[os.path.join(WORK, "sandbox/bounds/data/lists.json")], root=ROOT) as run:
    out = {"scipy": scipy.__version__, "linprog_module": L.linprog.__module__}
    # 1 Blair-Imai: type_ranges(blair_imai) == blair_imai_shares on every dataset with nonnegative shares
    bi = []
    for k in D.datasets():
        d = D.load(k, "engine")
        s = L.blair_imai_shares(d)
        tr = L.type_ranges(d, L.blair_imai())
        neg = min(s.values()) < -1e-12
        if tr is None:
            bi.append(dict(key=k, refuted=True, neg_share=neg)); continue
        err = max(max(abs(tr[c][0] - s[c]), abs(tr[c][1] - s[c])) for c in s)
        bi.append(dict(key=k, refuted=False, neg_share=neg, max_err=err))
    ok_bi = all((r["refuted"] == r["neg_share"]) and (r["refuted"] or r["max_err"] < 1e-7) for r in bi)
    out["blair_imai"] = dict(pass_=ok_bi, n=len(bi), rows=bi)
    # 2 coding: RIS16 vs RIS16_yes raw DiMs sum to 1; engine load of 'no' list = hand mirror
    def dim_raw(r):
        n0 = np.array(r["n0"], float); n1 = np.array(r["n1"], float)
        return float(np.arange(len(n1)) @ n1 / n1.sum() - np.arange(len(n0)) @ n0 / n0.sum())
    a, b = D.load("RIS16", "raw"), D.load("RIS16_yes", "raw")
    s = D.load("RIS16", "engine").dim + D.load("RIS16_yes", "engine").dim   # engine (target) coordinates
    e = D.load("RIS16", "engine") if not a.get("affirmative", True) else D.load("RIS16_yes", "engine")
    rawno = a if not a.get("affirmative", True) else b
    hm0 = np.array(rawno["n0"], float)[::-1]; hm1 = np.array(rawno["n1"], float)[::-1]
    mirr_ok = np.allclose(e.q0, hm0 / hm0.sum()) and np.allclose(e.q1, hm1 / hm1.sum())
    out["coding"] = dict(RIS16_aff=a.get("affirmative", True), RIS16_yes_aff=b.get("affirmative", True),
                         dim_raw_RIS16=dim_raw(a), dim_raw_RIS16_yes=dim_raw(b), dim_engine_RIS16=D.load("RIS16", "engine").dim, dim_engine_RIS16_yes=D.load("RIS16_yes", "engine").dim, sum_engine=s, mirror_ok=bool(mirr_ok),
                         pass_=bool(abs(s - 1) < 1e-9 and mirr_ok))
    # 3 Li 2019 by hand formula (no bounds/validate.py, no m15_summary.csv in sandbox)
    li = []
    for k in D.datasets():
        d = D.load(k, "engine")
        F0, F1 = np.cumsum(d.q0), np.cumsum(d.q1)
        h = np.array([F0[y] - F1[y] for y in range(d.J + 1)])
        nh = np.array([d.q0[y] - h[y] for y in range(d.J + 1)])
        if h.min() < -1e-12 or nh.min() < -1e-12:
            res, lam = L.li2019(d)
            li.append(dict(key=k, hand="infeasible", engine_feasible=None if res is None else res.feasible)); continue
        lam_h = 1 - d.q1[d.J + 1] / d.q0[d.J]
        dim = d.dim
        up = dim + sum(min(lam_h / (1 - lam_h) * h[y] if lam_h < 1 else np.inf, d.q0[y] - h[y]) for y in range(d.J + 1))
        res, lam = L.li2019(d)
        li.append(dict(key=k, lam_hand=lam_h, lam_engine=lam, lo_hand=dim, hi_hand=up,
                       lo=res.lower, hi=res.upper,
                       err=max(abs(lam - lam_h), abs(res.lower - dim), abs(res.upper - up))))
    ok_li = all(r.get("err", 0) < 1e-6 for r in li if "err" in r) and all(r.get("engine_feasible") in (False, None) for r in li if "hand" in r)
    out["li2019"] = dict(pass_=ok_li, n=len(li), rows=li)
    out["all_pass"] = bool(ok_bi and out["coding"]["pass_"] and ok_li)
    run.save("known_answers.json", out)
    print(json.dumps({k: (v["pass_"] if isinstance(v, dict) and "pass_" in v else v) for k, v in out.items()}, indent=1))
    print([ (r["key"], round(r["err"],9)) for r in li if "err" in r][:40])
    print([r for r in li if "hand" in r])
