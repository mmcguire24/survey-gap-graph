"""r4 / b4-OT1 headlines 2 and 3 with the r4 coupling LP (NoLiars + NoFalseConfessions built in).
(b) W1(w) vs mean-shift(eta = w) at w = W1min + slack; V_dn, V_up; inward shift = 2 V.
(c) at eps = max(TVmin, W1min) + slack: widths of TV(eps), TV(eps)+Disp(1), TV(eps)+Disp(2), W1(eps), W1(J eps),
    k^2 cost; on data and on placebo splits (artefact_check.placebo_split, seeds 200-202 as b4 used)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, common as C
import listdata as D, artefact_check as A, runstamp

wid = lambda b: None if b is None else b[1] - b[0]

def pieces(q0, q1):
    J = len(q0) - 1; F0, F1 = np.cumsum(q0), np.cumsum(q1)
    return float(np.clip(F1[:J] - F0[:J], 0, None).sum()), float(np.clip(F0[:J] - F1[1:J + 1], 0, None).sum())

def tv_block(q0, q1, sl):
    J = len(q0) - 1
    tvmin = C.coupling_lp(q0, q1, "tv", objective="mincost")
    w1min = C.coupling_lp(q0, q1, "w1", objective="mincost")
    eps = max(tvmin, w1min) + sl
    r = dict(eps=eps, tvmin=tvmin, w1min=w1min,
             tv=C.coupling_lp(q0, q1, "tv", budget=eps),
             d1=C.coupling_lp(q0, q1, "tv", budget=eps, maxdisp=1),
             d2=C.coupling_lp(q0, q1, "tv", budget=eps, maxdisp=2),
             w1=C.coupling_lp(q0, q1, "w1", budget=eps),
             w1J=C.coupling_lp(q0, q1, "w1", budget=J * eps),
             p2=C.coupling_lp(q0, q1, ("pow", 2), budget=eps))
    # W1 budget whose interval is as wide as TV(eps): bisection on w
    lo, hi = w1min, J * eps + 1
    target = wid(r["tv"])
    for _ in range(50):
        mid = (lo + hi) / 2
        if wid(C.coupling_lp(q0, q1, "w1", budget=mid)) < target - 1e-9:
            lo = mid
        else:
            hi = mid
    r["w1_equiv_budget"] = hi
    return r

with runstamp.Run(__file__, data=[C.LISTS], root=C.RESULTS) as run:
    rows = {}
    for key in D.datasets():
        d = D.load(key, "engine"); J = d.J
        vdn, vup = pieces(d.q0, d.q1)
        w1min = C.coupling_lp(d.q0, d.q1, "w1", objective="mincost")
        row = dict(J=J, Vdn=vdn, Vup=vup, W1min=w1min, mean={}, tv={})
        for sl in (0.01, 0.02, 0.05, 0.10):
            w = w1min + sl
            a = C.coupling_lp(d.q0, d.q1, "w1", budget=w); m = C.coupling_lp(d.q0, d.q1, "mean", budget=w)
            row["mean"][sl] = dict(w1=a, mean=m, equal=abs(a[0] - m[0]) < 1e-7 and abs(a[1] - m[1]) < 1e-7,
                                   lo_shift=a[0] - m[0], hi_shift=m[1] - a[1])
            row["tv"][sl] = tv_block(d.q0, d.q1, sl)
        rows[key] = row
        print(key, flush=True)
    summ = dict(n_W1min_zero=sum(r["W1min"] < 1e-9 for r in rows.values()),
                n_Vup_pos=sum(r["Vup"] > 1e-12 for r in rows.values()),
                n_Vdn_pos=sum(r["Vdn"] > 1e-12 for r in rows.values()))
    for sl in (0.01, 0.02, 0.05, 0.10):
        eq = [k for k, r in rows.items() if r["mean"][sl]["equal"]]
        # BI-consistent datasets: equality should be exact (proved); check
        bi_ok_not_equal = [k for k, r in rows.items() if r["W1min"] < 1e-9 and not r["mean"][sl]["equal"]]
        shift_err = max(max(abs(r["mean"][sl]["lo_shift"] - 2 * r["Vdn"]), abs(r["mean"][sl]["hi_shift"] - 2 * r["Vup"]))
                        for r in rows.values() if r["mean"][sl]["w1"][0] > (r["mean"][sl]["mean"][0] - 1e-12))
        t = {k: r["tv"][sl] for k, r in rows.items()}
        ratio_d1 = [wid(x["tv"]) / wid(x["d1"]) for x in t.values()]
        share_d2 = [wid(x["d2"]) / wid(x["tv"]) for x in t.values()]
        ratio_w1J = [wid(x["tv"]) / wid(x["w1J"]) for x in t.values()]
        equiv = [x["w1_equiv_budget"] / x["eps"] for x in t.values()]
        J = np.array([rows[k]["J"] for k in t])
        summ[f"slack_{sl}"] = dict(
            n_w1_equals_mean=len(eq), bi_consistent_but_not_equal=bi_ok_not_equal,
            mean_width_w1=float(np.mean([wid(r["mean"][sl]["w1"]) for r in rows.values()])),
            mean_width_mean=float(np.mean([wid(r["mean"][sl]["mean"]) for r in rows.values()])),
            n_d1_eq_w1=sum(abs(x["d1"][0] - x["w1"][0]) < 1e-7 and abs(x["d1"][1] - x["w1"][1]) < 1e-7 for x in t.values()),
            n_p2_eq_w1=sum(abs(x["p2"][0] - x["w1"][0]) < 1e-7 and abs(x["p2"][1] - x["w1"][1]) < 1e-7 for x in t.values()),
            ratio_tv_over_d1=dict(median=float(np.median(ratio_d1)), min=float(np.min(ratio_d1)), max=float(np.max(ratio_d1)),
                                  n_above_J=int(sum(np.array(ratio_d1) > J))),
            d2_width_over_tv=dict(median=float(np.median(share_d2)), min=float(np.min(share_d2))),
            ratio_tv_over_w1_at_J_eps=dict(median=float(np.median(ratio_w1J)), min=float(np.min(ratio_w1J)), max=float(np.max(ratio_w1J))),
            w1_budget_matching_tv_width_over_eps=dict(median=float(np.median(equiv)), min=float(np.min(equiv)), max=float(np.max(equiv))),
            n_W1min_gt_TVmin=sum(x["w1min"] > x["tvmin"] + 1e-9 for x in t.values()))
    plac = []
    for key in D.datasets():
        for r in range(3):
            p = A.placebo_split(key, seed=200 + r)
            x = tv_block(p.q0, p.q1, 0.05)
            plac.append(dict(key=key, rep=r, J=p.J, ratio=wid(x["tv"]) / wid(x["d1"]), d2_share=wid(x["d2"]) / wid(x["tv"])))
    pr = np.array([x["ratio"] for x in plac])
    summ["placebo_0.05"] = dict(n=len(plac), median=float(np.median(pr)), min=float(pr.min()), max=float(pr.max()),
                                n_above_J=int(sum(x["ratio"] > x["J"] for x in plac)),
                                d2_share_median=float(np.median([x["d2_share"] for x in plac])))
    run.save("rows.json", rows); run.save("placebo.json", plac); run.save("summary.json", summ)
    print(run.stamp); print(json.dumps(summ, indent=1))
