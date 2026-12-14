"""A2-1 on real lists: plug-in eps_min vs valid lower confidence bounds, and placebo-split null rates."""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer, runstamp
import artefact_check as A

SEED = 7
REPS = 20          # placebo splits per dataset
B = 2000


def methods(n0, n1, rng, boot=True):
    q0, q1 = n0 / n0.sum(), n1 / n1.sum()
    out = dict(plugin=infer.eps_min_fast(q0, q1), ks_form=epsmin_closed(q0, q1),
               widen95=infer.widen(n0, n1, "eps_min", rng=rng),
               widen90=infer.widen(n0, n1, "eps_min", alpha=0.10, rng=rng),
               project95=infer.project(n0, n1, "eps_min", rng=rng),
               dkw95=infer.widen_dkw(n0, n1, "eps_min"))
    if boot:
        bs = [infer.eps_min_fast(rng.multinomial(n0.sum(), q0) / n0.sum(), rng.multinomial(n1.sum(), q1) / n1.sum())
              for _ in range(B)]
        out["boot_pct95"] = float(np.quantile(bs, 0.05))
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    keys = D.datasets()
    with runstamp.Run(__file__, data=[LISTS], seed=SEED, root=RESULTS) as run:
        rows = []
        for k in keys:
            n0, n1 = engine_counts(k)
            r = dict(key=k, n0=int(n0.sum()), n1=int(n1.sum()), J=len(n0) - 1, **methods(n0, n1, rng))
            rows.append(r)
        # placebo splits: control arm split at random; no sensitive item, so eps_min = 0 in the population
        plac = []
        for k in keys:
            for s in range(REPS):
                d = A.placebo_split(k, seed=1000 + s)
                n0 = np.round(d.q0 * 0 + np.asarray(d.n0, float)).astype(int)
                n1 = np.asarray(d.n1, int)
                m = methods(n0, n1, rng, boot=True if s < 5 else False)
                plac.append(dict(key=k, split=s, **m))
        def rate(f, rows_):
            v = [f(x) for x in rows_]
            v = [x for x in v if x is not None]
            return float(np.mean(v)), len(v)
        summ = dict(
            n_datasets=len(rows),
            plugin_gt0=int(sum(r["plugin"] > 1e-9 for r in rows)),
            plugin_gt02=int(sum(r["plugin"] > 0.02 for r in rows)),
            widen95_gt0=int(sum(r["widen95"] > 1e-9 for r in rows)),
            widen90_gt0=int(sum(r["widen90"] > 1e-9 for r in rows)),
            project95_gt0=int(sum(r["project95"] > 1e-9 for r in rows)),
            dkw95_gt0=int(sum(r["dkw95"] > 1e-9 for r in rows)),
            boot95_gt0=int(sum(r["boot_pct95"] > 1e-9 for r in rows)),
            ks_equals_exact=int(sum(abs(r["plugin"] - r["ks_form"]) < 1e-12 for r in rows)),
            placebo=dict(
                plugin_gt0=rate(lambda x: x["plugin"] > 1e-9, plac),
                plugin_gt02=rate(lambda x: x["plugin"] > 0.02, plac),
                widen95_gt0=rate(lambda x: x["widen95"] > 1e-9, plac),
                widen90_gt0=rate(lambda x: x["widen90"] > 1e-9, plac),
                project95_gt0=rate(lambda x: x["project95"] > 1e-9, plac),
                dkw95_gt0=rate(lambda x: x["dkw95"] > 1e-9, plac),
                boot95_gt0=rate(lambda x: (x["boot_pct95"] > 1e-9) if "boot_pct95" in x else None, plac),
                plugin_mean=rate(lambda x: x["plugin"], plac)))
        run.save("real_epsmin.json", dict(rows=rows, summary=summ, placebo_rows=plac))
        print(run.stamp)
        import json; print(json.dumps(summ, indent=1))
        for r in rows:
            print(r["key"], *(f"{r[m]:.4f}" for m in ("plugin", "widen95", "widen90", "project95", "dkw95", "boot_pct95")))
