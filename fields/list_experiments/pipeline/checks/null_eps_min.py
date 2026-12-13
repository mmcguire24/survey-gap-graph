"""How often does sampling noise alone produce the observed eps_min (smallest design-effect share the engine
needs, bounds/listlp.py min_design_effect, no other assumptions)?

Null for each dataset: no design effect, no misreporting, trait independent of the control count. Control
counts are drawn from the list's own control distribution (engine coordinates); the trait from Bernoulli(p)
with p the difference in means clipped to [0, 1]; both arms keep the list's sample sizes. Population eps_min is
0 under this null, so the share of draws with eps_min >= the observed value is a parametric-bootstrap p-value
for 'the data need a design effect'. It is one null among many (a dependence between trait and control count
would change it), and it says nothing about the joint design-effect-and-liars question.

    python checks/null_eps_min.py [--reps 400]      # writes checks/results/<stamp>/null_eps_min.json
"""
import argparse, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.dirname(HERE)
sys.path.insert(0, PIPE)
import listdata as D  # noqa: E402
from runstamp import Run  # noqa: E402
sys.path.insert(0, os.path.join(D.ROOT, "bounds"))
import listlp as L  # noqa: E402


def one(key, reps, rng):
    d = D.load(key, "engine")
    obs = L.min_design_effect(d)
    n0, n1 = int(sum(D.load(key, "raw")["n0"])), int(sum(D.load(key, "raw")["n1"]))
    p = float(np.clip(d.dim, 0, 1))
    vals = []
    for _ in range(reps):
        a = rng.multinomial(n0, d.q0)
        y = np.repeat(np.arange(d.J + 1), rng.multinomial(n1, d.q0))
        t = y + (rng.random(n1) < p)
        b = np.bincount(t, minlength=d.J + 2)
        vals.append(L.min_design_effect(L.ListData(d.J, a.tolist(), b.tolist(), True)))
    vals = np.asarray(vals)
    return dict(key=key, J=d.J, n0=n0, n1=n1, eps_min=round(obs, 4), null_median=round(float(np.median(vals)), 4),
                null_q95=round(float(np.quantile(vals, .95)), 4), p_value=round(float((1 + (vals >= obs - 1e-12).sum()) / (1 + reps)), 4))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=400)
    ap.add_argument("--seed", type=int, default=20261213)
    a = ap.parse_args(argv)
    with Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=a.seed) as run:
        rng = np.random.default_rng(a.seed)
        rows = [one(k, a.reps, rng) for k in D.datasets()]
        pos = [r for r in rows if r["eps_min"] > 1e-6]
        sig = [r for r in pos if r["p_value"] < 0.05]
        summary = dict(datasets=len(rows), eps_min_positive=len(pos), p_below_005=len(sig), reps=a.reps,
                       not_distinguishable_from_noise=[r["key"] for r in pos if r["p_value"] >= 0.05])
        run.save("null_eps_min.json", dict(summary=summary, rows=rows))
        for r in rows:
            print(f"{r['key']:12s} eps_min {r['eps_min']:.4f}  null median {r['null_median']:.4f}  q95 {r['null_q95']:.4f}  p {r['p_value']:.3f}")
        print(summary)
        print("run", run.stamp)


if __name__ == "__main__":
    main()
