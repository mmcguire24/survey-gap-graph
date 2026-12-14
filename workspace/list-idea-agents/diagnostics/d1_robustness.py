"""D1: robustness value (fragility) of each list's headline claims, and a field-wide verdict table.

Claims (prevalence pi of the sensitive answer, mirrored coding as in the engine):
  C0     pi > 0                       (the sensitive behaviour exists)       -- lists with DiM/se > 1.96
  Chalf  pi > DiM/2                   (at least half the point estimate is real)
  Cdir   pi > direct-question rate    (list beats direct question = social-desirability bias), 6 lists
RV_any : min share of respondents that are design-effect movers OR false confessors in some model with pi <= c
RV_eps : same with movers only (no false confessions)    RV_gam: false confessors only (no design effect)
Benchmarks: the list's own eps_min_hi95 (largest design effect its data cannot reject) and field quantiles.
Sampling: B multinomial bootstrap draws; RV05 = 5th percentile of RV_any (c held at the plug-in value).
"""
import json, sys
import numpy as np
from common import L, LISTS, SUMMARY, KEYS31, num, data, boot, fragility

B = int(sys.argv[1]) if len(sys.argv) > 1 else 200
rng = np.random.default_rng(20261213)
rows = []
for k in KEYS31 + ["RIS16_yes"]:
    s = SUMMARY[k]; dt = data(k)
    dim, se = dt.dim, float(s["se"]); z = dim / se
    e0 = L.min_design_effect(dt); hi95 = num(s["eps_min_hi95"])
    bench = num(s["bench"]) if k not in ("RIS16", "RIS16_yes") else None
    claims = {}
    if z > 1.96:
        claims["C0"] = 0.0
    if dim > 0:
        claims["Chalf"] = dim / 2
    if bench is not None and bench < dim:
        claims["Cdir"] = bench
    out = {"key": k, "J": dt.J, "DiM": dim, "se": se, "z": z, "eps_min": e0, "eps_min_hi95": hi95,
           "floor_qJ1": float(dt.q1[-1]), "n": int(np.sum(LISTS[k]["n0"]) + np.sum(LISTS[k]["n1"]))}
    for cn, c in claims.items():
        rv = {w: fragility(dt, c, which=w) for w in ("any", "eps", "gamma")}
        bs = []
        for _ in range(B):
            bs.append(fragility(boot(k, rng), c, which="any"))
        bs = np.array(bs)
        out[cn] = {"c": c, "RV_any": rv["any"], "RV_eps": rv["eps"], "RV_gam": rv["gamma"],
                   "RV_any_p05": float(np.quantile(bs, 0.05)), "share_boot_le_0.01": float(np.mean(bs <= 0.01))}
    rows.append(out)

def f(x):
    return "  inf " if x == np.inf else ("  -   " if x is None else f"{x:6.4f}")

print(f"{'key':12s} {'DiM':>6s} {'z':>5s} {'epsmin':>6s} {'hi95':>6s} | C0: RVany  RVeps  RVgam  p05 | Chalf: RVany RVeps  RVgam  p05 | Cdir: RVany RVeps p05")
for r in rows:
    line = f"{r['key']:12s} {r['DiM']:6.3f} {r['z']:5.1f} {r['eps_min']:6.4f} {f(r['eps_min_hi95'])} |"
    for cn in ("C0", "Chalf", "Cdir"):
        if cn in r:
            c = r[cn]
            line += f" {f(c['RV_any'])} {f(c['RV_eps'])} {f(c['RV_gam'])} {f(c['RV_any_p05'])} |"
        else:
            line += "   .      .      .      .   |"
    print(line)

# field-wide verdict table (31 lists; RIS16_yes excluded as a recoding of RIS16)
print("\nField-wide verdicts (31 lists; RIS16_yes excluded)")
verdict = {}
for cn in ("C0", "Chalf", "Cdir"):
    R = [r for r in rows if cn in r and r["key"] != "RIS16_yes"]
    rv = np.array([r[cn]["RV_any"] for r in R]); p05 = np.array([r[cn]["RV_any_p05"] for r in R])
    rve = np.array([r[cn]["RV_eps"] for r in R])
    own = np.array([r["eps_min_hi95"] if r["eps_min_hi95"] is not None else 0 for r in R])
    v = {"n_claims": len(R)}
    for t in (0.01, 0.025, 0.05, 0.10):
        v[f"survive_any_{t}"] = int(np.sum(rv > t)); v[f"survive_any_p05_{t}"] = int(np.sum(p05 > t))
        v[f"survive_eps_{t}"] = int(np.sum(rve > t))
    v["survive_own_hi95_any"] = int(np.sum(rv > own)); v["survive_own_hi95_any_p05"] = int(np.sum(p05 > own))
    v["median_RV_any"] = float(np.median(rv)); v["median_RV_any_p05"] = float(np.median(p05))
    v["eps_only_floor_inf"] = int(np.sum(rve == np.inf))
    verdict[cn] = v
    print(cn, json.dumps(v))
hi = np.array([num(SUMMARY[k]["eps_min_hi95"]) for k in KEYS31])
print("field eps_min_hi95: median %.4f, 75%% %.4f, max %.4f" % (np.median(hi), np.quantile(hi, .75), hi.max()))
json.dump({"rows": rows, "verdict": verdict, "B": B,
           "field_eps_hi95": {"median": float(np.median(hi)), "q75": float(np.quantile(hi, .75)), "max": float(hi.max())}},
          open("d1_results.json", "w"), indent=1, default=lambda x: None if x == np.inf else x)
