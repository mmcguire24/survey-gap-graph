"""R4. Honest bounds when both arms have nonresponse with KNOWN answer rates t0, t1 (no monotonicity), no design
effect, no liars: types (y0,z,s0,s1). Population prevalence P(z=1). Compared with FP3's monotone LP. Applied to the
R3 exposure-avoidant DGP and to the 17 BI-consistent real lists with t0 = t1 = 0.98 (2% item nonresponse per arm)."""
import sys, json, numpy as np
sys.path.insert(0, "../f1-pairs")
import xlp
from scipy.optimize import linprog
exec(open("r3_ceiling_nr.py").read().split("def run")[0])   # dgp + constants

def b2(d, t0, t1):
    J = d.J
    T = [(y, z, s0, s1) for y in range(J + 1) for z in (0, 1) for s0 in (0, 1) for s1 in (0, 1)]
    Y, Z, S0, S1 = np.array(T).T; n = len(T); A, b = [], []
    for y in range(J + 1): A.append(((Y == y) & (S0 == 1)).astype(float)); b.append(t0 * d.q0[y])
    for y in range(J + 2): A.append(((Y + Z == y) & (S1 == 1)).astype(float)); b.append(t1 * d.q1[y])
    A.append(np.ones(n)); b.append(1)
    lo = linprog(Z.astype(float), A_eq=A, b_eq=b, bounds=[(0, None)] * n, method="highs")
    hi = linprog(-Z.astype(float), A_eq=A, b_eq=b, bounds=[(0, None)] * n, method="highs")
    return None if lo.status else (lo.fun, -hi.fun)

out = {}
for pp in (0.2, 0.5):
    q0, q1, P0, P1, pis, piall = dgp(lambda y, z: 1 - pp * (y == J), lambda y, z: 1 - pp * (y + z == J + 1))
    d = L.ListData(J, q0, q1, True); bb = b2(d, P0, P1)
    out[f"ceiling p={pp}"] = dict(t0=P0, t1=P1, bounds=bb, truth=piall, covers=bool(bb[0] <= piall <= bb[1]))
    print(f"ceiling-avoid p={pp}: t0={P0:.4f} t1={P1:.4f} two-sided bounds [{bb[0]:.3f},{bb[1]:.3f}] truth {piall:.3f}")
w2, wm = [], []
for k in xlp.LISTS:
    d = xlp.data(k)
    if xlp.min_of(d, xlp.moved, eps="free", liar=None, nofc=True) > 1e-9: continue
    bb = b2(d, .98, .98); w2.append(bb[1] - bb[0])
    bm = xlp.bounds(d, eps=None, liar=None, attr=0.02); wm.append(bm[1] - bm[0])
out["real_lists_2pct_each_arm"] = dict(median_width_two_sided=float(np.median(w2)), median_width_fp3_monotone_r02=float(np.median(wm)))
print(f"17 BI-consistent lists: median width two-sided 2%/arm {np.median(w2):.3f}   FP3 monotone r<=.02 {np.median(wm):.3f}")
json.dump(out, open("r4_results.json", "w"), indent=1, default=float)
