"""R5. Mississippi personhood list (RIS16): Rosenfeld, Imai and Shapiro (2016) report list item nonresponse of 1.5%
(control, n=686) and 2.6% (treatment, n=666). The engine's counts (676, 643) are the answerers. Is the Blair-Imai model
(no design effect, no liars) consistent with the data once SELECTIVE nonresponse at exactly these arm rates is
allowed? (a) monotone treated-only (FP3): r = 1 - .974/.985; (b) two-sided at the observed rates, no monotonicity;
(c) two-sided but monotone at the individual level (s1 <= s0). Also bounds on population prevalence in (b), (c),
and the official truth (NO share among voters, 0.653 per FP2 notes; here we only report bounds)."""
import sys, json, numpy as np
sys.path.insert(0, "../f1-pairs")
import xlp
from scipy.optimize import linprog

def model(d, t0, t1, monotone=False):
    J = d.J
    T = [(y, z, s0, s1) for y in range(J + 1) for z in (0, 1) for s0 in (0, 1) for s1 in (0, 1)]
    Y, Z, S0, S1 = np.array(T).T; n = len(T); A, b = [], []
    for y in range(J + 1): A.append(((Y == y) & (S0 == 1)).astype(float)); b.append(t0 * d.q0[y])
    for y in range(J + 2): A.append(((Y + Z == y) & (S1 == 1)).astype(float)); b.append(t1 * d.q1[y])
    A.append(np.ones(n)); b.append(1)
    bnds = [(0, 0) if (monotone and S1[i] > S0[i]) else (0, None) for i in range(n)]
    lo = linprog(Z.astype(float), A_eq=A, b_eq=b, bounds=bnds, method="highs")
    if lo.status: return None
    hi = linprog(-Z.astype(float), A_eq=A, b_eq=b, bounds=bnds, method="highs")
    return lo.fun, -hi.fun

out = {}
for key in ("RIS16", "RIS16_yes"):
    d = xlp.data(key)
    t0, t1 = 1 - .015, 1 - .026
    r = 1 - t1 / t0
    a = xlp.bounds(d, eps=None, liar=None, attr_exact=r)
    b = model(d, t0, t1); c = model(d, t0, t1, monotone=True)
    # smallest common scaling k of the two observed rates that makes two-sided BI fit
    ks = [k for k in np.linspace(0, 2, 201) if model(d, 1 - .015 * k, 1 - .026 * k) is not None]
    out[key] = dict(r_monotone=r, fp3_monotone=a, two_sided=b, two_sided_monotone=c, min_scale_of_observed_rates=ks[0] if ks else None)
    print(key, json.dumps(out[key], default=float))
json.dump(out, open("r5_results.json", "w"), indent=1, default=float)
