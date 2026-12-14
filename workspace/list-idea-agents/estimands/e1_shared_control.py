"""E1. Sharp bounds on the difference in prevalence between two lists that share one control arm.

Design: three arms, control (J items), list A (J + sensitive item A), list B (J + sensitive item B).
Types (y0, y1A, y1B, zA, wA, zB, wB). Control observes y0; arm A observes y1A + (zA xor wA); arm B likewise.
Estimand: piA - piB = P(zA=1) - P(zB=1).
Assumption modes (all with no false confessions and a global liar cap delta on each item):
  separate : P(y1A != y0) <= eps and P(y1B != y0) <= eps            (arm-separable)
  union    : P(y1A != y0 or y1B != y0) <= eps                         (one design-effect budget for the experiment)
  common   : y1A = y1B (the sensitive item moves control answers the same way whichever item it is), P(move) <= eps
Claim checked: under arm-separable assumptions the joint LP equals differencing the two separate bounds (gluing
over y0); only cross-arm assumptions tighten.
Run: python e1_shared_control.py  (prints a table; writes e1_results.json)
"""
import json, sys, os
import numpy as np
from mlp import MModel, shares, bisect

PAIRS = [("KCG97_2", "KCG97_1"), ("MPY14_1", "MPY14_2"), ("AALL1", "AALL2")]


def model(J, q0, q1A, q1B, eps, delta, mode, fc_free=False):
    R = range(J + 1)
    m = MModel(["y0", "y1A", "y1B", "zA", "wA", "zB", "wB"], [R, R, R, (0, 1), (0, 1), (0, 1), (0, 1)])
    y0, yA, yB, zA, wA, zB, wB = (m[k] for k in m.names)
    m.observe(y0, q0)
    m.observe(yA + (zA ^ wA), q1A)
    m.observe(yB + (zB ^ wB), q1B)
    if not fc_free:
        m.kill((zA == 0) & (wA == 1)); m.kill((zB == 0) & (wB == 1))
    m.le(((zA == 1) & (wA == 1)) - delta * zA)
    m.le(((zB == 1) & (wB == 1)) - delta * zB)
    if mode == "separate":
        m.le(yA != y0, eps); m.le(yB != y0, eps)
    elif mode == "union":
        m.le((yA != y0) | (yB != y0), eps)
    elif mode == "common":
        m.kill(yA != yB); m.le(yA != y0, eps)
    else:
        raise ValueError(mode)
    return m, (zA - zB).astype(float), zA.astype(float), zB.astype(float)


def single(J, q0, q1, eps, delta):
    R = range(J + 1)
    m = MModel(["y0", "y1", "z", "w"], [R, R, (0, 1), (0, 1)])
    y0, y1, z, w = (m[k] for k in m.names)
    m.observe(y0, q0); m.observe(y1 + (z ^ w), q1)
    m.kill((z == 0) & (w == 1)); m.le(((z == 1) & (w == 1)) - delta * z); m.le(y1 != y0, eps)
    return m.range(z.astype(float))


def eps_min(J, q0, q1A, q1B, mode):
    """smallest eps keeping the pair model feasible (delta = 1, i.e. liars free)."""
    m, *_ = model(J, q0, q1A, q1B, 1.0, 1.0, mode)
    y0, yA, yB = m["y0"], m["y1A"], m["y1B"]
    row = {"separate": np.maximum(yA != y0, yB != y0), "union": (yA != y0) | (yB != y0), "common": yA != y0}[mode]
    # for 'separate' the binding quantity is max of the two shares: solve min t s.t. both <= t via two LPs
    if mode == "separate":
        best = 0
        for k in ("y1A", "y1B"):
            v, _ = m.solve((m[k] != y0).astype(float)); best = max(best, v)
        return best
    v, _ = m.solve(row.astype(float))
    return v


def main():
    out = {}
    for a, b in PAIRS:
        J, q0, q1A = shares(a)
        J2, q0b, q1B = shares(b)
        assert J == J2 and np.allclose(q0, q0b)
        res = {"eps_min": {md: eps_min(J, q0, q1A, q1B, md) for md in ("separate", "union", "common")}}
        dim = (np.arange(J + 2) @ q1A) - (np.arange(J + 2) @ q1B)
        res["dim_diff"] = dim
        print(f"\n{a} - {b}: difference in DiM {dim:.4f}; eps_min separate/union/common "
              f"{res['eps_min']['separate']:.4f}/{res['eps_min']['union']:.4f}/{res['eps_min']['common']:.4f}")
        grid = []
        for eps in (0.025, 0.05, 0.1):
            for delta in (0.0, 0.1, 0.25):
                sA, sB = single(J, q0, q1A, eps, delta), single(J, q0, q1B, eps, delta)
                naive = None if (sA is None or sB is None) else (sA[0] - sB[1], sA[1] - sB[0])
                row = {"eps": eps, "delta": delta, "naive": naive}
                for md in ("separate", "union", "common"):
                    m, c, *_ = model(J, q0, q1A, q1B, eps, delta, md)
                    row[md] = m.range(c)
                grid.append(row)
                f = lambda r: "refuted" if r is None else f"[{r[0]:+.3f},{r[1]:+.3f}] w{r[1]-r[0]:.3f}"
                print(f"  eps {eps:.3f} delta {delta:.2f}  naive {f(naive)}  joint-sep {f(row['separate'])}  "
                      f"union {f(row['union'])}  common {f(row['common'])}")
        res["grid"] = grid
        # sign breakdown: largest eps at which min(piA - piB) > 0, per mode, delta 0 and 0.1
        bd = {}
        for delta in (0.0, 0.1, 0.25):
            for md in ("separate", "union", "common"):
                def pred(e, md=md, delta=delta):
                    m, c, *_ = model(J, q0, q1A, q1B, e, delta, md)
                    r = m.range(c)
                    return r is None or r[0] > 0      # refuted counts as 'claim not overturned'
                bd[f"{md}_d{delta}"] = bisect(pred, 0.0, 0.5, tol=1e-4)
        res["sign_breakdown_eps"] = bd
        print("  largest eps at which the sign piA > piB is identified:",
              {k: (round(v, 4) if v not in (None, np.inf) else v) for k, v in bd.items()})
        out[f"{a}-{b}"] = res
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "e1_results.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
