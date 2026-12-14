"""Idea P1: privacy-ordered liars. Where a truthful answer discloses more, lying is more rational.

Risk of a truthful holder with control count y: the likelihood ratio LR(y+1) = q0(y) / q0(y+1) of the report y+1
(pi-free; the ceiling y = J has LR = inf). Models:
  P_k  liars only in the k strata (by treated control count y1) whose truthful report is most disclosing
  A_k  liars only in the k least disclosing strata (placebo: same number of strata, wrong order)
  MON  liar RATE among holders nondecreasing in LR(y+1) (privacy-monotone; nests Li 2019, whose top stratum is
       the ceiling, and Blair-Imai's ceiling liars). Bilinear, so solved on a rate grid: inner (rates exactly on
       grid points) and outer (rates in grid cells whose indices are nondecreasing) approximations.
Fit: eps_min (smallest design-effect share that makes the model fit, no false confessions).
"""
import itertools, json
import numpy as np
from common import L, MAIN, data, lr


def risk_order(d):
    """Strata 0..J sorted from most to least disclosing truthful report (LR(y+1) descending)."""
    l = lr(d.q0)[1:]                     # LR of report y+1 for y = 0..J
    l = np.nan_to_num(l, nan=-1.0, posinf=1e18)
    return list(np.argsort(-l, kind="stable"))


def eps_min(d, extra):
    v = L.min_design_effect(d, [L.NoFalseConfessions()] + extra)
    return np.nan if v is None else v


def mon_models(d, order, levels=6, mode="inner"):
    """Yield builder functions adding the privacy-monotone rate constraints for each rate sequence."""
    h = 1.0 / (levels - 1)
    J = d.J
    for seq in itertools.combinations_with_replacement(range(levels - (mode == "outer")), J + 1):
        # seq is nondecreasing; most disclosing stratum gets the largest rate
        rates = dict(zip(order[::-1], seq))           # least disclosing -> smallest
        yield rates, h


class RateBox(L.Assumption):
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi                       # dict stratum -> rate bounds

    def apply(self, m):
        for y in range(m.J + 1):
            s = (m.y1 == y)
            m.add_le(m.liar * s - self.hi[y] * m.z * s)
            if self.lo[y] > 0:
                m.add_le(-m.liar * s + self.lo[y] * m.z * s)


def mon_bounds(d, extra, levels=6):
    """Upper bound and feasibility under privacy-monotone liar rates, inner and outer grid approximations."""
    order = risk_order(d)
    out = {}
    for mode in ("inner", "outer"):
        best_hi, best_lo, feas = -np.inf, np.inf, False
        for rates, h in mon_models(d, order, levels, mode):
            if mode == "inner":
                lo = {y: r * h for y, r in rates.items()}; hi = lo
            else:
                lo = {y: r * h for y, r in rates.items()}; hi = {y: (r + 1) * h for y, r in rates.items()}
            res = L.bounds(d, [L.NoFalseConfessions()] + extra + [RateBox(lo, hi)])
            if res.feasible:
                feas = True
                best_hi = max(best_hi, res.upper); best_lo = min(best_lo, res.lower)
        out[mode] = (best_lo, best_hi) if feas else None
    return out


