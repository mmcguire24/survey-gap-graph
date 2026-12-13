# Run: python3 -I fp3_breakoff.py (needs fp3_xlp.py and the repo bounds engine). Printed 2026-12-13: see bottom of file.
"""FP3 re-check: treated-arm monotone breakoff in list experiments (32 lists, population plug-in).
(a) r_min (smallest breakoff share of everyone, free leaver types) that makes Blair-Imai fit, over eps_min, on the
    lists that refute Blair-Imai; whether r_min <= the observed arm-size deficit;
(b) median widening of population-prevalence bounds at eps_min with breakoff r <= .02 (free / holders) and .05 (holders);
(c) always-responder prevalence: Lee (2009) trimming bounds vs the sharp LP at exact r = .02/.05/.10, no design effect,
    no liars, on the lists consistent with Blair-Imai. Lee is computed here independently (trim control pmf).
No liars anywhere (liars with a design effect are held out)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp3_xlp as X  # noqa: E402

def stay(m): return m.vec((m.s == 0).astype(float))
ratio = {"AALL1": 2.0, "AALL2": 2.0}
rmin_ratio, ded_ok, wid = [], [], {"f02": [], "h02": [], "h05": []}
eps = {}
for k in X.LISTS:
    d = X.data(k); D = X.LISTS[k]
    n0, n1 = sum(D["n0"]), sum(D["n1"]) * ratio.get(k, 1.0); deficit = max(0.0, 1 - n1 / n0)
    e = X.min_of(d, X.moved, eps="free", liar=None, nofc=True); eps[k] = e
    if e > 1e-7:
        r = X.min_of(d, stay, eps=None, liar=None, nofc=True, attr=1.0)
        rmin_ratio.append(r / e); ded_ok.append((k, round(r, 3), round(deficit, 3), r <= deficit))
    b0 = X.bounds(d, eps=e + 1e-9, liar=None)
    for key, kw in (("f02", dict(attr=0.02)), ("h02", dict(attr=0.02, attr_holders=True)), ("h05", dict(attr=0.05, attr_holders=True))):
        b = X.bounds(d, eps=e + 1e-9, liar=None, **kw)
        wid[key].append((b[1] - b[0]) - (b0[1] - b0[0]))
print("lists refuting BI:", len(rmin_ratio), " median r_min/eps_min:", round(float(np.median(rmin_ratio)), 2))
print("rescued with r_min <= arm deficit:", [x for x in ded_ok if x[3]], " smallest r_min:", sorted(ded_ok, key=lambda x: x[1])[:3])
print("median widening vs eps_min bounds: r.02 free %.4f, r.02 holders %.4f, r.05 holders %.4f" % tuple(np.median(wid[k]) for k in ("f02", "h02", "h05")))

def lee(q0, q1, r):
    q0 = np.asarray(q0, float); m1 = np.arange(len(q1)) @ np.asarray(q1, float); keep = 1 - r
    def tm(order):
        acc = tot = 0.0
        for y in order:
            t = min(q0[y], keep - acc)
            if t <= 0: break
            tot += t * y; acc += t
        return tot / keep
    ys = np.arange(len(q0))
    return m1 - tm(ys[::-1]), m1 - tm(ys)    # keep the highest control counts -> lower bound

def lp_stayers(d, r):
    m = X.build(d, eps=None, liar=None, nofc=True, attr_exact=r)
    zs = m.vec(((m.z_t == 1) & (m.s == 1)).astype(float)) / (1 - r)
    lo, _ = m.solve(zs)
    if lo is None: return None
    hi, _ = m.solve(zs, maximize=True); return lo, hi

for r in (0.02, 0.05, 0.10):
    rat, cont, neg = [], True, 0
    for k in X.LISTS:
        if eps[k] > 1e-7: continue
        d = X.data(k); L_ = lee(d.q0, d.q1, r); P = lp_stayers(d, r)
        rat.append((P[1] - P[0]) / (L_[1] - L_[0])); cont &= L_[0] <= P[0] + 1e-9 and P[1] <= L_[1] + 1e-9
    print(f"r={r}: {len(rat)} BI-consistent lists, median LP/Lee width {np.median(rat):.3f}, Lee contains LP: {cont}")
# Printed 2026-12-13:
#   lists refuting BI: 15  median r_min/eps_min: 19.48 ; rescued with r_min <= deficit: [] ; smallest r_min MGJ15_1 .016, AMJ14_2 .064, AMJ14_1 .071
#   median widening: r.02 free 0.0758, r.02 holders 0.0580, r.05 holders 0.1229
#   r=.02/.05/.10: 17 lists, median LP/Lee 0.851 / 0.754 / 0.700, Lee contains LP: True
