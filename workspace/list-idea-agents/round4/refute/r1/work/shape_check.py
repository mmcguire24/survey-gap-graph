"""r1 checks of B1-SHAPE: own cone MLE (fine-grid NPMLE by EM + vertex-direction steps), own PB MLE
(multistart in a different parametrisation), chi2_J bound, Holm; finite-exchangeable counterexample."""
import os, sys, json
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom, chi2
R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, R4 + "/sandbox/fields/list_experiments/pipeline")
import listdata as D
from runstamp import Run

def ll(n, q):
    m = n > 0
    return float((n[m] * np.log(np.clip(q[m], 1e-300, None))).sum())

def cone_mle(n, G=401, iters=30000):
    """EM NPMLE on a grid; returns q, and an upper bound on the gap to the true cone max log-likelihood:
    for any binomial mixture q, ll(q) - ll(q_g) <= N (max_p g(p) - 1), g(p) = sum_y n_y Bin(y;J,p) / (N q_g(y))."""
    J = len(n) - 1; grid = np.linspace(0, 1, G); N = n.sum()
    B = binom.pmf(np.arange(J + 1)[:, None], J, grid[None, :])
    w = np.full(G, 1 / G)
    for it in range(iters):
        q = B @ w
        w = w * (B.T @ (n / np.clip(q, 1e-300, None))) / N
    q = B @ w
    fine = np.linspace(0, 1, 20001)
    Bf = binom.pmf(np.arange(J + 1)[:, None], J, fine[None, :])
    gmax = float((Bf.T @ (n / np.clip(q, 1e-300, None)) / N).max())
    return q, N * max(gmax - 1, 0.0)

def pb(p):
    J = len(p); q = np.zeros(J + 1); q[0] = 1.0
    for pj in p:
        q[1:] = q[1:] * (1 - pj) + q[:-1] * pj; q[0] *= (1 - pj)
    return q

def pb_mle(n, rng, starts=60):
    J = len(n) - 1; best = None
    f = lambda x: -ll(n, pb(np.clip(x, 0, 1)))
    for s in range(starts):
        r = minimize(f, rng.uniform(0, 1, J), method="L-BFGS-B", bounds=[(0, 1)] * J)
        if best is None or r.fun < best.fun: best = r
    return pb(np.clip(best.x, 0, 1)), np.sort(best.x)

def holm(ps, a=0.05):
    ps = np.asarray(ps); o = np.argsort(ps); m = len(ps); rej = np.zeros(m, bool)
    for j, i in enumerate(o):
        if ps[i] <= a / (m - j): rej[i] = True
        else: break
    return rej

out = {}
with Run(__file__, data=[R4 + "/sandbox/bounds/data/lists.json"], seed=9, root=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")) as run:
    rng = np.random.default_rng(9)
    rows = []; seen = set()
    for k in D.datasets():
        raw = D.load(k, "raw"); cid = raw["meta"]["control_arm_id"]
        if cid in seen: continue
        seen.add(cid)
        n = np.array(raw["n0"], float); J = raw["J"]; qh = n / n.sum()
        qc, llgap = cone_mle(n); qp, p = pb_mle(n, rng)
        lrc = max(0.0, 2 * (ll(n, qh) - ll(n, qc))); lrp = max(0.0, 2 * (ll(n, qh) - ll(n, qp)))
        y = np.arange(J + 1); mu = (y * qh).sum(); vr = ((y * y * qh).sum() - mu ** 2) / (mu * (1 - mu / J))
        rows.append(dict(key=k, J=J, n=int(n.sum()), lr_cone=lrc, lr_cone_lower=max(0.0, lrc - 2 * llgap), p_cone=float(chi2.sf(lrc, J)),
                         lr_pb=lrp, p_pb=float(chi2.sf(lrp, J)), pb_p=p.tolist(), var_ratio=float(vr)))
    hc = holm([r["p_cone"] for r in rows]); hp = holm([r["p_pb"] for r in rows])
    for r, a, b in zip(rows, hc, hp): r["cone_holm"] = bool(a); r["pb_holm"] = bool(b)
    hcl = holm([float(chi2.sf(r["lr_cone_lower"], r["J"])) for r in rows])
    for r, a in zip(rows, hcl): r["cone_holm_using_lower_LR"] = bool(a)
    b1 = {r["key"]: r for r in json.load(open(R4 + "/b1/results/20261213T205953223507Z-61b5c54c/holm_rows.json"))}
    for r in rows:
        r["b1_lr_cone"] = b1[r["key"]]["lr_cone"]; r["b1_lr_pb"] = b1[r["key"]]["lr_pb"]
    out["rows"] = rows
    out["summary"] = dict(
        cone_holm=[r["key"] for r in rows if r["cone_holm"]], pb_holm=[r["key"] for r in rows if r["pb_holm"]],
        either=[r["key"] for r in rows if r["cone_holm"] or r["pb_holm"]],
        n_cone=int(sum(hc)), n_cone_using_lower_LR=int(sum(hcl)),
        n_either_using_lower_LR=int(sum(a or b for a, b in zip(hcl, hp))), n_pb=int(sum(hp)), n_either=int(sum(a or b for a, b in zip(hc, hp))),
        max_lr_cone_diff_vs_b1=max(abs(r["lr_cone"] - r["b1_lr_cone"]) for r in rows),
        max_lr_pb_diff_vs_b1=max(abs(r["lr_pb"] - r["b1_lr_pb"]) for r in rows),
        cone_reject_overdispersed=[r["key"] for r in rows if r["cone_holm"] and r["var_ratio"] > 1],
        pb_reject_underdispersed=[r["key"] for r in rows if r["pb_holm"] and r["var_ratio"] < 1])
    # finite exchangeable items outside the cone: exactly 2 of J=4 items true, positions uniformly random
    q = np.zeros(5); q[2] = 1.0
    out["finite_exchangeable_counterexample"] = dict(J=4, q=q.tolist(), var=0.0, binomial_var_same_mean=2 * (1 - 2 / 4),
        note="items exchangeable (uniform random positions), count always 2: variance 0 < 1, so outside the binomial cone")
    run.save("shape_check.json", out)
    print(json.dumps(out["summary"], indent=1))
    for r in rows: print(r["key"], r["J"], "cone %.2f (b1 %.2f) p %.2g %s | pb %.2f (b1 %.2f) p %.2g %s | vr %.2f" % (r["lr_cone"], r["b1_lr_cone"], r["p_cone"], r["cone_holm"], r["lr_pb"], r["b1_lr_pb"], r["p_pb"], r["pb_holm"], r["var_ratio"]))