def main():
    rows = []
    for k in MAIN:
        d = data(k); J = d.J
        order = risk_order(d)
        r = dict(key=k, J=J, order=[int(o) for o in order], ceiling_first=bool(order[0] == J))
        r["eps_none"] = eps_min(d, [L.NoLiars()])
        r["eps_any"] = eps_min(d, [])
        for kk in (1, 2):
            r[f"eps_P{kk}"] = eps_min(d, [L.LiarsOnlyAt(order[:kk])])
            r[f"eps_A{kk}"] = eps_min(d, [L.LiarsOnlyAt(order[-kk:])])
        # minimal liar share needed with no design effect, and its location
        m = L.build(d, [L.NoDesignEffect(), L.NoFalseConfessions()])
        v, x = m.solve(m.liar)
        r["liar_min_nodesign"] = None if v is None else float(v)
        if v is not None and v > 1e-9:
            # range of the riskiest-stratum share of the needed liar mass, holding total liars at the minimum
            m.add_le(m.liar, v + 1e-9)
            top = m.liar * np.isin(m.y1, order[:1])
            lo_, _ = m.solve(top); hi_, _ = m.solve(top, maximize=True)
            r["liar_min_top_share"] = (lo_ / v, hi_ / v)
        rows.append(r)
        print(f"{k:12s} J={J} order={r['order']} eps none {r['eps_none']:.4f} any {r['eps_any']:.4f} "
              f"P1 {r['eps_P1']:.4f} A1 {r['eps_A1']:.4f} P2 {r['eps_P2']:.4f} A2 {r['eps_A2']:.4f} "
              f"liar_min {r['liar_min_nodesign']}")
    inf_ = [r for r in rows if r["eps_none"] > r["eps_any"] + 1e-6]     # lists where liars help fit at all
    summ = {"n_lists": len(rows), "n_liars_help": len(inf_)}
    for kk in (1, 2):
        better = sum(r[f"eps_P{kk}"] < r[f"eps_A{kk}"] - 1e-6 for r in inf_)
        worse = sum(r[f"eps_P{kk}"] > r[f"eps_A{kk}"] + 1e-6 for r in inf_)
        summ[f"P{kk}_better_than_A{kk}"] = better; summ[f"P{kk}_worse"] = worse
        summ[f"mean_gain_P{kk}"] = float(np.mean([r["eps_none"] - r[f"eps_P{kk}"] for r in inf_])) if inf_ else None
        summ[f"mean_gain_A{kk}"] = float(np.mean([r["eps_none"] - r[f"eps_A{kk}"] for r in inf_])) if inf_ else None
    # sign test p-value for P1 vs A1
    from scipy.stats import binomtest
    for kk in (1, 2):
        n = summ[f"P{kk}_better_than_A{kk}"] + summ[f"P{kk}_worse"]
        summ[f"signtest_p_P{kk}"] = binomtest(summ[f"P{kk}_better_than_A{kk}"], n).pvalue if n else None
    print(json.dumps(summ, indent=1))

    # Mississippi: smallest design effect at which each model reaches the official NO share 0.653
    d = data("RIS16"); order = risk_order(d)
    print("\nMississippi (NO coding) risk order", order)
    miss = {}
    for name, extra in [("no liars", [L.NoLiars()]), ("P1", [L.LiarsOnlyAt(order[:1])]),
                        ("A1", [L.LiarsOnlyAt(order[-1:])]), ("P2", [L.LiarsOnlyAt(order[:2])]),
                        ("A2", [L.LiarsOnlyAt(order[-2:])]), ("anywhere", [])]:
        need = L.min_share(d, [L.NoFalseConfessions()] + extra + [L.PrevalenceAtLeast(0.653)], lambda m: m.moved)
        miss[name] = need
        print(f"  {name:9s} reaches 0.653 once eps >= {need:.4f}")
    # privacy-monotone rates vs Li on Mississippi and all lists at eps_min (+0.02 slack)
    print("\nPrivacy-monotone liar rates (grid 6 levels) vs Li 2019, upper bound, no design effect / eps_min")
    mon = {}
    for k in MAIN:
        d = data(k)
        e = L.min_design_effect(d) + 1e-6
        mb = mon_bounds(d, [L.DesignEffectTV(e)])
        li, lam = L.li2019(d)
        mon[k] = dict(eps=e, inner=mb["inner"], outer=mb["outer"], li_upper=(li.upper if li.feasible else None))
        print(f"  {k:12s} eps {e:.4f} MON inner {mb['inner']} outer {mb['outer']} Li {mon[k]['li_upper']}")
    json.dump(dict(rows=rows, summary=summ, mississippi=miss, monotone=mon),
              open("liars_results.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
