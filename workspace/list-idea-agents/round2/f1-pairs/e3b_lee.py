"""E3b. Import of Lee (2009) trimming bounds to list experiments with treated-arm breakoff, against the sharp LP.
Target: prevalence among always-responders (those who finish the treated list; under monotone breakoff everyone
finishes the control list), with breakoff share exactly r. Lee: trim the control count distribution by r/(1) from
the top (lower mean) and from the bottom (upper mean); DiM against the trimmed control mean. LP: the same target
with the list's type structure, at eps_min (design effect) and no liars, then with liars <= 0.1."""
import json, numpy as np, xlp

def trimmed_mean(q, frac, from_top):
    q = np.array(q, float); y = np.arange(len(q))
    keep = 1 - frac
    order = y if from_top else y[::-1]        # from_top: keep lowest values
    acc, tot = 0.0, 0.0
    for v in order:
        take = min(q[v], keep - acc)
        if take <= 0:
            break
        tot += take * v; acc += take
    return tot / keep

def lp_stayers(d, r, **kw):
    m = xlp.build(d, attr_exact=r, **kw)
    zs = m.vec(((m.z_t == 1) & (m.s == 1)).astype(float)) / (1 - r)
    lo, _ = m.solve(zs)
    if lo is None:
        return None
    hi, _ = m.solve(zs, maximize=True)
    return lo, hi

out = {}
for r in (0.02, 0.05, 0.10):
    rows = []
    for k in xlp.LISTS:
        d = xlp.data(k)
        e0 = xlp.min_of(d, xlp.moved, eps="free", liar=None, nofc=True)
        e = None if e0 < 1e-9 else e0 + 1e-9      # no design effect where the list allows it (Lee's own premise)
        m1 = np.arange(d.J + 2) @ d.q1
        lee = (m1 - trimmed_mean(d.q0, r, False), m1 - trimmed_mean(d.q0, r, True))
        lp = lp_stayers(d, r, eps=e, liar=None, nofc=True)
        lpl = lp_stayers(d, r, eps=e, liar=0.10, nofc=True)
        lph = lp_stayers(d, r, eps=e, liar=None, nofc=True, attr_holders=True)
        rows.append(dict(list=k, lee=lee, lp=lp, lp_liars10=lpl, lp_holders=lph, bi_consistent=e is None,
                         lee_contains_lp=bool(lp and lee[0] <= lp[0] + 1e-9 and lp[1] <= lee[1] + 1e-9)))
    rows_c = [x for x in rows if x["bi_consistent"]]
    wl = np.array([x["lee"][1] - x["lee"][0] for x in rows_c])
    wp = np.array([x["lp"][1] - x["lp"][0] if x["lp"] else np.nan for x in rows_c])
    wh = np.array([x["lp_holders"][1] - x["lp_holders"][0] if x["lp_holders"] else np.nan for x in rows_c])
    out[str(r)] = {"rows": rows, "median_lee_width": float(np.median(wl)), "median_lp_width": float(np.nanmedian(wp)),
                   "median_lp_holders_width": float(np.nanmedian(wh)),
                   "median_ratio_lp_over_lee": float(np.nanmedian(wp / wl)),
                   "lp_refuted": [x["list"] for x in rows if x["lp"] is None], "n_consistent": len(rows_c),
                   "lee_contains_lp_all_consistent": all(x["lee_contains_lp"] for x in rows_c),
                   "lee_lower_negative": [x["list"] for x in rows if x["lee"][0] < 0]}
    print(f"r={r}: median width Lee {np.median(wl):.3f}  LP {np.nanmedian(wp):.3f}  LP holders-only {np.nanmedian(wh):.3f}  ratio LP/Lee {np.nanmedian(wp / wl):.2f}  (17 BI-consistent lists) Lee contains LP: {out[str(r)]['lee_contains_lp_all_consistent']}  Lee lower<0: {len(out[str(r)]['lee_lower_negative'])}")
for x in out["0.05"]["rows"][:10]:
    f = lambda b: f"[{b[0]:.3f},{b[1]:.3f}]" if b else "refuted"
    print(f"  r=.05 {x['list']:11s} Lee {f(x['lee'])} LP {f(x['lp'])} LP+liars {f(x['lp_liars10'])} LP holders {f(x['lp_holders'])}")
json.dump(out, open("e3b_results.json", "w"), indent=1, default=float)
