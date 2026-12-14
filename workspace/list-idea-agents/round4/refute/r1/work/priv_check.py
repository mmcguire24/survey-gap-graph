"""r1 checks of B1-PRIV, independent of b1/scripts (own pmf, own optimiser, own frontier formula)."""
import os, sys, json
import numpy as np
from scipy.optimize import minimize, differential_evolution, brentq
from scipy.stats import binom, betabinom
R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, R4 + "/sandbox/fields/list_experiments/pipeline")
import listdata as D
from runstamp import Run

def pb(p):
    # pmf via polynomial product (independent of shapes.pb_pmf's convolve loop: use np.poly on roots)
    J = len(p); q = np.zeros(J + 1); q[0] = 1.0
    for pj in p:
        q[1:] = q[1:] * (1 - pj) + q[:-1] * pj; q[0] *= (1 - pj)
    return q

def eps(q):
    q = np.asarray(q, float)
    if np.any(q <= 0): return np.inf
    return float(np.max(np.abs(np.diff(np.log(q)))))

def eps_dep(J, d):
    """closed form: dependent frontier = smallest k>=1 with d * sum_y k^min(y,J-y) >= 1 (tent law)"""
    f = lambda k: d * sum(k ** min(y, J - y) for y in range(J + 1)) - 1
    if f(1.0) >= 0: return 0.0
    return float(np.log(brentq(f, 1.0, 1e6)))

def eps_pb_min(J, d, seed):
    """min eps over PB with q0,qJ <= d: differential evolution on a penalised objective, then polish."""
    if d >= 2.0 ** -J: return float(np.log(J))
    def obj(x):
        q = pb(x); pen = max(0, np.log(q[0] / d)) + max(0, np.log(q[J] / d))
        return eps(q) + 1e3 * pen
    best = np.inf
    for s in range(3):
        r = differential_evolution(obj, [(1e-4, 1 - 1e-4)] * J, seed=seed + s, tol=1e-12, maxiter=3000, polish=True)
        q = pb(r.x)
        if q[0] <= d * (1 + 1e-6) and q[J] <= d * (1 + 1e-6): best = min(best, eps(q))
    return best

out = {}
with Run(__file__, data=[R4 + "/sandbox/bounds/data/lists.json"], seed=5, root=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")) as run:
    rng = np.random.default_rng(5)
    # T1: adversarial minimisation of eps over PB (no delta constraint) -> should be log J at p = 1/2
    t1 = {}
    for J in range(2, 9):
        best = (np.inf, None)
        for s in range(30):
            r = minimize(lambda th: eps(pb(1 / (1 + np.exp(-th)))), rng.normal(0, 1.5, J), method="Nelder-Mead",
                         options=dict(maxiter=20000, xatol=1e-10, fatol=1e-12))
            if r.fun < best[0]: best = (r.fun, 1 / (1 + np.exp(-r.x)))
        t1[J] = dict(min_eps=best[0], logJ=float(np.log(J)), ratio=best[0] / np.log(J), p_at_min=[round(float(x), 4) for x in best[1]])
    out["T1_adversarial_min_over_PB"] = t1
    # T2: dependent items reach eps 0 -- and they can be POSITIVELY dependent (beta-binomial(1,1) = uniform)
    t2 = {}
    for J in (3, 4, 5):
        q = betabinom.pmf(np.arange(J + 1), J, 1, 1)
        mu = J / 2; var = float((np.arange(J + 1) ** 2 * q).sum() - mu ** 2)
        # pairwise item correlation for X_j iid Bern(U), U ~ U(0,1): Var(U)/(EU(1-EU)) = (1/12)/(1/4)
        t2[J] = dict(q=q.tolist(), eps_int=eps(q), var=var, binomial_var=J / 4, item_corr=1 / 3, delta=float(q[0]))
    out["T2_positive_dependence_reaches_0"] = t2
    # also a mixture of PB with items independent WITHIN respondent: half respondents p=(.9,.9,.9,.1), half p=(.1,.1,.1,.9)?
    mix = 0.5 * pb([.8] * 4) + 0.5 * pb([.2] * 4)
    out["T2b_within_respondent_independent_mixture"] = dict(q=mix.tolist(), eps_int=eps(mix), logJ=float(np.log(4)))
    # T3: frontier cost J=3,4,5 at chosen deltas
    t3 = {}
    for J in (3, 4, 5):
        rows = []
        for d in [1e-3, 3e-3, 1e-2, 2e-2, 2.0 ** -J * 0.75, 2.0 ** -J, 0.15, 0.2, 0.3]:
            ed = eps_dep(J, d); ep = eps_pb_min(J, d, 11)
            rows.append(dict(delta=d, eps_dep=ed, eps_pb=ep, cost=ep - ed))
        t3[J] = rows
    out["T3_frontier_cost"] = t3
    # T4: compare with b1's B_frontiers eps_all (LP) on its own grid
    B = json.load(open(R4 + "/b1/results/20261213T200617932973Z-4ae6aa5a/B_frontiers.json"))
    out["T4_eps_all_vs_closed_form_maxdiff"] = {J: max(abs(r["eps_all"] - eps_dep(int(J), r["delta"])) for r in rows) for J, rows in B.items()}
    # T5: audit of distinct control arms
    t5 = []; seen = set()
    for k in D.datasets():
        raw = D.load(k, "raw"); cid = raw["meta"]["control_arm_id"]
        if cid in seen: continue
        seen.add(cid)
        n = np.array(raw["n0"]); J = raw["J"]; N = n.sum(); q = n / N; y = np.arange(J + 1)
        d = float(max(q[0], q[J])); e = eps(q)
        mu = (y * q).sum(); vr = ((y * y * q).sum() - mu ** 2) / (mu * (1 - mu / J))
        thr = float(np.log(J)) if d >= 2.0 ** -J else None
        row = dict(key=k, J=J, n=int(N), eps=e, delta=d, delta_ge_2mJ=bool(d >= 2.0 ** -J), var_ratio=float(vr))
        if thr is not None:
            bs = rng.multinomial(N, q, size=2000) / N
            gaps = []
            for x in bs:
                dx = max(x[0], x[J])
                th = np.log(J) if dx >= 2.0 ** -J else eps_pb_min_cache(J, dx) if False else np.nan
                gaps.append(eps(x) - th if np.isfinite(th) else np.nan)
            gaps = np.array(gaps)
            row.update(threshold=thr, point_gap=e - thr, boot_frac_needing_frontier=float(np.isnan(gaps).mean()),
                       gap_q95=float(np.nanquantile(gaps, .95)) if np.isfinite(gaps).any() else None)
        t5.append(row)
    out["T5_audit"] = t5
    out["T5_summary"] = dict(n_arms=len(t5),
        point_below_logJ_with_delta_ge=[r["key"] for r in t5 if r.get("point_gap", 1) < 0],
        q95_below_0=[r["key"] for r in t5 if r.get("gap_q95") is not None and r["gap_q95"] < 0],
        arms_delta_below_2mJ=[r["key"] for r in t5 if not r["delta_ge_2mJ"]],
        beat_arms_var_ratio={r["key"]: r["var_ratio"] for r in t5 if r.get("point_gap", 1) < 0})
    run.save("priv_check.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "T5_audit"}, indent=1, default=float))
