"""D2: which assumption do the data reject, and where in the count distribution?

Lemma (checked numerically below): in the type model, adding or dropping NoLiars / NoFalseConfessions never changes
whether (q0, q1) is feasible when y1 = y0, so every rejection is a rejection of 'no design effect'; liar and
false-confession assumptions are untestable from one list alone.

Structured design-effect alternatives (restrictions on which (y0 -> y1) moves are allowed); for each list with
eps_min > 0 we compute eps_min under the structure (inf = this kind of design effect cannot explain the counts):
  any, adjacent |y1-y0|<=1, deflation-only, inflation-only (relative to the sensitive item, as in validate.py),
  ceiling-origin (y0 = J), floor-origin (y0 = 0), extremes-origin, holders-only movers (z=1), non-holders-only (z=0),
  ceiling deflation among holders only (y0 = J -> y1 < J, z = 1) -- the classic 'ceiling effect' story.
Also: the sharp range of mover mass by origin count y0 at eps_min, and the Blair-Imai cells that are negative.
Bootstrap: share of B draws in which each structure is feasible (RIS16 and the near-rejected lists).
"""
import json, sys
import numpy as np
from common import L, LISTS, SUMMARY, KEYS31, data, boot

B = int(sys.argv[1]) if len(sys.argv) > 1 else 200


def structure(name, affirmative):
    # in engine (mirrored) coordinates the sensitive answer always adds +1; deflation = y1 < y0
    def f(m):
        J = m.J
        mv = m.y1 != m.y0
        allowed = {
            "any": np.ones_like(mv, bool),
            "adjacent": np.abs(m.y1 - m.y0) <= 1,
            "deflation": m.y1 <= m.y0,
            "inflation": m.y1 >= m.y0,
            "ceiling_origin": m.y0 == J,
            "floor_origin": m.y0 == 0,
            "extremes_origin": (m.y0 == 0) | (m.y0 == J),
            "holders_only": m.z == 1,
            "nonholders_only": m.z == 0,
            "ceiling_holder_defl": (m.y0 == J) & (m.z == 1) & (m.y1 < m.y0),
        }[name]
        m.zero |= mv & ~allowed
    return f


class Struct(L.Assumption):
    def __init__(self, name, aff=True):
        self.name, self.aff = name, aff

    def apply(self, m):
        structure(self.name, self.aff)(m)


NAMES = ["any", "adjacent", "deflation", "inflation", "ceiling_origin", "floor_origin", "extremes_origin",
         "holders_only", "nonholders_only", "ceiling_holder_defl"]


def eps_struct(dt, name, extra=()):
    v = L.min_design_effect(dt, [Struct(name)] + list(extra))
    return np.inf if v is None else v


def lemma_check(dt):
    a = L.bounds(dt, [L.NoDesignEffect()]).feasible
    b = L.bounds(dt, L.blair_imai()).feasible
    return a == b


def mover_profile(dt, e0):
    """sharp [min, max] of P(moved, y0 = y) over models with total moved = eps_min (and no false confessions)."""
    out = {}
    for y in range(dt.J + 1):
        m = L.build(dt, [L.DesignEffectTV(e0 + 1e-9)])
        c = (m.moved * (m.y0 == y))
        lo, _ = m.solve(c); hi, _ = m.solve(c, maximize=True)
        out[y] = (round(lo, 4), round(hi, 4))
    return out


rng = np.random.default_rng(7)
res = {"lemma_holds_all": True, "lists": {}}
for k in KEYS31:
    dt = data(k)
    res["lemma_holds_all"] &= lemma_check(dt)
    e0 = L.min_design_effect(dt)
    if e0 <= 1e-9:
        continue
    bi = L.blair_imai_shares(dt)
    neg = {f"pi({y},{z})": round(v, 4) for (y, z), v in bi.items() if v < -1e-12}
    st = {n: eps_struct(dt, n) for n in NAMES}
    res["lists"][k] = {"eps_min": e0, "negative_BI_cells": neg, "eps_struct": st, "movers_by_y0": mover_profile(dt, e0)}

print("lemma (NoDesignEffect feasible <=> Blair-Imai feasible) holds on all 31 lists:", res["lemma_holds_all"])
hdr = "".join(f"{n[:10]:>11s}" for n in NAMES)
print(f"{'key':12s}{hdr}   negative BI cells")
for k, r in res["lists"].items():
    print(f"{k:12s}" + "".join(f"{(r['eps_struct'][n] if r['eps_struct'][n] < np.inf else np.inf):11.4f}" for n in NAMES),
          " ", r["negative_BI_cells"])

# summary: how many of the eps_min>0 lists each structure explains at no extra cost (within 1e-6) and at all
cnt = {n: {"same_cost": 0, "feasible": 0, "median_ratio": None} for n in NAMES}
for n in NAMES:
    ratios = []
    for k, r in res["lists"].items():
        v = r["eps_struct"][n]
        cnt[n]["feasible"] += v < np.inf
        cnt[n]["same_cost"] += v <= r["eps_min"] + 1e-6
        if v < np.inf:
            ratios.append(v / r["eps_min"])
    cnt[n]["median_ratio"] = float(np.median(ratios)) if ratios else None
print("\nper structure over", len(res["lists"]), "lists with eps_min > 0:")
for n in NAMES:
    print(f"  {n:20s} feasible {cnt[n]['feasible']:2d}  at eps_min cost {cnt[n]['same_cost']:2d}  median cost ratio {cnt[n]['median_ratio']}")
res["structure_summary"] = cnt

print("\nmover mass by origin y0 at eps_min (sharp min,max):")
for k in ("RIS16", "CRAN_mexico", "KCG97_1", "AMJ14_1", "GLYNN13", "FGMR16_1"):
    print(" ", k, res["lists"][k]["movers_by_y0"])

# bootstrap feasibility of each structure for the lists with the smallest CLR p-values
boots = {}
for k in ("RIS16", "CRAN_mexico", "KCG97_1", "GLYNN13", "FGMR16_1"):
    feas = {n: 0 for n in NAMES}; pos = 0
    for _ in range(B):
        bd = boot(k, rng)
        if L.min_design_effect(bd) > 1e-9:
            pos += 1
        for n in NAMES:
            feas[n] += eps_struct(bd, n) < np.inf
    boots[k] = {"share_epsmin_pos": pos / B, **{n: feas[n] / B for n in NAMES}}
    print("boot", k, json.dumps({a: round(b, 3) for a, b in boots[k].items()}))
res["bootstrap_feasible_share"] = boots
json.dump(res, open("d2_results.json", "w"), indent=1, default=lambda x: None if x == np.inf else (bool(x) if isinstance(x, np.bool_) else str(x)))
