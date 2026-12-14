"""A3-2: how an error in the benchmark, or a benchmark measured on a different population, changes what the
benchmark proves about the design effect. No liars and no false confessions throughout (only the design
effect is relaxed).

1. eps*(pi) = min P(y1 != y0) given the counts and prevalence pi. Proved: convex in pi (LP value in the
   right-hand side), and |eps*(pi + h) - eps*(pi)| <= |h| where both are finite (convert h of non-holders to
   holders, or back, each conversion moving at most one respondent). Computed: every linear piece has slope
   0 or +-1/m with m in 1..J (random instances J = 2..6 and all 31 datasets).
2. RIS16: the curve, its flat part (truths that demand nothing beyond the counts), the slope at the truth,
   the exact effect of a truth error of h points.
(Part 3 withheld.)
"""
import sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa
from scipy.optimize import linprog


def eps_star_q(q0, q1, pi, J):
    T = [(y0, y1, z) for y0 in range(J + 1) for y1 in range(J + 1) for z in (0, 1)]
    A, b = [], []
    for y in range(J + 1):
        A.append([1.0 * (t[0] == y) for t in T]); b.append(q0[y])
    for y in range(J + 2):
        A.append([1.0 * (t[1] + t[2] == y) for t in T]); b.append(q1[y])
    A.append([1.0 * t[2] for t in T]); b.append(pi)
    r = linprog([1.0 * (t[0] != t[1]) for t in T], A_eq=np.array(A), b_eq=b, bounds=[(0, None)] * len(T),
                method="highs")
    return r.fun if r.status == 0 else None


def slope_audit(curves, J_of):
    """curves: {name: (grid, values)}. Returns counts of linear pieces, slope set, violations."""
    n = bad = lip = conv = 0
    seen = set()
    for name, (g, v) in curves.items():
        J = J_of[name]
        for i in range(1, len(g) - 1):
            if None in (v[i - 1], v[i], v[i + 1]):
                continue
            s1 = (v[i] - v[i - 1]) / (g[i] - g[i - 1]); s2 = (v[i + 1] - v[i]) / (g[i + 1] - g[i])
            conv += s2 < s1 - 1e-7
            lip += abs(s1) > 1 + 1e-7
            if abs(s1 - s2) < 1e-7:
                n += 1
                f = Fraction(s1).limit_denominator(60)
                ok = abs(float(f) - s1) < 1e-6 and (f == 0 or (abs(f.numerator) == 1 and f.denominator <= J))
                bad += not ok
                seen.add(str(f))
    return dict(linear_pieces=n, slopes_outside_0_or_pm1_over_m=bad, lipschitz_violations=lip,
                convexity_violations=conv, slopes_seen=sorted(seen, key=lambda s: float(Fraction(s))))


with Run(__file__, data=[LISTS], seed=11, root=RESULTS) as run:
    out = {}
    # 1a. random instances
    rng = np.random.default_rng(11)
    curves, Jof = {}, {}
    for J in (2, 3, 4, 5, 6):
        for it in range(60):
            q0 = rng.dirichlet(np.ones(J + 1)); q1 = rng.dirichlet(np.ones(J + 2))
            g = np.linspace(0, 1, 101)
            curves[f"rand{J}_{it}"] = (g, [eps_star_q(q0, q1, p, J) for p in g]); Jof[f"rand{J}_{it}"] = J
    out["random_instances"] = dict(n=len(curves), **slope_audit(curves, Jof))
    # 1b. real datasets
    curves, Jof = {}, {}
    for key in D.datasets():
        d = D.load(key, "engine")
        g = np.linspace(0, 1, 101)
        curves[key] = (g, [eps_star(d, p) for p in g]); Jof[key] = d.J
    out["datasets"] = dict(n=len(curves), **slope_audit(curves, Jof))

    # 2. RIS16
    d = D.load("RIS16", "engine"); raw = D.load("RIS16", "raw"); pis = raw["truth"]
    em = L.min_design_effect(d, MISREPORT_FREE)
    def hi(e):
        return L.bounds(d, MISREPORT_FREE + [L.DesignEffectTV(e)])
    flat = hi(em * (1 + 1e-9))
    e0 = eps_star(d, pis)
    h = 1e-4
    sl_right = (eps_star(d, pis + h) - e0) / h
    sl_left = (e0 - eps_star(d, pis - h)) / h
    g = np.round(np.arange(0.0, 1.0001, 0.001), 6)
    vals = [eps_star(d, p) for p in g]
    # breakpoints of the curve on the grid (slope changes)
    bps = []
    for i in range(1, len(g) - 1):
        if vals[i - 1] is None or vals[i + 1] is None:
            continue
        s1 = (vals[i] - vals[i - 1]) / 0.001; s2 = (vals[i + 1] - vals[i]) / 0.001
        if abs(s2 - s1) > 1e-6:
            bps.append(dict(pi=float(g[i]), slope_left=str(Fraction(s1).limit_denominator(12)),
                            slope_right=str(Fraction(s2).limit_denominator(12))))
    errs = {f"{dh:+.2f}": dict(pi=pis + dh, eps=eps_star(d, pis + dh), change=eps_star(d, pis + dh) - e0,
                               change_share_of_eps=(eps_star(d, pis + dh) - e0) / e0)
            for dh in (-0.05, -0.03, -0.01, 0.01, 0.03, 0.05)}
    out["RIS16"] = dict(truth=pis, eps_min_counts=em, eps_star_truth=e0,
                        flat_region=[flat.lower, flat.upper], slope_left=sl_left, slope_right=sl_right,
                        breakpoints_on_grid_0001=bps, truth_error=errs)
    run.save("benchmark_error.json", out)
    print(json.dumps(out, indent=1, default=float))
