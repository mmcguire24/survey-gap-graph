"""Known-answer tests (refuter r2)."""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
out = []
keys = D.datasets()
feas = [k for k in keys if min(L.blair_imai_shares(D.load(k, "engine")).values()) >= 0]
print("BI-feasible datasets:", feas)
for k in feas[:3]:
    d = D.load(k, "engine")
    tr = L.type_ranges(d, L.blair_imai()); bi = L.blair_imai_shares(d)
    err = max(max(abs(tr[c][0]-bi[c]), abs(tr[c][1]-bi[c])) for c in bi)
    out.append(dict(name=f"blair_imai type_ranges == blair_imai_shares ({k})", passed=bool(err < 1e-7), detail=f"max abs diff {err:.2e}"))
# Li 2019 by hand: lambda = q1-liar max in top stratum. Under NoDesignEffect + NoFalseConfessions, in top stratum y1=J:
# holders with y0=J: pi(J,1) = F0(J)-F1(J)... hand formula: truthful top holders = q1[J+1]; max liars at y=J = share of
# (y0=J, z=1) not observed -> bounded by q1[J] - (q0[J] - q1[J+1] - liars)?  Use Li (2019) eq: liars at top
#   L_J <= q0(J) - q1(J+1)  (all control-J people not seen at J+1 can be liars) and also <= q1(J) (they show at J).
# lambda = L / (L + q1(J+1)).  Bounds: pi in [DiM, DiM + sum_y lambda/(1-lambda) * h_y] computed by stratum cap.
for k in feas[:2]:
    d = D.load(k, "engine"); J = d.J; q0, q1 = d.q0, d.q1
    res, lam = L.li2019(d)
    Lmax = min(q0[J] - q1[J + 1], q1[J]) if q0[J] - q1[J+1] > 0 else 0.0
    # with z-holders at J truthful = q1[J+1]; liars <= q0[J]-q1[J+1] (control J people who are holders lying,
    # must appear at J in treatment) ; also nonholders at J >= 0 -> liars <= q1[J] - nonholders... take min
    lam_hand = Lmax / (Lmax + q1[J + 1])
    # lower bound under lying = DiM (liars only raise pi); upper bound: in each stratum y1=y, truthful holders h_y = BI pi(y,1)
    # for y<J... the stratum cap gives pi_upper = sum_y h_y/(1-lam) capped by stratum size.
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    h = [F0[y] - F1[y] for y in range(J + 1)]          # truthful holders by y0 (=y1) stratum
    size = list(q0)
    up = sum(min(h[y] / (1 - lam_hand), size[y]) for y in range(J + 1))
    out.append(dict(name=f"li2019 vs hand ({k})", passed=bool(abs(lam - lam_hand) < 1e-6 and abs(res.lower - d.dim) < 1e-6 and abs(res.upper - up) < 1e-6),
                    detail=f"lambda engine {lam:.6f} hand {lam_hand:.6f}; lower engine {res.lower:.6f} DiM {d.dim:.6f}; upper engine {res.upper:.6f} hand {up:.6f}"))
# coding
a, b = D.load("RIS16", "engine"), D.load("RIS16_yes", "engine")
out.append(dict(name="RIS16 + RIS16_yes DiM = 1", passed=bool(abs(a.dim + b.dim - 1) < 1e-9), detail=f"{a.dim:.6f} + {b.dim:.6f} = {a.dim + b.dim:.9f}"))
raw = D.load("RIS16", "raw")
print("RIS16 affirmative", raw.get("affirmative"), " RIS16_yes affirmative", D.load("RIS16_yes","raw").get("affirmative"))
n0r, n1r = np.array(raw["n0"], float), np.array(raw["n1"], float)
if not raw.get("affirmative", True):
    ok = np.allclose(a.q0, n0r[::-1] / n0r.sum()) and np.allclose(a.q1, n1r[::-1] / n1r.sum())
    out.append(dict(name="RIS16 engine == hand-mirrored raw", passed=bool(ok), detail="q0, q1 equal reversed raw shares"))
# eps_min and its widened LCB must be coding-invariant (mirror maps moved to moved; NoLiars<->NoFC both imposed)
rng = np.random.default_rng(1)
na0, na1 = np.asarray(D.load("RIS16","raw")["n0"]), np.asarray(D.load("RIS16","raw")["n1"])
e1 = infer.eps_min_fast(a.q0, a.q1); e2 = infer.eps_min_fast(b.q0, b.q1)
out.append(dict(name="eps_min coding-invariant RIS16 vs RIS16_yes", passed=bool(abs(e1-e2) < 1e-12), detail=f"{e1:.6f} vs {e2:.6f}"))
out.append(dict(name="m15_summary.csv / bounds/validate.py", passed=None, detail="not available in sandbox/bounds (only listlp.py and data/lists.json); Li 2019 checked by hand instead"))
for o in out: print(o)
json.dump(out, open(os.path.join(HERE, "kat.json"), "w"), indent=1)
