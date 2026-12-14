"""E1b. Contrasts between two lists sharing a control arm: the binding sensitivity parameters are DIFFERENTIAL.

Types (y0, y1A, y1B, zA, wA, zB, wB) as in e1_shared_control.py, no false confessions, P(y1 != y0) <= eps per arm.
New parameters:
  kappa : differential design effect, P(y1A != y1B) <= kappa  (kappa = 0 is 'common design effect')
  liar model: 'caps'   each item's liar share <= delta (independent)
              'common' both items have the SAME liar rate r, for some r in [0, delta] (union over a grid of r)
Estimand piA - piB. Reports bounds and the breakdown kappa* (largest kappa at which piA > piB is identified).
Also a simulated population (stated DGP) to check that the true difference is inside every bound.
Run: python e1b_differential.py ; writes e1b_results.json
"""
import json, os
import numpy as np
from mlp import MModel, shares, bisect

PAIRS = [("KCG97_2", "KCG97_1"), ("MPY14_1", "MPY14_2"), ("AALL1", "AALL2")]
RGRID = 41


def build(J, q0, q1A, q1B, eps, kappa, liar, delta, r=None):
    R = range(J + 1)
    m = MModel(["y0", "y1A", "y1B", "zA", "wA", "zB", "wB"], [R, R, R, (0, 1), (0, 1), (0, 1), (0, 1)])
    y0, yA, yB, zA, wA, zB, wB = (m[k] for k in m.names)
    m.observe(y0, q0); m.observe(yA + (zA ^ wA), q1A); m.observe(yB + (zB ^ wB), q1B)
    m.kill((zA == 0) & (wA == 1)); m.kill((zB == 0) & (wB == 1))
    m.le(yA != y0, eps); m.le(yB != y0, eps); m.le(yA != yB, kappa)
    LA, LB = ((zA == 1) & (wA == 1)).astype(float), ((zB == 1) & (wB == 1)).astype(float)
    if liar == "caps":
        m.le(LA - delta * zA); m.le(LB - delta * zB)
    else:  # common rate r
        m.eq(LA - r * zA); m.eq(LB - r * zB)
    return m, (zA - zB).astype(float)


def diff_bounds(J, q0, q1A, q1B, eps, kappa, liar, delta):
    if liar == "caps":
        m, c = build(J, q0, q1A, q1B, eps, kappa, liar, delta)
        return m.range(c)
    lo, hi = np.inf, -np.inf
    for r in np.linspace(0, delta, RGRID if delta > 0 else 1):
        m, c = build(J, q0, q1A, q1B, eps, kappa, liar, delta, r)
        rr = m.range(c)
        if rr is not None:
            lo, hi = min(lo, rr[0]), max(hi, rr[1])
    return None if lo == np.inf else (lo, hi)


def simulate(J=4, seed=0):
    """Population DGP: control items independent Bernoulli(p); traits zA ~ Bern(.45), zB ~ Bern(.25), corr via a
    latent normal (rho .5); design effect: holders of either trait drop one control item with prob .08 in BOTH
    lists (common, kappa_true = 0, eps_true about .045); liars: 10% of holders of each item (common rate)."""
    rng = np.random.default_rng(seed)
    N = 400_000
    p = np.array([.3, .5, .6, .4])[:J]
    y0 = (rng.random((N, J)) < p).sum(1)
    u = rng.multivariate_normal([0, 0], [[1, .5], [.5, 1]], N)
    zA = (u[:, 0] < 0.1257).astype(int); zB = (u[:, 1] < -0.6745).astype(int)
    drop = ((zA | zB) == 1) & (rng.random(N) < .08) & (y0 > 0)
    y1 = y0 - drop
    wA = (zA == 1) & (rng.random(N) < .10); wB = (zB == 1) & (rng.random(N) < .10)
    q0 = np.bincount(y0, minlength=J + 1) / N
    q1A = np.bincount(y1 + (zA ^ wA), minlength=J + 2) / N
    q1B = np.bincount(y1 + (zB ^ wB), minlength=J + 2) / N
    truth = zA.mean() - zB.mean()
    return J, q0, q1A, q1B, truth, drop.mean()


def main():
    out = {}
    f = lambda r: "refuted" if r is None else f"[{r[0]:+.3f},{r[1]:+.3f}]"
    cases = [(a, b, *shares(a)[:2], shares(a)[2], shares(b)[2]) for a, b in PAIRS]
    J, q0, q1A, q1B, truth, eps_true = simulate()
    cases.append(("SIM_A", "SIM_B", J, q0, q1A, q1B))
    for a, b, J, q0, q1A, q1B in cases:
        res = {}
        print(f"\n{a} - {b}" + (f"  (true difference {truth:.4f}, true eps {eps_true:.3f})" if a == "SIM_A" else ""))
        for eps in (0.05, 0.1):
            for delta in (0.0, 0.1, 0.25):
                row = {}
                for kappa in (0.0, 0.01, 0.025, eps):
                    row[f"caps_k{kappa}"] = diff_bounds(J, q0, q1A, q1B, eps, kappa, "caps", delta)
                    if delta > 0:
                        row[f"common_k{kappa}"] = diff_bounds(J, q0, q1A, q1B, eps, kappa, "common", delta)
                res[f"eps{eps}_d{delta}"] = row
                print(f"  eps {eps} delta {delta}: " + "  ".join(f"{k}:{f(v)}" for k, v in row.items()))
        bd = {}
        for delta in (0.0, 0.1, 0.25):
            for liar in (("caps", "common") if delta > 0 else ("caps",)):
                pred = lambda k: (lambda r: r is None or r[0] > 0)(diff_bounds(J, q0, q1A, q1B, 0.05, k, liar, delta))
                bd[f"{liar}_d{delta}"] = bisect(pred, 0.0, 0.05, tol=2e-4)
        res["kappa_star_eps0.05"] = bd
        print("  kappa* (largest differential design effect keeping piA > piB), eps 0.05:", bd)
        out[f"{a}-{b}"] = res
    out["SIM_truth"] = truth
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "e1b_results.json"), "w"),
              indent=1, default=str)


if __name__ == "__main__":
    main()
