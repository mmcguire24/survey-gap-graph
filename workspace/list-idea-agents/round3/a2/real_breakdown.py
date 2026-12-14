"""A2-2 on real lists: plug-in breakdown and robust bounds (NoLiars, NoFalseConfessions, DesignEffectTV) vs
band-widening confidence bounds, finite-sample DKW bounds, bootstrap percentile and Imbens-Manski."""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer, runstamp

SEED = 11
B = 500
CLAIMS = (0.05, 0.10)
EPSS = (0.02, 0.05)
INF = float("inf")


def f(x):
    return INF if x is None else float(x)


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    BI = [L.NoLiars(), L.NoFalseConfessions()]
    with runstamp.Run(__file__, data=[LISTS], seed=SEED, root=RESULTS) as run:
        rows = []
        for k in D.datasets():
            n0, n1 = engine_counts(k)
            d = D.load(k, "engine")
            N0, N1 = int(n0.sum()), int(n1.sum())
            r = dict(key=k, n0=N0, n1=N1, dim=d.dim, eps_min=infer.plug_reduced(n0, n1, "eps_min"))
            # engine cross-check of the plug-in numbers
            for c in CLAIMS:
                e = L.breakdown_design_effect(d, BI, c)
                p = infer.plug_reduced(n0, n1, "breakdown", c=c)
                assert (e is None) == (p is None) and (e is None or abs(e - p) < 1e-8)
            bt = []
            for _ in range(B):
                c0 = rng.multinomial(N0, n0 / N0); c1 = rng.multinomial(N1, n1 / N1)
                bt.append(dict(**{f"b{c}": f(infer.plug_reduced(c0, c1, "breakdown", c=c)) for c in CLAIMS},
                               **{f"bn{e}": infer.plug_reduced(c0, c1, "bounds", eps=e) for e in EPSS}))
            for c in CLAIMS:
                r[f"b{c}_plugin"] = f(infer.plug_reduced(n0, n1, "breakdown", c=c))
                r[f"b{c}_widen"] = f(infer.widen(n0, n1, "breakdown", c=c, rng=rng))
                r[f"b{c}_dkw"] = f(infer.widen_dkw(n0, n1, "breakdown", c=c))
                bb = np.array([min(x[f"b{c}"], 9.0) for x in bt])     # inf -> 9 so the quantile is defined
                q = float(np.quantile(bb, 0.05)); r[f"b{c}_boot"] = INF if q >= 9.0 else q
            for e in EPSS:
                pb = infer.plug_reduced(n0, n1, "bounds", eps=e)
                r[f"L{e}_plugin"], r[f"U{e}_plugin"] = (None, None) if pb is None else pb
                w = infer.widen(n0, n1, "bounds", eps=e, rng=rng)
                r[f"L{e}_widen"], r[f"U{e}_widen"] = (None, None) if w is None else w
                w = infer.widen_dkw(n0, n1, "bounds", eps=e)
                r[f"L{e}_dkw"], r[f"U{e}_dkw"] = (None, None) if w is None else w
                ok = [x[f"bn{e}"] for x in bt if x[f"bn{e}"] is not None]
                r[f"bn{e}_boot_empty"] = 1 - len(ok) / B
                if pb is not None and len(ok) > 2:
                    lo, hi = np.array([o[0] for o in ok]), np.array([o[1] for o in ok])
                    r[f"L{e}_im"], r[f"U{e}_im"] = pb[0] - 1.645 * lo.std(), pb[1] + 1.645 * hi.std()
                    r[f"L{e}_boot"], r[f"U{e}_boot"] = float(np.quantile(lo, .025)), float(np.quantile(hi, .975))
            rows.append(r)
        summ = {}
        for c in CLAIMS:
            # claims made at the plug-in: pi > c holds at the plug-in eps_min (b-hat > eps_min-hat)
            made = [r for r in rows if r[f"b{c}_plugin"] > r["eps_min"] + 1e-9]
            summ[f"claim{c}"] = dict(
                n_claims=len(made),
                plugin_b_gt_002=int(sum(r[f"b{c}_plugin"] > 0.02 for r in made)),
                widen_b_gt_002=int(sum(r[f"b{c}_widen"] > 0.02 for r in made)),
                dkw_b_gt_002=int(sum(r[f"b{c}_dkw"] > 0.02 for r in made)),
                boot_b_gt_002=int(sum(r[f"b{c}_boot"] > 0.02 for r in made)),
                plugin_b_gt_005=int(sum(r[f"b{c}_plugin"] > 0.05 for r in made)),
                widen_b_gt_005=int(sum(r[f"b{c}_widen"] > 0.05 for r in made)),
                widen_b_gt_0=int(sum(r[f"b{c}_widen"] > 1e-9 for r in made)),
                median_plugin_finite=float(np.median([min(r[f"b{c}_plugin"], 1.0) for r in made])) if made else None,
                median_widen=float(np.median([min(r[f"b{c}_widen"], 1.0) for r in made])) if made else None,
                median_drop=float(np.median([min(r[f"b{c}_plugin"], 1.0) - min(r[f"b{c}_widen"], 1.0) for r in made])) if made else None)
        for e in EPSS:
            ok = [r for r in rows if r[f"L{e}_plugin"] is not None]
            summ[f"bounds{e}"] = dict(
                plugin_empty=int(sum(r[f"L{e}_plugin"] is None for r in rows)),
                widen_empty=int(sum(r[f"L{e}_widen"] is None for r in rows)),
                median_plugin_width=float(np.median([r[f"U{e}_plugin"] - r[f"L{e}_plugin"] for r in ok])),
                median_widen_width=float(np.median([r[f"U{e}_widen"] - r[f"L{e}_widen"] for r in ok if r[f"L{e}_widen"] is not None])),
                median_im_width=float(np.median([r[f"U{e}_im"] - r[f"L{e}_im"] for r in ok if f"L{e}_im" in r])),
                median_widen_width_clipped=float(np.median([min(r[f"U{e}_widen"], 1) - max(r[f"L{e}_widen"], 0) for r in ok if r[f"L{e}_widen"] is not None])),
                median_im_width_clipped=float(np.median([min(r[f"U{e}_im"], 1) - max(r[f"L{e}_im"], 0) for r in ok if f"L{e}_im" in r])),
                median_dkw_width=float(np.median([r[f"U{e}_dkw"] - r[f"L{e}_dkw"] for r in ok if r[f"L{e}_dkw"] is not None])),
                plugin_L_gt_010=int(sum(r[f"L{e}_plugin"] > 0.10 for r in ok)),
                widen_L_gt_010=int(sum((r[f"L{e}_widen"] or 0) > 0.10 for r in ok)),
                im_L_gt_010=int(sum(r.get(f"L{e}_im", 0) > 0.10 for r in ok)))
        run.save("real_breakdown.json", dict(rows=rows, summary=summ))
        import json
        print(run.stamp); print(json.dumps(summ, indent=1))
        for r in rows:
            print(r["key"], "dim %.3f epsmin %.3f" % (r["dim"], r["eps_min"]),
                  " b.10 plug %.3f widen %.3f dkw %.3f boot %.3f" % (min(r["b0.1_plugin"], 9), min(r["b0.1_widen"], 9), min(r["b0.1_dkw"], 9), min(r["b0.1_boot"], 9)),
                  " L/U.05 plug", None if r["L0.05_plugin"] is None else "%.3f-%.3f" % (r["L0.05_plugin"], r["U0.05_plugin"]),
                  "widen", None if r["L0.05_widen"] is None else "%.3f-%.3f" % (r["L0.05_widen"], r["U0.05_widen"]))
