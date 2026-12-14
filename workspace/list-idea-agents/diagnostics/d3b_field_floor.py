"""D3/D2 add-on: a field-level test of the floor cell that is valid at the least favourable null.
For each list, z_k = pihat(0,1) / se, where pi(0,1) = F0(0) - F1(0) in sensitive-aligned coding (excess treated
zeros make it negative). Under H0: pi(0,1) >= 0 in every list, each z_k is stochastically >= N(0,1) asymptotically
(least favourable at pi(0,1) = 0), arms independent across lists, so Stouffer S = sum z_k / sqrt(K) is
stochastically >= N(0,1): reject the field-level null if S < -1.645. Lists sharing a control arm are dependent; we
report all 31 and an independent subset of 28 (drop KCG97_2, MPY14_2, AALL2). Also the same for every other cell,
to show the floor cell is special (multiplicity: 2J cells).
"""
import json
import numpy as np
from scipy.stats import norm
from common import L, LISTS, KEYS31, data

def zcells(k):
    d = data(k); J = d.J
    n0, n1 = sum(LISTS[k]["n0"]), sum(LISTS[k]["n1"])
    F0, F1 = np.cumsum(d.q0), np.cumsum(d.q1)[:-1]
    a = F0[:J] - F1[:J]; va = F0[:J] * (1 - F0[:J]) / n0 + F1[:J] * (1 - F1[:J]) / n1
    b = F1[1:] - F0[:J]; vb = F1[1:] * (1 - F1[1:]) / n1 + F0[:J] * (1 - F0[:J]) / n0
    za, zb = a / np.sqrt(np.maximum(va, 1e-12)), b / np.sqrt(np.maximum(vb, 1e-12))
    # by position from the floor and from the ceiling (lists have J=3 or 4)
    return {"pi(0,1)": za[0], "pi(1,1)": za[1], "pi(J-1,1)": za[J - 1], "pi(1,0)": zb[0], "pi(J,0)": zb[J - 1]}

out = {}
for name, keys in (("all31", KEYS31), ("indep28", [k for k in KEYS31 if k not in ("KCG97_2", "MPY14_2", "AALL2")])):
    Z = {k: zcells(k) for k in keys}
    res = {}
    for cell in ("pi(0,1)", "pi(1,1)", "pi(J-1,1)", "pi(1,0)", "pi(J,0)"):
        z = np.array([Z[k][cell] for k in keys])
        S = z.sum() / np.sqrt(len(z))
        res[cell] = {"stouffer": float(S), "p_one_sided": float(norm.cdf(S)), "n_negative": int((z < 0).sum()),
                     "mean_z": float(z.mean())}
    out[name] = res
    print(name, json.dumps(res, indent=1))
z01 = {k: round(float(zcells(k)["pi(0,1)"]), 2) for k in KEYS31}
print("floor-cell z by list:", z01)
# leave-one-out: does the field result hinge on Mississippi?
keys = [k for k in KEYS31 if k not in ("KCG97_2", "MPY14_2", "AALL2", "RIS16")]
z = np.array([zcells(k)["pi(0,1)"] for k in keys]); S = z.sum() / np.sqrt(len(z))
print("indep27 without RIS16: S=%.3f p=%.4f" % (S, norm.cdf(S)))
out["indep27_noRIS16"] = {"stouffer": float(S), "p_one_sided": float(norm.cdf(S))}
out["z_floor"] = z01
json.dump(out, open("d3b_results.json", "w"), indent=1)
