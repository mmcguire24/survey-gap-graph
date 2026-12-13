# Run: python3 e1_error_no_rescue.py. 2026-12-13 printed: "lists refuting BI: 15  cases where error lowers eps_min: 0"; KCG97_1 eps_min 0.0169 -> 0.0194 at fixed uniform 0.05.
"""E1. Can nonstrategic error (top-biased, uniform) explain the rejections of 'no design effect'?
Proposition (convexity): if the error process is the same in both arms and its own report pair is list-consistent
(treated report = control report + 0 or 1), the smallest design-effect share needed by the data cannot fall when
error is allowed, and is at least eps_min(q) when the error share is fixed. Checked on the 32 lists.
"""
import json, numpy as np, xlp
out = {}
rows = []
for k in xlp.LISTS:
    d = xlp.data(k)
    r = {}
    base = dict(liar=None, nofc=True)
    r["eps_min_BI"] = xlp.min_of(d, xlp.moved, eps="free", **base)
    r["eps_min_top<=.10"] = xlp.min_of(d, xlp.moved, eps="free", top=0.10, **base)
    r["eps_min_unif<=.20"] = xlp.min_of(d, xlp.moved, eps="free", unif=0.20, **base)
    r["eps_min_both"] = xlp.min_of(d, xlp.moved, eps="free", top=0.10, unif=0.20, **base)
    r["eps_min_top=.03"] = xlp.min_of(d, xlp.moved, eps="free", top=("=", 0.03), **base)
    r["eps_min_unif=.05"] = xlp.min_of(d, xlp.moved, eps="free", unif=("=", 0.05), **base)
    r["eps_min_liarsfree_top<=.10"] = xlp.min_of(d, xlp.moved, eps="free", liar="free", nofc=False, top=0.10)
    r["eps_min_liarsfree"] = xlp.min_of(d, xlp.moved, eps="free", liar="free", nofc=False)
    # largest top-biased share the data allow (BI otherwise, at eps_min)
    m = xlp.build(d, eps=r["eps_min_BI"] + 1e-9, liar=None, nofc=True, top=1.0)
    amax, _ = m.solve(m.errshare("top"), maximize=True)
    m = xlp.build(d, eps=r["eps_min_BI"] + 1e-9, liar=None, nofc=True, unif=1.0)
    bmax, _ = m.solve(m.errshare("unif"), maximize=True)
    r["top_max"], r["unif_max"] = amax, bmax
    r = {kk: (np.inf if v is None else v) for kk, v in r.items()}
    out[k] = r
    rows.append(k)
print(f"{'list':12s} {'eps_BI':>7s} {'top<=.1':>7s} {'unif<=.2':>8s} {'both':>6s} {'top=.03':>7s} {'unif=.05':>8s} {'topmax':>6s} {'unifmax':>7s}")
viol = 0
for k in rows:
    r = out[k]
    print(f"{k:12s} {r['eps_min_BI']:7.4f} {r['eps_min_top<=.10']:7.4f} {r['eps_min_unif<=.20']:8.4f} {r['eps_min_both']:6.4f} "
          f"{r['eps_min_top=.03']:7.4f} {r['eps_min_unif=.05']:8.4f} {r['top_max']:6.3f} {r['unif_max']:7.3f}")
    for kk in ("eps_min_top<=.10", "eps_min_unif<=.20", "eps_min_both", "eps_min_top=.03", "eps_min_unif=.05"):
        if r[kk] < r["eps_min_BI"] - 1e-8:
            viol += 1
    if r["eps_min_liarsfree_top<=.10"] < r["eps_min_liarsfree"] - 1e-8:
        viol += 1
nrej = sum(out[k]["eps_min_BI"] > 1e-7 for k in rows)
print("lists refuting BI:", nrej, " cases where error lowers eps_min:", viol)
json.dump({k:{kk:(None if v==np.inf else v) for kk,v in r.items()} for k,r in out.items()}, open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "e1_results.json"), "w"), indent=1)
