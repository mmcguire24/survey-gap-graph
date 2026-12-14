"""b4 / OT1 + OT2: transport-cost design-effect budgets on the 31 datasets (no liars, no false confessions).

1. Closed form vs LP: W1min and W1-budget bounds, mean-budget bounds (engine DesignEffectMean).
2. W1 vs mean budget at equal slack (both in items per respondent): equal iff V_dn = V_up = 0.
3. What a TV budget assumes about distance: at the same share of movers eps, bounds under TV(eps),
   TV(eps) + every mover moves at most k items (k = 1..J), and W1 <= eps; half-width ratios.
4. Exponent family c(k) = k^p, p in {0, 0.5, 1, 2}: bounds at budget b.
Budgets are set relative to each dataset's own minimum (b = min + slack), so every set is non-empty.
"""
import numpy as np, otlib as O

SLACKS = [0.01, 0.02, 0.05, 0.10]
import runstamp
with runstamp.Run(__file__, data=[O.LISTS], root=O.RESULTS) as run:
    rows, maxdiff = [], 0.0
    for key in O.D.datasets():
        d = O.D.load(key, coordinate="engine")
        s = O.pieces(d.q0, d.q1)
        tvmin = O.L.min_design_effect(d, O.NOMIS())
        lp_w1min = O.L.min_share(d, O.NOMIS(), lambda m: np.abs(m.y1 - m.y0).astype(float))
        maxdiff = max(maxdiff, abs(lp_w1min - s["W1min"]))
        row = dict(key=key, J=s["J"], DiM=s["DiM"], Vdn=s["Vdn"], Vup=s["Vup"], W1min=s["W1min"], W1min_lp=lp_w1min,
                   TVmin=tvmin, floor=s["floor"], ceil=s["ceil"], by_slack={})
        for sl in SLACKS:
            w = s["W1min"] + sl
            cf = O.w1_bounds(d.q0, d.q1, w)
            lp = O.lp_bounds(d, [O.TransportBudget(w + 1e-10, 1)])
            mn = O.lp_bounds(d, [O.L.DesignEffectMean(w)])
            mn_cf = O.mean_bounds(d.q0, d.q1, w)
            maxdiff = max(maxdiff, *(abs(a - b) for a, b in zip(cf, lp)), *(abs(a - b) for a, b in zip(mn, mn_cf)))
            # TV comparison at equal share of movers: eps = max(TVmin, W1min) + slack so all three are non-empty
            eps = max(tvmin, s["W1min"]) + sl
            tv = O.lp_bounds(d, [O.L.DesignEffectTV(eps)])
            disp = {k: O.lp_bounds(d, [O.L.DesignEffectTV(eps), O.MaxDisplacement(k)]) for k in range(1, s["J"] + 1)}
            w1e = O.w1_bounds(d.q0, d.q1, eps)
            # exponent family at budget eps (p = 0 is TV)
            fam = {p: O.lp_bounds(d, [O.TransportBudget(eps, p)]) for p in (0, 0.5, 1, 2)}
            row["by_slack"][sl] = dict(w=w, w1=cf, w1_lp=lp, mean=mn, eps=eps, tv=tv,
                                       tv_disp={k: v for k, v in disp.items()}, w1_at_eps=w1e, family=fam)
        rows.append(row)
    # summaries
    summ = dict(n_datasets=len(rows), max_abs_closed_vs_lp=maxdiff,
                n_W1min_zero=sum(r["W1min"] < 1e-12 for r in rows),
                n_Vup_pos=sum(r["Vup"] > 1e-12 for r in rows),
                n_W1min_gt_TVmin=sum(r["W1min"] > r["TVmin"] + 1e-9 for r in rows))
    for sl in SLACKS:
        same = sum(abs(r["by_slack"][sl]["w1"][0] - r["by_slack"][sl]["mean"][0]) < 1e-9 and
                   abs(r["by_slack"][sl]["w1"][1] - r["by_slack"][sl]["mean"][1]) < 1e-9 for r in rows)
        wid = lambda b: b[1] - b[0]
        ratio_tv = [wid(r["by_slack"][sl]["tv"]) / wid(r["by_slack"][sl]["w1_at_eps"]) for r in rows
                    if wid(r["by_slack"][sl]["w1_at_eps"]) > 1e-9]
        ratio_d1 = [wid(r["by_slack"][sl]["tv"]) / wid(r["by_slack"][sl]["tv_disp"][1]) for r in rows
                    if wid(r["by_slack"][sl]["tv_disp"][1]) > 1e-9]
        d1_eq_w1 = sum(abs(r["by_slack"][sl]["tv_disp"][1][0] - r["by_slack"][sl]["w1_at_eps"][0]) < 1e-7 and
                       abs(r["by_slack"][sl]["tv_disp"][1][1] - r["by_slack"][sl]["w1_at_eps"][1]) < 1e-7 for r in rows)
        p2_eq_w1 = sum(abs(r["by_slack"][sl]["family"][2][0] - r["by_slack"][sl]["family"][1][0]) < 1e-7 and
                       abs(r["by_slack"][sl]["family"][2][1] - r["by_slack"][sl]["family"][1][1]) < 1e-7 for r in rows)
        summ[f"slack_{sl}"] = dict(
            n_w1_equals_mean=same,
            n_mean_strictly_wider=sum(wid(r["by_slack"][sl]["mean"]) > wid(r["by_slack"][sl]["w1"]) + 1e-9 for r in rows),
            mean_width_mean=float(np.mean([wid(r["by_slack"][sl]["mean"]) for r in rows])),
            w1_width_mean=float(np.mean([wid(r["by_slack"][sl]["w1"]) for r in rows])),
            tv_over_w1_width_ratio=dict(median=float(np.median(ratio_tv)), min=float(np.min(ratio_tv)),
                                        max=float(np.max(ratio_tv)), n=len(ratio_tv)),
            tv_over_disp1_width_ratio=dict(median=float(np.median(ratio_d1)), min=float(np.min(ratio_d1)),
                                           max=float(np.max(ratio_d1)), n=len(ratio_d1)),
            n_disp1_equals_w1=d1_eq_w1, n_p2_equals_w1=p2_eq_w1,
            tv_width_mean=float(np.mean([wid(r["by_slack"][sl]["tv"]) for r in rows])),
            disp1_width_mean=float(np.mean([wid(r["by_slack"][sl]["tv_disp"][1]) for r in rows])),
            p05_width_mean=float(np.mean([wid(r["by_slack"][sl]["family"][0.5]) for r in rows])),
            p2_width_mean=float(np.mean([wid(r["by_slack"][sl]["family"][2]) for r in rows])))
    run.save("rows.json", rows)
    run.save("summary.json", summ)
    print(run.stamp)
    import json; print(json.dumps(summ, indent=1))
