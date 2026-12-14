"""What each validation truth demands of the assumptions (population/plug-in analysis plus a multinomial bootstrap)."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import listlp as L
from vset import VSET, MEANS

def truth_as(t):
    lo, hi = t
    out = []
    if lo > 0: out.append(L.PrevalenceAtLeast(lo))
    if hi < 1: out.append(L.PrevalenceAtMost(hi))
    return out

def feasible(d, A):
    return L.bounds(d, A).feasible

def bisect_min(d, base, make, lo=0.0, hi=1.0, tol=1e-5):
    """smallest p in [lo,hi] with base+[make(p)] feasible; None if infeasible at hi."""
    if not feasible(d, base + [make(hi)]): return None
    if feasible(d, base + [make(lo)]): return lo
    while hi - lo > tol:
        m = (lo + hi) / 2
        if feasible(d, base + [make(m)]): hi = m
        else: lo = m
    return hi

def eps_min(d, base):
    v = L.min_share(d, base, lambda m: m.moved)
    return None if v is None else max(v, 0.0)

def analyse(d, truth, J):
    T = truth_as(truth)
    nfc = [L.NoFalseConfessions()]
    r = {}
    r["dim"] = d.dim
    r["BI_without_truth"] = feasible(d, L.blair_imai())
    r["eps_min_without_truth"] = eps_min(d, [L.NoLiars()] + nfc)
    r["BI_with_truth"] = feasible(d, L.blair_imai() + T)
    # pure stories
    r["eps_min_pureDE"] = eps_min(d, [L.NoLiars()] + nfc + T)                 # design effect only
    r["eps_min_DEdown"] = eps_min(d, [L.NoLiars(), L.DesignEffectSign("down")] + nfc + T)
    r["eps_min_DEup"] = eps_min(d, [L.NoLiars(), L.DesignEffectSign("up")] + nfc + T)
    r["delta_min_pureLiars"] = bisect_min(d, [L.NoDesignEffect()] + nfc + T, lambda x: L.LiarCap(x))
    r["delta_min_stratum"] = bisect_min(d, [L.NoDesignEffect()] + nfc + T, lambda x: L.LiarCap(x, "stratum"))
    r["gamma_min_pureFC"] = bisect_min(d, [L.NoDesignEffect(), L.NoLiars()] + T, lambda x: L.FalseConfessionCap(x))
    r["ceiling_liars_ok"] = feasible(d, [L.NoDesignEffect(), L.LiarsOnlyAt([J])] + nfc + T)
    r["floor_liars_ok"] = feasible(d, [L.NoDesignEffect(), L.LiarsOnlyAt([0])] + nfc + T)
    r["ceilfloor_liars_ok"] = feasible(d, [L.NoDesignEffect(), L.LiarsOnlyAt([0, J])] + nfc + T)
    r["liars_any_noDE_ok"] = feasible(d, [L.NoDesignEffect()] + nfc + T)
    r["FC_any_noDE_ok"] = feasible(d, [L.NoDesignEffect(), L.NoLiars()] + T)
    r["noFC_any_ok"] = feasible(d, nfc + T)          # some design effect and liars, no false confessions
    # frontier eps_min(delta), no false confessions
    r["frontier"] = {f"{x:g}": eps_min(d, [L.LiarCap(x)] + nfc + T) for x in (0, .05, .1, .2, .3, .5, 1.0)}
    # frontier allowing false confessions up to gamma (delta 0)
    r["frontier_fc"] = {f"{g:g}": eps_min(d, [L.NoLiars(), L.FalseConfessionCap(g)] + T) for g in (0, .02, .05, .1)}
    # excess demand of truth: eps_min with truth minus without
    a, b = r["eps_min_pureDE"], r["eps_min_without_truth"]
    r["truth_excess_eps"] = None if a is None or b is None else a - b
    return r

def boot(item, B=200, seed=1):
    rng = np.random.default_rng(seed)
    n0, n1 = np.array(item["n0"]), np.array(item["n1"])
    out = {"eps_pureDE": [], "delta_pureLiars": [], "gamma_pureFC": []}
    for b in range(B):
        m0 = rng.multinomial(n0.sum(), n0 / n0.sum()); m1 = rng.multinomial(n1.sum(), n1 / n1.sum())
        d = L.ListData(J=item["J"], n0=m0, n1=m1, affirmative=item["affirmative"])
        T = truth_as(item["truth"]); nfc = [L.NoFalseConfessions()]
        out["eps_pureDE"].append(eps_min(d, [L.NoLiars()] + nfc + T))
        out["delta_pureLiars"].append(bisect_min(d, [L.NoDesignEffect()] + nfc + T, lambda x: L.LiarCap(x), tol=1e-4))
        out["gamma_pureFC"].append(bisect_min(d, [L.NoDesignEffect(), L.NoLiars()] + T, lambda x: L.FalseConfessionCap(x), tol=1e-4))
    summ = {}
    for k, v in out.items():
        vv = np.array([np.nan if x is None else x for x in v], float)
        summ[k] = dict(q05=float(np.nanquantile(vv, .05)), q50=float(np.nanquantile(vv, .5)), q95=float(np.nanquantile(vv, .95)),
                       share_zero=float(np.mean(vv[~np.isnan(vv)] < 1e-4)), share_infeasible=float(np.mean(np.isnan(vv))))
    return summ

def means_analysis(x):
    """Crude mean-only demands, on the sensitive-trait scale. For turnout lists the sensitive trait is nonvoting."""
    if x["sens_scale"] == "turnout":
        est, tru = 1 - x["est"], 1 - x["truth"]
    else:
        est, tru = x["est"], x["truth"]
    gap = est - tru            # negative: list under truth (under-report of the trait)
    r = dict(trait_est=est, trait_truth=tru, gap=gap, z=None if not x.get("se") else gap / x["se"])
    if gap < 0:
        r["delta_min_noDE"] = -gap / tru                # liars among holders needed with no design effect
        r["gamma_min_noDE"] = None                      # false confessions cannot lower the estimate
    else:
        r["delta_min_noDE"] = None                      # liars cannot raise it
        r["gamma_min_noDE"] = gap / (1 - tru)
    r["eta_mean_DE"] = abs(gap)                         # mean design effect needed with no misreporting
    r["eps_TV_lower"] = abs(gap) / x["J"]               # each mover shifts the mean by at most J
    return r

if __name__ == "__main__":
    res = {}
    for it in VSET:
        d = L.ListData(J=it["J"], n0=it["n0"], n1=it["n1"], affirmative=it["affirmative"], key=it["key"])
        r = analyse(d, it["truth"], it["J"])
        r["truth"] = it["truth"]; r["truth_kind"] = it["truth_kind"]
        res[it["key"]] = r
        # population-truth version for Kuhn-Vivyan
        if it["key"].startswith("KV17"):
            gap = 0.102 if it["key"] == "KV17_NZ" else 0.107
            pt = d.dim + gap
            r2 = analyse(d, (pt, pt), it["J"]); r2["truth"] = (pt, pt); r2["truth_kind"] = "official population (list + reported gap)"
            res[it["key"] + "_pop"] = r2
    for it in VSET:
        res[it["key"]]["boot"] = boot(it)
    mres = {x["key"]: {**means_analysis(x), "truth_kind": x["truth_kind"], "graph": x["graph"]} for x in MEANS}
    json.dump({"counts": res, "means": mres}, open("results_validation.json", "w"), indent=1, default=float)
    def f(v):
        if v is None: return "  --  "
        if isinstance(v, bool): return "yes" if v else "no"
        return f"{v:6.3f}"
    print("key            DiM   truth      BI?  BI+T  epsDE  eDEdn  eDEup  dLiar dLstr  gFC   ceil floor c/f  noFC")
    for k, r in res.items():
        print(f"{k:13s} {f(r['dim'])} {r['truth'][0]:.3f}-{r['truth'][1]:.3f} {f(r['BI_without_truth']):4s} {f(r['BI_with_truth']):4s} "
              f"{f(r['eps_min_pureDE'])} {f(r['eps_min_DEdown'])} {f(r['eps_min_DEup'])} {f(r['delta_min_pureLiars'])} {f(r['delta_min_stratum'])} "
              f"{f(r['gamma_min_pureFC'])} {f(r['ceiling_liars_ok']):4s} {f(r['floor_liars_ok']):4s} {f(r['ceilfloor_liars_ok']):4s} {f(r['noFC_any_ok'])}")
    print("\nfrontier eps_min(delta), no false confessions")
    for k, r in res.items():
        print(f"{k:13s}", " ".join(f"{a}:{f(b)}" for a, b in r["frontier"].items()))
    print("\nfrontier eps_min(gamma), no liars")
    for k, r in res.items():
        print(f"{k:13s}", " ".join(f"{a}:{f(b)}" for a, b in r["frontier_fc"].items()), " eps_min no truth:", f(r["eps_min_without_truth"]))
    print("\nbootstrap (B=200)")
    for k, r in res.items():
        if "boot" in r:
            print(k, json.dumps({a: {c: round(v, 3) for c, v in b.items()} for a, b in r["boot"].items()}))
    print("\nmeans-only lists")
    for k, r in mres.items():
        print(k, {a: (round(v, 3) if isinstance(v, float) else v) for a, v in r.items()})
