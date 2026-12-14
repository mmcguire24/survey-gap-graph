"""E2. Differences and RATIOS of prevalence across independent samples (subgroups, waves) under common vs
group-specific misreporting.

Two groups g = 0, 1, each with its own control and treated arm. Types (g, y0, y1, z, w), shares within each group sum
to one. No false confessions; P_g(y1 != y0) <= eps in each group.
Misreporting models for liars:
  specific : P_g(w=1 | z=1) <= delta for each g separately (group-specific)
  common   : P_0(w=1|z=1) = P_1(w=1|z=1) = r for some r in [0, delta]  (proportional under-reporting; grid over r)
Design-effect link: none, or common mean shift E_0[y1-y0] = E_1[y1-y0] (kappa_m = 0).
Estimands: pi_0 - pi_1 and pi_0 / pi_1 (ratio by bisection on t: pi_0 - t pi_1 >= 0 is linear).
Closed form checked: with common r and E_g[y1 - y0] = 0 for both groups, pi_0/pi_1 = DiM_0/DiM_1 for every r < 1
(the epidemiology result that a risk ratio survives non-differential sensitivity with perfect specificity).
Run: python e2_groups.py ; writes e2_results.json
"""
import json, os
import numpy as np
from mlp import MModel, shares, bisect

PAIRS = [("KCG97_2", "KCG97_1"), ("MPY14_1", "MPY14_2"), ("AALL1", "AALL2"), ("LPS16_1", "LPS16_2"),
         ("MGJ15_2", "MGJ15_1"), ("FGMR16_1", "FGMR16_2")]
RG = 21


def build(J, Q, eps, liar, delta, r=None, meanlink=False, demean=None):
    R = range(J + 1)
    m = MModel(["g", "y0", "y1", "z", "w"], [(0, 1), R, R, (0, 1), (0, 1)])
    g, y0, y1, z, w = (m[k] for k in m.names)
    for gi, (q0, q1) in enumerate(Q):
        G = (g == gi)
        m.observe_rows([(G & (y0 == c)) for c in range(J + 1)], q0)
        m.observe_rows([(G & (y1 + (z ^ w) == c)) for c in range(J + 2)], q1)
        m.le(G & (y1 != y0), eps)
        L = (G & (z == 1) & (w == 1)).astype(float); Z = (G & (z == 1)).astype(float)
        if liar == "specific":
            m.le(L - delta * Z)
        else:
            m.eq(L - r * Z)
        if demean is not None:            # |E_g[y1 - y0]| <= demean
            d = G * (y1 - y0)
            m.le(d, demean); m.le(-d, demean)
    m.kill((z == 0) & (w == 1))
    if meanlink:
        m.eq((g == 0) * (y1 - y0) - (g == 1) * (y1 - y0))
    p0, p1 = ((g == 0) & (z == 1)).astype(float), ((g == 1) & (z == 1)).astype(float)
    return m, p0, p1


def rgrid(liar, delta):
    return [None] if liar == "specific" else list(np.linspace(0, delta, RG))


def diff(J, Q, eps, liar, delta, **kw):
    lo, hi = np.inf, -np.inf
    for r in rgrid(liar, delta):
        m, p0, p1 = build(J, Q, eps, liar, delta, r, **kw)
        rr = m.range(p0 - p1)
        if rr:
            lo, hi = min(lo, rr[0]), max(hi, rr[1])
    return None if lo == np.inf else (lo, hi)


def ratio(J, Q, eps, liar, delta, tmax=50.0, **kw):
    lo, hi, any_ = np.inf, -np.inf, False
    for r in rgrid(liar, delta):
        m, p0, p1 = build(J, Q, eps, liar, delta, r, **kw)
        if m.solve(p0)[0] is None:
            continue
        any_ = True
        if m.solve(p1)[0] <= 1e-9:       # pi_1 can be 0: ratio unbounded above
            hi = np.inf
        t_lo = bisect(lambda t: m.solve(p0 - t * p1)[0] >= -1e-10, 0.0, tmax, tol=1e-4)
        t_hi = bisect(lambda t: m.solve(p0 - t * p1, maximize=True)[0] > 1e-10, 0.0, tmax, tol=1e-4)
        lo = min(lo, t_lo if t_lo is not None else 0.0)
        hi = max(hi, np.inf if t_hi in (None,) else t_hi)
    return (lo, hi) if any_ else None


def fmt(r, nd=3):
    return "refuted" if r is None else f"[{r[0]:.{nd}f},{r[1]:.{nd}f}]"


def simulate(seed=1):
    """Two waves. Wave 0: pi = .40, wave 1: pi = .30; liar rate .20 in both (proportional under-reporting);
    J = 4 independent Bernoulli control items; design effect: 3% of holders drop an item in both waves."""
    rng = np.random.default_rng(seed)
    Q, pis = [], []
    for pi in (.40, .30):
        N = 400_000
        y0 = (rng.random((N, 4)) < [.3, .5, .6, .4]).sum(1)
        z = (rng.random(N) < pi).astype(int)
        y1 = y0 - ((z == 1) & (rng.random(N) < .03) & (y0 > 0))
        w = (z == 1) & (rng.random(N) < .20)
        Q.append((np.bincount(y0, minlength=5) / N, np.bincount(y1 + (z ^ w), minlength=6) / N)); pis.append(z.mean())
    return 4, Q, pis


def main():
    out = {}
    cases = []
    for a, b in PAIRS:
        J, q0a, q1a = shares(a); _, q0b, q1b = shares(b)
        cases.append((f"{a}|{b}", J, [(q0a, q1a), (q0b, q1b)], None))
    J, Q, pis = simulate()
    cases.append(("SIM_wave0|SIM_wave1", J, Q, pis))
    for name, J, Q, truth in cases:
        dims = [np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0 for q0, q1 in Q]
        res = {"DiM": dims, "DiM_ratio": dims[0] / dims[1] if dims[1] > 0 else None}
        print(f"\n{name}: DiM {dims[0]:.4f} vs {dims[1]:.4f}; DiM ratio {res['DiM_ratio']}"
              + (f"; truth pi {truth[0]:.4f}, {truth[1]:.4f}, ratio {truth[0]/truth[1]:.4f}" if truth else ""))
        for eps, delta in ((0.0, 0.25), (0.0, 0.5), (0.025, 0.25), (0.05, 0.25)):
            row = {}
            for liar in ("specific", "common"):
                row[f"diff_{liar}"] = diff(J, Q, eps, liar, delta)
                row[f"ratio_{liar}"] = ratio(J, Q, eps, liar, delta)
            row["diff_common_meanlink"] = diff(J, Q, eps, "common", delta, meanlink=True)
            row["ratio_common_meanlink"] = ratio(J, Q, eps, "common", delta, meanlink=True)
            res[f"eps{eps}_d{delta}"] = row
            print(f"  eps {eps} delta {delta}: diff specific {fmt(row['diff_specific'])} common "
                  f"{fmt(row['diff_common'])} common+meanlink {fmt(row['diff_common_meanlink'])} | ratio specific "
                  f"{fmt(row['ratio_specific'],2)} common {fmt(row['ratio_common'],2)} common+meanlink "
                  f"{fmt(row['ratio_common_meanlink'],2)}")
        out[name] = res
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "e2_results.json"), "w"),
              indent=1, default=str)


if __name__ == "__main__":
    main()
