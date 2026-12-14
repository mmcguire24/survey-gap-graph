"""E3. Sharp bounds on sensitivity bias S = pi - P(direct yes) when the direct question is asked in the same survey,
with the direct ADMITTERS used to calibrate the list's design effect.

Data: arm (control / treated), list count, direct answer d (asked of everyone, unaffected by arm).
Types (d, y0, y1, z, w). Control observes (d, y0); treated observes (d, y1 + (z xor w)).
Assumptions: monotone direct question (d = 1 => z = 1, as in Aronow, Coppock, Crawford and Green 2015);
admitters do not hide the item on the list (d = 1 => w = 0); no false confessions; global liar cap
P(w=1 | z=1) <= delta; global design-effect share P(y1 != y0) <= eps.
Calibration link (new): the mean design effect of deniers is within kappa of the admitters' mean design effect,
|E[y1-y0 | d=0] - E[y1-y0 | d=1]| <= kappa. Among admitters z = 1 and w = 0, so E[y1-y0 | d=1] = DiM(d=1) - 1 is
identified: the admitters' placebo failure measures the design effect and the link transports it to the deniers.
Estimand: S = P(z = 1, d = 0) (sensitivity bias of the direct question, Blair, Coppock and Moor 2020).
Comparisons: M0 marginal (list margins only, pi >= P(d=1), S = pi - P(d=1)); M1 joint without link; M2 joint with
link (kappa 0, 0.05, 0.1). Simulated populations only (no joint direct x list counts in engine/data).
Run: python e3_sensitivity_bias.py ; writes e3_results.json
"""
import json, os
import numpy as np
from mlp import MModel

J = 4


def simulate(de_where, seed=2, N=600_000):
    """pi = .40; holders admit directly with prob .5 (P(d=1) = .20, true S = .20); liars: 15% of deniers who hold
    (overall liar rate among holders .075); design effect: share .06 drop one control item when the sensitive item
    is on the list, among everyone ('all'), among deniers only ('deniers'), or among holders only ('holders')."""
    rng = np.random.default_rng(seed)
    y0 = (rng.random((N, J)) < [.3, .5, .6, .4]).sum(1)
    z = (rng.random(N) < .40).astype(int)
    d = ((z == 1) & (rng.random(N) < .5)).astype(int)
    w = ((z == 1) & (d == 0) & (rng.random(N) < .15)).astype(int)
    who = {"all": np.ones(N, bool), "deniers": d == 0, "holders": z == 1}[de_where]
    mv = who & (rng.random(N) < .06 / who.mean() * 1.0 if de_where != "all" else rng.random(N) < .06) & (y0 > 0)
    y1 = y0 - mv
    c0 = np.zeros((2, J + 1)); c1 = np.zeros((2, J + 2))
    np.add.at(c0, (d, y0), 1); np.add.at(c1, (d, y1 + (z ^ w)), 1)
    truth = {"pi": z.mean(), "p_d": d.mean(), "S": ((z == 1) & (d == 0)).mean(), "eps": mv.mean(),
             "m_admit": (y1 - y0)[d == 1].mean(), "m_deny": (y1 - y0)[d == 0].mean(),
             "liar_rate": w[z == 1].mean()}
    return c0 / N, c1 / N, truth


def joint(P0, P1, eps, delta, kappa=None):
    R = range(J + 1)
    m = MModel(["d", "y0", "y1", "z", "w"], [(0, 1), R, R, (0, 1), (0, 1)])
    d, y0, y1, z, w = (m[k] for k in m.names)
    m.observe_rows([(d == dd) & (y0 == c) for dd in (0, 1) for c in range(J + 1)], P0.ravel())
    m.observe_rows([(d == dd) & (y1 + (z ^ w) == c) for dd in (0, 1) for c in range(J + 2)], P1.ravel())
    m.kill((d == 1) & (z == 0)); m.kill((d == 1) & (w == 1)); m.kill((z == 0) & (w == 1))
    m.le(((z == 1) & (w == 1)) - delta * z)
    m.le(y1 != y0, eps)
    if kappa is not None:
        pd1, pd0 = P0[1].sum(), P0[0].sum()
        diff = (d == 0) * (y1 - y0) / pd0 - (d == 1) * (y1 - y0) / pd1
        m.le(diff, kappa); m.le(-diff, kappa)
    return m.range(((z == 1) & (d == 0)).astype(float))


def marginal(P0, P1, eps, delta):
    q0, q1, pd = P0.sum(0), P1.sum(0), P0[1].sum()
    R = range(J + 1)
    m = MModel(["y0", "y1", "z", "w"], [R, R, (0, 1), (0, 1)])
    y0, y1, z, w = (m[k] for k in m.names)
    m.observe(y0, q0); m.observe(y1 + (z ^ w), q1)
    m.kill((z == 0) & (w == 1)); m.le(((z == 1) & (w == 1)) - delta * z); m.le(y1 != y0, eps)
    m.le(-z.astype(float), -pd)
    r = m.range(z.astype(float))
    return None if r is None else (r[0] - pd, r[1] - pd)


def main():
    out = {}
    f = lambda r: "refuted" if r is None else f"[{r[0]:.3f},{r[1]:.3f}] w{r[1]-r[0]:.3f}"
    for de in ("all", "deniers", "holders"):
        P0, P1, t = simulate(de)
        dim_adm = (np.arange(J + 2) @ P1[1] / P1[1].sum()) - (np.arange(J + 1) @ P0[1] / P0[1].sum())
        dim_den = (np.arange(J + 2) @ P1[0] / P1[0].sum()) - (np.arange(J + 1) @ P0[0] / P0[0].sum())
        accg = P0[0].sum() * dim_den      # Aronow et al. combined estimator of S (no design-effect correction)
        corr = P0[0].sum() * (dim_den - (dim_adm - 1))
        print(f"\nDGP design effect among {de}: truth S {t['S']:.4f} (pi {t['pi']:.4f}, P(d=1) {t['p_d']:.4f}, "
              f"eps {t['eps']:.4f}, m_admit {t['m_admit']:+.4f}, m_deny {t['m_deny']:+.4f}, liar {t['liar_rate']:.3f})")
        print(f"  admitter placebo DiM {dim_adm:.4f} (1 if no design effect); ACCG-style S {accg:.4f}; "
              f"admitter-corrected S {corr:.4f}")
        res = {"truth": t, "dim_admitters": dim_adm, "S_accg": accg, "S_admitter_corrected": corr}
        for eps in (0.05, 0.08, 0.1):
            for delta in (0.0, 0.1, 0.2):
                row = {"M0_marginal": marginal(P0, P1, eps, delta), "M1_joint": joint(P0, P1, eps, delta)}
                for k in (0.0, 0.05, 0.1):
                    row[f"M2_link_k{k}"] = joint(P0, P1, eps, delta, k)
                res[f"eps{eps}_d{delta}"] = row
                print(f"  eps {eps} delta {delta}: " + "  ".join(f"{k} {f(v)}" for k, v in row.items()))
        out[de] = res
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "e3_results.json"), "w"),
              indent=1, default=str)


if __name__ == "__main__":
    main()
