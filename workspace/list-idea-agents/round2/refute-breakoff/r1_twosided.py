"""R1. Is 'breakoff cannot explain Blair-Imai rejections' robust to two-sided differential nonresponse?
Types (y0, z, s0, s1) with no design effect, no liars, no false confessions. s_a = 1 if the respondent answers the
list in arm a. Observed control = types with s0=1 (normalized by t0), treated = s1=1 (normalized by t1).
Selection measure: P(s0=0) + P(s1=0), the sum of the two arms' nonresponse rates (monotone case: = r).
Variants: (i) monotone treated-only (s0=1 for all): reproduces r_min; (ii) two-sided, arms' answer rates equal
(t0 = t1: invisible in arm sizes); (iii) two-sided, free t0, t1."""
import sys, json, numpy as np
sys.path.insert(0, "../f1-pairs")
import xlp
from scipy.optimize import linprog

def rmin(d, mode):
    J = d.J
    T = [(y, z, s0, s1) for y in range(J + 1) for z in (0, 1) for s0 in (0, 1) for s1 in (0, 1)]
    nT = len(T); n = nT + 2  # + t0, t1
    A, b = [], []
    Y, Z, S0, S1 = np.array(T).T
    for y in range(J + 1):
        row = np.zeros(n); row[:nT] = (Y == y) & (S0 == 1); row[nT] = -d.q0[y]; A.append(row); b.append(0)
    for y in range(J + 2):
        row = np.zeros(n); row[:nT] = (Y + Z == y) & (S1 == 1); row[nT + 1] = -d.q1[y]; A.append(row); b.append(0)
    row = np.zeros(n); row[:nT] = 1; A.append(row); b.append(1)
    row = np.zeros(n); row[:nT] = S0 == 1; row[nT] = -1; A.append(row); b.append(0)
    row = np.zeros(n); row[:nT] = S1 == 1; row[nT + 1] = -1; A.append(row); b.append(0)
    bnds = [(0, None)] * nT + [(0, 1), (0, 1)]
    if mode == "monotone":
        for i in range(nT):
            if S0[i] == 0: bnds[i] = (0, 0)
    if mode == "equal":
        row = np.zeros(n); row[nT] = 1; row[nT + 1] = -1; A.append(row); b.append(0)
    c = np.zeros(n); c[:nT] = (S0 == 0).astype(float) + (S1 == 0)
    r = linprog(c, A_eq=np.array(A), b_eq=b, bounds=bnds, method="highs")
    return r.fun if r.status == 0 else None

out = {}
for k in xlp.LISTS:
    d = xlp.data(k)
    e = xlp.min_of(d, xlp.moved, eps="free", liar=None, nofc=True)
    if e < 1e-7: continue
    out[k] = dict(eps_min=e, mono=rmin(d, "monotone"), equal=rmin(d, "equal"), free=rmin(d, "free"))
    o = out[k]
    print(f"{k:11s} eps_min {e:.4f}  monotone {o['mono']:.4f}  two-sided equal-arms {o['equal']:.4f}  two-sided free {o['free']:.4f}")
for m in ("mono", "equal", "free"):
    print(m, "median ratio to eps_min", np.median([o[m] / o["eps_min"] for o in out.values()]),
          "median share", np.median([o[m] for o in out.values()]))
json.dump(out, open("r1_results.json", "w"), indent=1)
