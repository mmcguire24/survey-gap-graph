"""Idea B1-SHAPE: two shape tests of control-item models that need only the control arm.

(1) Binomial moment cone. Every model in which the control count is Binomial(J, p) given some respondent
    characteristics (Imai 2011 binomial / binomial-logistic ML with any covariates, beta-binomial ML, any
    exchangeable-items model) makes the population control count a mixture of Binomial(J, p): a point of the
    convex hull of the binomial curve (Hausdorff moment cone). Test: LR of the multinomial against the MLE over
    mixtures of K = 3 binomials, parametric-bootstrap p-value from the fitted mixture.
(2) Poisson-binomial (real-rooted) set. Population-level independence of the J control items (no mixing):
    LR against the Poisson-binomial MLE, parametric-bootstrap p-value. Run on treated arms too (J + 1 items).
Also the variance ratio Var(Y)/[mu(1 - mu/J)]: below 1 already rules out (1).
Plus a null-rate check: the same tests (B = 49) on one data set drawn from each arm's fitted null.
Control arms are the distinct control_arm_id among listdata.datasets() (28 of 31 datasets).
"""
import os, sys, json
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "..", "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE); sys.path.insert(0, HERE)
import listdata as D  # noqa
from runstamp import Run  # noqa
import shapes as S  # noqa

ROOT = os.path.abspath(os.path.join(HERE, "..", "results"))
LISTS = os.path.join(PIPE, "..", "..", "..", "bounds", "data", "lists.json")
B = 99


def fit(kind, n, fast=False):
    if kind == "cone":
        _, q = S.binmix_mle(n, starts=4 if fast else 20)
    else:
        _, q = S.pb_mle(n, starts=6 if fast else 40)
    return q


def boot_p(args):
    kind, n, seed, Bn = args
    n = np.asarray(n, int); N = n.sum()
    q = fit(kind, n); lr = max(S.lr_stat(n, q), 0.0)
    if lr < 1e-6:
        return dict(lr=0.0, p=1.0, B=0, qfit=q.tolist())
    rng = np.random.default_rng(seed)
    q = np.clip(q, 0, None); q /= q.sum()
    lrs = []
    for b in range(Bn):
        x = rng.multinomial(N, q)
        lrs.append(max(S.lr_stat(x, fit(kind, x, fast=True)), 0.0))
    return dict(lr=lr, p=(1 + sum(l >= lr - 1e-9 for l in lrs)) / (Bn + 1), B=Bn, qfit=q.tolist())


def vratio(n, rng, Bn=2000):
    n = np.asarray(n, float); J = len(n) - 1; N = n.sum(); y = np.arange(J + 1)
    def vr(q):
        mu = (y * q).sum(); v = (y * y * q).sum() - mu ** 2
        return v / (mu * (1 - mu / J))
    q = n / N
    bs = [vr(rng.multinomial(int(N), q) / N) for _ in range(Bn)]
    return dict(ratio=vr(q), ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))])


def main():
    with Run(__file__, data=[LISTS], seed=7, root=ROOT) as run:
        rng = np.random.default_rng(7)
        arms, seen = [], set()
        for k in D.datasets():
            raw = D.load(k, coordinate="raw")
            if raw["meta"]["control_arm_id"] in seen:
                continue
            seen.add(raw["meta"]["control_arm_id"]); arms.append((k, raw))
        jobs = []
        for i, (k, raw) in enumerate(arms):
            jobs.append(("cone", raw["n0"], 100 + i, B))
            jobs.append(("pb", raw["n0"], 200 + i, B))
        treated = []
        for i, k in enumerate(D.datasets()):
            raw = D.load(k, coordinate="raw")
            treated.append(k); jobs.append(("pb", raw["n1"], 300 + i, 49))
        with Pool(4) as pool:
            out = pool.map(boot_p, jobs, chunksize=1)
        res = []
        for i, (k, raw) in enumerate(arms):
            res.append(dict(key=k, control_arm_id=raw["meta"]["control_arm_id"], J=raw["J"], n=int(sum(raw["n0"])),
                            cone=out[2 * i], pb=out[2 * i + 1], var_ratio=vratio(raw["n0"], rng)))
        tres = [dict(key=k, pb=out[2 * len(arms) + j]) for j, k in enumerate(treated)]
        run.save("control_arm_tests.json", res)
        run.save("treated_arm_pb_tests.json", tres)

        # null-rate check: one data set drawn from each arm's fitted null, same test, B = 49
        njobs, meta = [], []
        for i, r in enumerate(res):
            for kind in ("cone", "pb"):
                q = np.array(r[kind]["qfit"]); q /= q.sum()
                for d in range(1):
                    x = rng.multinomial(r["n"], q)
                    njobs.append((kind, x.tolist(), 1000 + 10 * i + d, 49)); meta.append((r["key"], kind))
        with Pool(4) as pool:
            nout = pool.map(boot_p, njobs, chunksize=1)
        nulls = [dict(key=m[0], kind=m[1], p=o["p"], lr=o["lr"]) for m, o in zip(meta, nout)]
        run.save("null_rate.json", nulls)

        def holm(ps, a=0.05):
            order = np.argsort(ps); m = len(ps); rej = np.zeros(m, bool)
            for j, i in enumerate(order):
                if ps[i] <= a / (m - j):
                    rej[i] = True
                else:
                    break
            return rej
        pc = np.array([r["cone"]["p"] for r in res]); pp = np.array([r["pb"]["p"] for r in res])
        pt = np.array([r["pb"]["p"] for r in tres])
        summ = dict(
            n_control_arms=len(res), n_datasets=len(D.datasets()),
            cone_reject_05=[r["key"] for r, p in zip(res, pc) if p <= .05],
            cone_reject_holm=[r["key"] for r, h in zip(res, holm(pc)) if h],
            pb_reject_05=[r["key"] for r, p in zip(res, pp) if p <= .05],
            pb_reject_holm=[r["key"] for r, h in zip(res, holm(pp)) if h],
            either_reject_05=[r["key"] for r, a, b in zip(res, pc, pp) if min(a, b) <= .05],
            underdispersed_ci=[r["key"] for r in res if r["var_ratio"]["ci95"][1] < 1],
            overdispersed_ci=[r["key"] for r in res if r["var_ratio"]["ci95"][0] > 1],
            treated_pb_reject_05=[k for k, p in zip(treated, pt) if p <= .05],
            treated_pb_reject_holm=[k for k, h in zip(treated, holm(pt)) if h],
            null_rate_cone=float(np.mean([x["p"] <= .05 for x in nulls if x["kind"] == "cone"])),
            null_rate_pb=float(np.mean([x["p"] <= .05 for x in nulls if x["kind"] == "pb"])),
            n_null=len(nulls) // 2,
            control_point_estimate_complex_roots=[r["key"] for r in res if np.any(np.abs(np.roots(np.array(D.load(r["key"], 'raw')['n0'], float)[::-1]).imag) > 1e-9)])
        run.save("summary.json", summ)
        print(json.dumps(summ, indent=1)); print(run.stamp)


if __name__ == "__main__":
    main()
