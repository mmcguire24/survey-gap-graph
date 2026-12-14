"""D1 supplement: the mirror arm with NO assumption beyond the standard one (kappa = 2 eps is implied by the triangle
inequality P(yP != yM) <= P(yP != y0) + P(yM != y0)), and the width as kappa grows. Also the power of the mean
design-effect test the three-arm mirror design gives: dhat = (muP + muM - 1)/2 - mu0.

    python d1_free.py
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import d1_mirror as D  # noqa

out = {}
for name, kw in {"no design effect, 5% liars": dict(dfl=0.0), "deflation 4%, 5% liars": dict(dfl=0.04)}.items():
    q0, qP, qM, qL, pi = D.population(4, D.synthetic(**kw))
    st = D.standard(4, q0, qP, 0.05, 0.1)
    row = {"standard": st}
    print(f"{name}: standard {D.fmt(st)}")
    for k in (0.0, 0.01, 0.02, 0.03, 0.05, 0.075, 0.1):
        b = D.mirror(4, q0, qP, qM, 0.05, 0.1, k); row[k] = b
        print(f"  mirror3 kappa={k:.3f} {D.fmt(b)}")
    out[name] = row
# design-effect test power, N = 1500 split in thirds, deflation 4%
rng = np.random.default_rng(3); sh = D.synthetic(dfl=0.04)
q0, qP, qM, qL, pi = D.population(4, sh)
true = (qP @ np.arange(6) + qM @ np.arange(6) - 1) / 2 - q0 @ np.arange(5)
est = []
for _ in range(2000):
    c0 = rng.choice(5, 500, p=q0); cP = rng.choice(6, 500, p=qP); cM = rng.choice(6, 500, p=qM)
    est.append((cP.mean() + cM.mean() - 1) / 2 - c0.mean())
est = np.array(est); se = est.std()
power = np.mean(np.abs(est / se) > 1.96)
out["de_test"] = {"true_mean_shift": float(true), "sd": float(se), "power_5pct": float(power)}
print("mean design-effect test (N=1500):", out["de_test"])
json.dump(out, open(os.path.join(HERE, "d1_free_results.json"), "w"), indent=1, default=lambda o: o if o is None else float(o) if np.isscalar(o) else list(o))
