"""R2. Fairer Lee comparison. (a) Lee intersected with [0,1] (a prevalence is in [0,1]; costless).
(b) Lee + per-person effect in {0,1} via closed-form CDF constraints (Lee trimming + Blair-Imai stochastic order
F1(y) <= G(y) <= F1(y+1) on the always-responders' control CDF G): a 2-line LP over G, i.e. known 'Lee + monotone
treatment response + bounded effect' style refinement. Check that it equals the xlp type LP (so the type LP adds
nothing beyond Lee + the BI stochastic-order constraints)."""
import sys, json, numpy as np
sys.path.insert(0, "../f1-pairs")
import xlp
from scipy.optimize import linprog
sys.argv = ["x"]
import importlib.util
spec = importlib.util.spec_from_file_location("e3b", "../f1-pairs/e3b_lee.py")
# re-implement the two helpers instead of importing (e3b runs on import)
def trimmed_mean(q, frac, from_top):
    q = np.array(q, float); y = np.arange(len(q)); keep = 1 - frac
    order = y if from_top else y[::-1]; acc = tot = 0.0
    for v in order:
        take = min(q[v], keep - acc)
        if take <= 0: break
        tot += take * v; acc += take
    return tot / keep

def lp_stayers(d, r):
    m = xlp.build(d, attr_exact=r, eps=None, liar=None, nofc=True)
    zs = m.vec(((m.z_t == 1) & (m.s == 1)).astype(float)) / (1 - r)
    lo, _ = m.solve(zs)
    if lo is None: return None
    return lo, m.solve(zs, maximize=True)[0]

def lee_cdf(d, r):
    """bounds on m1 - E[G], G = AO control pmf: 0<=G<=q0/(1-r), sum 1, F1(y)<=CDF_G(y)<=F1(y+1)."""
    J = d.J; q0 = np.array(d.q0); q1 = np.array(d.q1); F1 = np.cumsum(q1)
    A_ub, b_ub = [], []
    for y in range(J + 1):
        row = np.zeros(J + 1); row[:y + 1] = 1
        A_ub.append(-row); b_ub.append(-F1[y])        # CDF_G(y) >= F1(y)
        A_ub.append(row); b_ub.append(F1[y + 1] if y + 1 <= J else 1)  # CDF_G(y) <= F1(y+1)
    bnds = [(0, q0[y] / (1 - r)) for y in range(J + 1)]
    c = np.arange(J + 1, dtype=float); m1 = np.arange(J + 2) @ q1
    lo = linprog(-c, A_ub=A_ub, b_ub=b_ub, A_eq=[np.ones(J + 1)], b_eq=[1], bounds=bnds, method="highs")
    hi = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=[np.ones(J + 1)], b_eq=[1], bounds=bnds, method="highs")
    if lo.status != 0: return None
    return m1 + lo.fun, m1 - hi.fun

out = {}
for r in (0.02, 0.05, 0.10):
    rows = []
    for k in xlp.LISTS:
        d = xlp.data(k)
        if xlp.min_of(d, xlp.moved, eps="free", liar=None, nofc=True) > 1e-9: continue
        m1 = np.arange(d.J + 2) @ d.q1
        lee = (m1 - trimmed_mean(d.q0, r, False), m1 - trimmed_mean(d.q0, r, True))
        leec = (max(lee[0], 0), min(lee[1], 1))
        lp = lp_stayers(d, r); cf = lee_cdf(d, r)
        rows.append(dict(list=k, J=d.J, lee=lee, lee_clip=leec, lp=lp, lee_cdf=cf))
    w = lambda b: b[1] - b[0]
    rat = np.array([w(x["lp"]) / w(x["lee"]) for x in rows])
    ratc = np.array([w(x["lp"]) / w(x["lee_clip"]) for x in rows])
    diff = max(max(abs(x["lp"][0] - x["lee_cdf"][0]), abs(x["lp"][1] - x["lee_cdf"][1])) for x in rows)
    # where does the LP tighten: lower or upper end?
    gain_lo = np.median([x["lp"][0] - x["lee_clip"][0] for x in rows]); gain_hi = np.median([x["lee_clip"][1] - x["lp"][1] for x in rows])
    out[str(r)] = dict(n=len(rows), median_ratio_vs_lee=float(np.median(rat)), median_ratio_vs_lee_clipped=float(np.median(ratc)),
                       max_abs_diff_typeLP_vs_cdfLP=float(diff), median_gain_lower=float(gain_lo), median_gain_upper=float(gain_hi),
                       rows=rows)
    print(f"r={r}: n={len(rows)} LP/Lee {np.median(rat):.3f}  LP/Lee-clipped {np.median(ratc):.3f}  type-LP vs CDF-LP max diff {diff:.2e}"
          f"  median gain at lower {gain_lo:.4f} upper {gain_hi:.4f}")
json.dump(out, open("r2_results.json", "w"), indent=1, default=float)
