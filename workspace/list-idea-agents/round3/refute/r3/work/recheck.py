"""Re-check flagged slopes with tighter dual tolerance and one-sided finite differences (primal LP)."""
import sys, os, json, glob
sys.argv = [sys.argv[0]]
import numpy as np
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "indep.py")).read().split("with Run(")[0])
rng = np.random.default_rng(2026)
res = dict(instances=0, evals=0, flagged_loose=0, still_outside=[], seen=set())
def fd(q0, q1, p, J, side, h):
    f0 = primal(q0, q1, p, J)[0]; f1 = primal(q0, q1, p + side * h, J)[0]
    return None if f1 is None or f0 is None else side * (f1 - f0) / h
for J_ in (2, 3, 4, 5, 6):
    for kind in ("dir1", "dir01", "tiny_n", "sparse_types"):
        for it in range(40):
            q0_, q1_, pi0 = gen(rng, J_, kind)
            lo_d, hi_d = q1_[J_ + 1], 1 - q1_[0]
            res["instances"] += 1
            if hi_d - lo_d > 1e-6:
                [primal(q0_, q1_, p, J_) for p in (lo_d + 1e-7, hi_d - 1e-7)]
                [rng.random() for _ in ()]
            if hi_d <= lo_d + 1e-9: continue
            pts = list(rng.uniform(lo_d, hi_d, 6)) + ([pi0] if pi0 is not None else [])
            for p in pts:
                V_, l_, r_ = dual_slopes(q0_, q1_, p, J_, tol=1e-12)
                if V_ is None: continue
                for side, s in ((-1, l_), (1, r_)):
                    if s is None: continue
                    res["evals"] += 1
                    ok, fs = in_set(s, J_, tol=1e-5)
                    if ok:
                        res["seen"].add(fs); continue
                    res["flagged_loose"] += 1
                    # one-sided finite differences at decreasing h, staying in the domain
                    room = (hi_d - p) if side > 0 else (p - lo_d)
                    fds = [fd(q0_, q1_, p, J_, side, h) for h in (1e-4, 1e-5, 1e-6) if h < room]
                    good = [in_set(x, J_, tol=1e-4) for x in fds if x is not None]
                    if not any(g[0] for g in good):
                        res["still_outside"].append(dict(J=J_, kind=kind, pi=p, room=room, dual=s, fd=fds, q0=list(q0_), q1=list(q1_)))
                    else:
                        res["seen"].add([g[1] for g in good if g[0]][-1])
res["seen"] = sorted(res["seen"], key=lambda s: float(Fraction(s)))
res["n_still_outside"] = len(res["still_outside"])
print(json.dumps(res, indent=1, default=str)[:4000])
