"""Refuter checks for DX1, DX3, EST2. Engine imported read-only."""
import sys, os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine")); sys.path.insert(0, os.path.join(HERE, "..", "diagnostics"))
import listlp as L
from common import data, SUMMARY, fragility

print("== DX1: direct-question claims; RV_any vs (DiM - c)/(J+1) and vs sampling noise")
for k in ["IPG15", "CRAN_mexico", "CRAN_mis", "ACCG15_2", "ACCG15_4", "ACCG15_5"]:
    dt = data(k); c = float(SUMMARY[k]["bench"]); se = float(SUMMARY[k]["se"])
    rv = fragility(dt, c, which="any"); rve = fragility(dt, c, which="eps"); rvg = fragility(dt, c, which="gamma")
    print(f"{k:12s} J {dt.J} DiM {dt.dim:.4f} direct {c:.4f} gap {dt.dim-c:.4f} z_gap {(dt.dim-c)/se:5.2f} "
          f"RV_any {rv:.4f} gap/(J+1) {(dt.dim-c)/(dt.J+1):.4f} RV_eps {rve:.4f} gap/J {(dt.dim-c)/dt.J:.4f} RV_gam {rvg:.4f}")
# union LP sanity: RV_any <= min(RV_eps, RV_gam) always, and a single respondent may be mover+confessor (counted once)
print("\n== DX1: existence / half claims, RV_any vs gap/(J+1) (support constraints make RV larger)")
for k in ["ACCG15_1", "KCG97_1", "AALL1", "MPY14_1"]:
    dt = data(k)
    for c in (0.0, dt.dim / 2):
        rv = fragility(dt, c, which="any")
        print(f"{k:10s} c {c:.4f} RV_any {rv:.4f} gap/(J+1) {(dt.dim-c)/(dt.J+1):.4f}")

print("\n== DX3: pointwise Y1 - y0 in {0,1} => sandwich F1(y) <= F0(y) <= F1(y+1); equivalence to liars/FC")
def gen(J, q0, pi, kind, e):
    P = np.zeros((J + 1, J + 2, 2))   # (y0, observed treated, z) under DE pattern
    Q = np.zeros((J + 1, J + 2, 2))   # same y0, z, but NO design effect + liars / false confessors
    for y in range(J + 1):
        for z in (0, 1):
            s = q0[y] * (pi if z else 1 - pi)
            P[y, y + z, z] += s; Q[y, y + z, z] += s
    elig = {"holder_defl1": lambda y, z: z == 1 and y >= 1, "nonholder_infl1": lambda y, z: z == 0 and y < J,
            "ceiling_holder_defl": lambda y, z: z == 1 and y == J}[kind]
    tot = sum(q0[y] * (pi if z else 1 - pi) for y in range(J + 1) for z in (0, 1) if elig(y, z))
    f = min(1, e / tot)
    for y in range(J + 1):
        for z in (0, 1):
            if elig(y, z):
                m = f * q0[y] * (pi if z else 1 - pi)
                shift = -1 if kind != "nonholder_infl1" else +1
                P[y, y + z, z] -= m; P[y, y + shift + z, z] += m
                # equivalent misreport: holder deflation -> liar (reports y0); nonholder inflation -> false confessor
                Q[y, y + z, z] -= m; Q[y, y + (0 if z else 1), z] += m
    return P.sum((0, 2)), Q.sum((0, 2))
q0 = np.array([.1, .25, .3, .2, .15]); J = 4
for kind in ("holder_defl1", "nonholder_infl1", "ceiling_holder_defl"):
    for e in (0.05, 0.1, 0.3):
        q1, q1eq = gen(J, q0, 0.3, kind, e)
        F0, F1 = np.cumsum(q0), np.cumsum(q1)
        ok = all(F1[y] <= F0[y] + 1e-12 for y in range(J + 1)) and all(F0[y] <= F1[y + 1] + 1e-12 for y in range(J + 1))
        d = L.ListData(J, q0, q1)
        print(f"{kind:20s} e {e:.2f} sandwich {ok} eps_min {L.min_design_effect(d):.2e} "
              f"same q1 as liar/FC model {np.allclose(q1, q1eq)} DiM bias {d.dim - 0.3:+.4f}")
# uniform deflation (non-holders drop too): not pointwise in {0,1}; invisible only through slack
for e in (0.1, 0.2, 0.3, 0.4):
    pi = 0.3; q1 = np.zeros(J + 2)
    tot = q0[1:].sum(); f = min(1, e / tot)
    for y in range(J + 1):
        for z, pz in ((0, 1 - pi), (1, pi)):
            s = q0[y] * pz; mv = f * s if y >= 1 else 0
            q1[y + z] += s - mv; q1[y - 1 + z] += mv
    print(f"uniform_defl1 e {e:.2f} eps_min {L.min_design_effect(L.ListData(J, q0, q1)):.4f}")

print("\n== EST2: ratio identity and what breaks it")
def dims(pi, r, m, g):   # liar rate r, mean DE m, false-confession rate g
    return pi * (1 - r) + (1 - pi) * g + m
for (r, m, g) in [(0.3, 0, 0), (0.3, 0.02, 0), (0.3, 0, 0.02), (0.0, 0.02, 0)]:
    p0, p1 = 0.4, 0.2
    print(f"r {r} common mean DE {m} common FC rate {g}: true ratio {p0/p1:.3f} DiM ratio {dims(p0,r,m,g)/dims(p1,r,m,g):.3f}")
