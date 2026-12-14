"""E4. Joint distribution of two sensitive traits: P(zA = 1, zB = 1) and the sign of their association.

Designs:
  D3  three arms: control (J items), A (J + item A), B (J + item B)          -- e.g. KCG97, MPY14, AALL pairs
  D4  D3 plus a 'both' arm: J + item A + item B (J + 2 items)                 -- proposed
Types (y0, y1A, y1B, y1AB, zA, zB, wA, wB); w is an item-level trait (a liar on item A hides A in every arm it is on).
Observations: control y0; A: y1A + (zA^wA); B: y1B + (zB^wB); AB: y1AB + (zA^wA) + (zB^wB).
Assumptions: no false confessions, liar cap delta per item (global), P(y1X != y0) <= eps in every treated arm.
Estimands: P(both) and the association sign: is P(both) - piA piB > 0 identified? (bilinear: grid over piA = a,
then P(both) - a piB is linear).
Result to check: under eps = 0, delta = 0, D4 point-identifies P(y0 = y, zA, zB) by a recursion on the AB-arm cells
(each AB cell k adds one new unknown P(y0 = k, both)); D3 gives only Frechet bounds (gluing over y0).
Run: python e4_joint_traits.py ; writes e4_results.json
"""
import json, os
import numpy as np
from mlp import MModel, shares

AGRID = 15


def build(J, q0, q1A, q1B, q1AB, eps, delta, design):
    R = range(J + 1)
    rAB = R if design == "D4" else (0,)
    m = MModel(["y0", "y1A", "y1B", "y1AB", "zA", "zB", "wA", "wB"], [R, R, R, rAB, (0, 1), (0, 1), (0, 1), (0, 1)])
    y0, yA, yB, yAB, zA, zB, wA, wB = (m[k] for k in m.names)
    m.observe(y0, q0); m.observe(yA + (zA ^ wA), q1A); m.observe(yB + (zB ^ wB), q1B)
    if design == "D4":
        m.observe(yAB + (zA ^ wA) + (zB ^ wB), q1AB)
        m.le(yAB != y0, eps)
    m.kill((zA == 0) & (wA == 1)); m.kill((zB == 0) & (wB == 1))
    m.le(((zA == 1) & (wA == 1)) - delta * zA); m.le(((zB == 1) & (wB == 1)) - delta * zB)
    m.le(yA != y0, eps); m.le(yB != y0, eps)
    return m


def analyse(J, q0, q1A, q1B, q1AB, eps, delta, design):
    m = build(J, q0, q1A, q1B, q1AB, eps, delta, design)
    zA, zB = m["zA"].astype(float), m["zB"].astype(float)
    both = zA * zB
    r = m.range(both)
    if r is None:
        return None
    a_rng = m.range(zA)
    # association: min and max of P(both) - piA piB over the identified set (grid on piA)
    lo, hi = np.inf, -np.inf
    for a in np.linspace(a_rng[0], a_rng[1], AGRID if a_rng[1] - a_rng[0] > 1e-9 else 1):
        m2 = build(J, q0, q1A, q1B, q1AB, eps, delta, design)
        m2.eq(zA, a)
        rr = m2.range(both - a * zB)
        if rr:
            lo, hi = min(lo, rr[0]), max(hi, rr[1])
    return {"P_both": r, "piA": a_rng, "piB": m.range(zB), "cov": (lo, hi)}


def simulate(J=3, rho=0.6, seed=3, N=600_000, de=0.0, liar=0.0):
    """Control items independent Bernoulli; zA ~ Bern(.35), zB ~ Bern(.25) from a latent normal with correlation
    rho; design effect: share 'de' of respondents drop one control item in every treated arm (same respondents);
    liars: share 'liar' of holders of each item hide it."""
    rng = np.random.default_rng(seed)
    p = np.array([.3, .5, .6, .4])[:J]
    y0 = (rng.random((N, J)) < p).sum(1)
    u = rng.multivariate_normal([0, 0], [[1, rho], [rho, 1]], N)
    zA = (u[:, 0] < -0.3853).astype(int); zB = (u[:, 1] < -0.6745).astype(int)
    y1 = y0 - ((rng.random(N) < de) & (y0 > 0))
    wA = (zA == 1) & (rng.random(N) < liar); wB = (zB == 1) & (rng.random(N) < liar)
    bc = lambda v, n: np.bincount(v, minlength=n) / N
    q = (bc(y0, J + 1), bc(y1 + (zA ^ wA), J + 2), bc(y1 + (zB ^ wB), J + 2), bc(y1 + (zA ^ wA) + (zB ^ wB), J + 3))
    t = {"piA": zA.mean(), "piB": zB.mean(), "P_both": (zA & zB).mean()}
    t["cov"] = t["P_both"] - t["piA"] * t["piB"]
    return J, q, t


def main():
    out = {}
    f = lambda r: f"[{r[0]:.3f},{r[1]:.3f}]"
    show = lambda r: "refuted" if r is None else (f"P(both) {f(r['P_both'])}  cov {f(r['cov'])}  "
                                                  f"piA {f(r['piA'])} piB {f(r['piB'])}")
    # real pairs: design D3 only (no both-arm exists)
    for a, b in [("KCG97_2", "KCG97_1"), ("MPY14_1", "MPY14_2"), ("AALL1", "AALL2")]:
        J, q0, q1A = shares(a); _, _, q1B = shares(b)
        res = {}
        print(f"\n{a} & {b} (D3)")
        for eps, delta in ((0.025, 0.0), (0.05, 0.0), (0.05, 0.1)):
            r = analyse(J, q0, q1A, q1B, None, eps, delta, "D3")
            res[f"eps{eps}_d{delta}"] = r
            print(f"  eps {eps} delta {delta}: {show(r)}")
        out[f"{a}&{b}"] = res
    # simulations
    for name, kw in (("SIM_clean", {}), ("SIM_de03_liar10", {"de": .03, "liar": .10}),
                     ("SIM_rho0", {"rho": 0.0}), ("SIM_rho-0.4", {"rho": -0.4})):
        J, (q0, q1A, q1B, q1AB), t = simulate(**kw)
        res = {"truth": t}
        print(f"\n{name}: truth P(both) {t['P_both']:.4f}, cov {t['cov']:+.4f}, piA {t['piA']:.4f}, piB {t['piB']:.4f}")
        for eps, delta in ((0.0, 0.0), (0.025, 0.0), (0.05, 0.0), (0.05, 0.1)):
            for design in ("D3", "D4"):
                r = analyse(J, q0, q1A, q1B, q1AB, eps, delta, design)
                res[f"{design}_eps{eps}_d{delta}"] = r
                print(f"  {design} eps {eps} delta {delta}: {show(r)}")
        out[name] = res
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "e4_results.json"), "w"),
              indent=1, default=str)


if __name__ == "__main__":
    main()
