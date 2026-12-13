# run: python3 dx_checks.py   (from this folder; engine at ../../../../../bounds, or set SGG_ROOT)  -- printed on 2026-12-13: see dx_checks.out
"""Independent re-checks for the diagnostics ideas DX1-DX4 (round 1, group r1b), 2026-12-13.

DX1  fragility RV_c = min share of respondents who are design-effect movers OR false confessors in a model with
     pi <= c (liars free; they only raise pi). Re-derived with the engine for the 6 'list beats direct question'
     claims and compared with gap/(J+1) and the z of the gap (direct rate fixed).
DX2  (i) no-design-effect model feasible <=> Blair-Imai model feasible, on 32 lists; (ii) eps_min equals two one-sided
     KS dominance gaps max_y (F1(y)-F0(y))_+ + max_{y>=1} (F0(y-1)-F1(y))_+ (engine coding).
DX3  population detectability: structured design effects with eps_min = 0 although DiM is biased.
DX4  refuter-style check of the pre-registration forecast: is corr(forecast L, real L) more than corr(DiM, real L)?
Population (plug-in) identification only.
"""
import csv, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("SGG_ROOT") or os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "bounds"))
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ROOT, "bounds", "data", "lists.json")))["lists"]}
SUM = {r["key"]: r for r in csv.DictReader(open(os.path.join(ROOT, "bounds", "data", "m15_summary.csv"), encoding="utf-8"))}


def data(k, n0=None, n1=None):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"] if n0 is None else n0, d["n1"] if n1 is None else n1, d["affirmative"], k)


def rv_any(dt, c):
    v = L.min_share(dt, [L.PrevalenceAtMost(c)], lambda m: np.maximum(m.moved, m.confessor))
    return np.inf if v is None else v


def ks_epsmin(dt):
    F0, F1 = np.cumsum(dt.q0), np.cumsum(dt.q1)[:-1]
    a = max(0.0, max(F1[y] - F0[y] for y in range(dt.J + 1)))
    b = max(0.0, max(F0[y - 1] - F1[y] for y in range(1, dt.J + 1)))
    return a + b


print("== DX1: list-beats-direct claims")
for k in ["IPG15", "CRAN_mexico", "CRAN_mis", "ACCG15_2", "ACCG15_4", "ACCG15_5"]:
    dt = data(k); c = float(SUM[k]["bench"]); se = float(SUM[k]["se"])
    r = rv_any(dt, c)
    gap = dt.dim - c
    print(f"  {k:12s} J={dt.J} DiM={dt.dim:.4f} direct={c:.4f} RV_any={r:.4f} gap/(J+1)={gap/(dt.J+1):.4f} "
          f"ratio={r/(gap/(dt.J+1)):.2f} z_gap={gap/se:.2f}")

print("== DX1: existence and half-estimate medians (plug-in)")
keys31 = [k for k in LISTS if k != "RIS16_yes"]
c0, ch = [], []
for k in keys31:
    dt = data(k); z = dt.dim / float(SUM[k]["se"])
    if z > 1.96:
        c0.append(rv_any(dt, 0.0))
    if dt.dim > 0:
        ch.append(rv_any(dt, dt.dim / 2))
print(f"  existence: n={len(c0)} median RV_any={np.median(c0):.4f}, >0.10: {sum(np.array(c0) > 0.1)}")
print(f"  half-estimate: n={len(ch)} median RV_any={np.median(ch):.4f}, >0.05: {sum(np.array(ch) > 0.05)}")

print("== DX2: lemma and KS closed form (32 lists)")
lem = ks_ok = 0
for k in LISTS:
    dt = data(k)
    a = L.bounds(dt, [L.NoDesignEffect()]).feasible
    b = L.bounds(dt, L.blair_imai()).feasible
    lem += (a == b)
    e = L.min_design_effect(dt)
    ks_ok += abs(e - ks_epsmin(dt)) < 1e-7
print(f"  noDE feasible == BI feasible on {lem}/32; KS closed form == LP eps_min on {ks_ok}/32")
npos = sum(L.min_design_effect(data(k)) > 1e-9 for k in keys31)
print(f"  lists (of 31) with eps_min > 0: {npos}")

print("== DX3: population detectability (J=4, GKMON12 control distribution, pi=0.3, trait independent of y0)")
q0 = data("GKMON12").q0; J = 4; pi = 0.3


def pop(pattern, e):
    """Return (q0, q1) for a population with a structured design effect of size e (share of respondents moved)."""
    q1 = np.zeros(J + 2)
    for y, p in enumerate(q0):
        for z, pz in ((0, 1 - pi), (1, pi)):
            mass = p * pz
            y1 = y
            if pattern == "holder_defl" and z == 1 and y >= 1:
                frac = e / (pi * (1 - q0[0]))
                q1[y - 1 + 1] += mass * frac; mass *= 1 - frac
            if pattern == "nonholder_infl" and z == 0 and y < J:
                frac = e / ((1 - pi) * (1 - q0[J]))
                q1[y + 1] += mass * frac; mass *= 1 - frac
            if pattern == "uniform_defl" and y >= 1:
                frac = e / (1 - q0[0])
                q1[y - 1 + z] += mass * frac; mass *= 1 - frac
            if pattern == "ceiling_holder_defl" and z == 1 and y == J:
                frac = min(1.0, e / (pi * q0[J]))
                q1[J - 1 + 1] += mass * frac; mass *= 1 - frac
            q1[y1 + z] += mass
    return q0, q1


for pat in ("holder_defl", "nonholder_infl", "uniform_defl", "ceiling_holder_defl"):
    for e in (0.05, 0.10):
        a, b = pop(pat, e)
        dt = L.ListData(J, a, b, True, pat)
        print(f"  {pat:20s} e={e:.2f}: eps_min={L.min_design_effect(dt):.4f}  DiM bias={dt.dim - pi:+.4f}")

print("== DX4 refuter check: does the forecast beat the oracle prevalence itself?")
pred, real, dims = [], [], []
for k in keys31:
    dt = data(k)
    if dt.dim <= 0:
        continue
    p = dt.dim
    q1p = np.zeros(dt.J + 2); q1p[:-1] += (1 - p) * dt.q0; q1p[1:] += p * dt.q0
    dp = L.ListData(dt.J, dt.q0, q1p, True, k)
    ass = [L.NoFalseConfessions(), L.NoLiars(), L.DesignEffectTV(0.05)]
    lp, lr = L.bounds(dp, ass), L.bounds(dt, ass)
    if not lr.feasible:
        continue
    pred.append(lp.lower); real.append(lr.lower); dims.append(p)
pred, real, dims = map(np.array, (pred, real, dims))
print(f"  n={len(real)} corr(forecast L, real L)={np.corrcoef(pred, real)[0,1]:.3f} MAE={np.mean(abs(pred-real)):.3f}")
print(f"  corr(DiM, real L)={np.corrcoef(dims, real)[0,1]:.3f};  naive L=DiM-0.05*(J+1)/... check: "
      f"corr(DiM-0.15, real L) MAE={np.mean(abs(dims - 0.15 - real)):.3f}")
for sh in (0.10, 0.12, 0.15, 0.20):
    print(f"    naive forecast L = max(0, DiM - {sh}): MAE={np.mean(abs(np.maximum(0, dims - sh) - real)):.3f}")
