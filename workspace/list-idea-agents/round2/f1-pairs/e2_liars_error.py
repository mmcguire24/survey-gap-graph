"""E2. Joint sharp bounds with liars and nonstrategic error (top-biased, uniform), at each list's eps_min (the
smallest design effect that makes no-liars/no-false-confessions fit; 0 for 17 lists), on the 32 lists.
Error respondents' trait is either free ('free') or independent of their error ('indep', grid over exact shares)."""
import json, numpy as np, xlp

def W(b):
    return None if b is None else b[1] - b[0]

cfg = {
    "B0 BI at eps_min": dict(),
    "L liars<=.10": dict(liar=0.10),
    "T top<=.03 free": dict(top=0.03),
    "U unif<=.05 free": dict(unif=0.05),
    "LT liars<=.10 + top<=.03": dict(liar=0.10, top=0.03),
    "LU liars<=.10 + unif<=.05": dict(liar=0.10, unif=0.05),
    "C ceiling liars (uncapped)": "ceil",
    "CT ceiling liars + top<=.03": "ceil_top",
}
out = {}
for k in xlp.LISTS:
    d = xlp.data(k)
    e = xlp.min_of(d, xlp.moved, eps="free", liar=None, nofc=True) + 1e-9
    r = {"eps": e}
    for name, kw in cfg.items():
        if kw == "ceil":
            b = xlp.bounds(d, eps=e, liar=("at", [d.J]))
        elif kw == "ceil_top":
            b = xlp.bounds(d, eps=e, liar=("at", [d.J]), top=0.03)
        else:
            b = xlp.bounds(d, eps=e, **({"liar": None} | kw))
        r[name] = b
    r["Ti top<=.03 indep"] = xlp.bounds_indep_grid(d, ("top",), 0.03, 7, eps=e, liar=None)
    r["LTi liars<=.10 + top<=.03 indep"] = xlp.bounds_indep_grid(d, ("top",), 0.03, 7, eps=e, liar=0.10)
    out[k] = r

names = list(cfg) + ["Ti top<=.03 indep", "LTi liars<=.10 + top<=.03 indep"]
print(f"{'list':11s} " + " ".join(f"{n.split()[0]:>13s}" for n in names))
for k, r in out.items():
    print(f"{k:11s} " + " ".join(f"{r[n][0]:6.3f},{r[n][1]:6.3f}" if r[n] else f"{'refuted':>13s}" for n in names))

def med(f):
    v = [f(r) for r in out.values()]
    v = [x for x in v if x is not None]
    return float(np.median(v)), float(np.mean(v)), len(v)
summ = {}
b0 = "B0 BI at eps_min"
for n in names[1:]:
    summ[n] = {"median_width_increase": med(lambda r: W(r[n]) - W(r[b0]) if r[n] and r[b0] else None)[0],
               "median_lower_drop": med(lambda r: r[b0][0] - r[n][0] if r[n] else None)[0],
               "median_upper_rise": med(lambda r: r[n][1] - r[b0][1] if r[n] else None)[0]}
# interaction: joint widening vs sum of separate widenings
inter = [ (W(r["LT liars<=.10 + top<=.03"]) - W(r[b0])) - ((W(r["L liars<=.10"]) - W(r[b0])) + (W(r["T top<=.03 free"]) - W(r[b0]))) for r in out.values()]
summ["interaction_LT_minus_sum"] = {"median": float(np.median(inter)), "min": float(np.min(inter)), "max": float(np.max(inter))}
interi = [ (W(r["LTi liars<=.10 + top<=.03 indep"]) - W(r[b0])) - ((W(r["L liars<=.10"]) - W(r[b0])) + (W(r["Ti top<=.03 indep"]) - W(r[b0]))) for r in out.values()]
summ["interaction_LTi_minus_sum"] = {"median": float(np.median(interi)), "min": float(np.min(interi)), "max": float(np.max(interi))}
# ceiling liars: how much does top error change the ceiling-liar set
ct = [(W(r["CT ceiling liars + top<=.03"]) - W(r["C ceiling liars (uncapped)"])) for r in out.values()]
summ["ceiling_top_extra_width"] = {"median": float(np.median(ct)), "max": float(np.max(ct))}
# lower bound at zero: lists whose lower bound is > 0.02 under B0 but <= 0.02 under T free
summ["lists_lower_bound_to_near_zero_under_top3"] = [k for k, r in out.items() if r[b0][0] > 0.02 and r["T top<=.03 free"][0] <= 0.02]
summ["lists_lower_bound_to_near_zero_under_top3_indep"] = [k for k, r in out.items() if r[b0][0] > 0.02 and r["Ti top<=.03 indep"][0] <= 0.02]
print(json.dumps(summ, indent=1))
json.dump({"per_list": out, "summary": summ}, open("e2_results.json", "w"), indent=1)
