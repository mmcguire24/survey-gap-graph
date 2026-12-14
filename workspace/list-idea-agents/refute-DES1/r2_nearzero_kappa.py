"""When the consistent-liar LP refutes kappa=0 (CE1-CE4), the agent's finite-sample procedure raises kappa to the
sample minimum. Here: population bounds at kappa = kappa_min + 0.001 (consistent liars) and break-even
misresponse rates. Also the closed-form bias identity:
  (muP - muM + 1)/2 = [E sP + E(1 - cM)]/2 + (E yP - E yM)/2.
"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import r1_counterexamples as R  # noqa
D = R.D
out = {}
cases = {"CE1 careless c=.10": R.base(c=0.10), "CE1b careless c=.10, 5% liars": R.base(c=0.10, liar=0.05),
         "CE2b T- deflation 6%, 5% liars": R.base(g=0.06, gdir=-1, liar=0.05),
         "CE3 attitude 20% neither": R.base(neither=0.2), "CE4 acquiescence a=.10": R.base(a=0.10)}
for name, rows in cases.items():
    q0, qP, qM, pi = R.pop(rows)
    km = D.mirror(4, None, qP, qM, 1, 0.1, 0, slack_min=True)
    b2 = D.mirror(4, None, qP, qM, 1, 0.1, km + 0.001)
    b3 = D.mirror(4, q0, qP, qM, 0.05, 0.1, km + 0.001)
    cov = lambda b: b is not None and b[0] - 1e-9 <= pi <= b[1] + 1e-9
    print(f"{name}: kappa_min={km:.4f}; 2-arm at kappa_min+.001 {D.fmt(b2)} covers={cov(b2)}; 3-arm {D.fmt(b3)} covers={cov(b3)}")
    out[name] = {"kappa_min": km, "m2": b2, "m3": b3, "covers2": cov(b2), "covers3": cov(b3)}
# break-even careless rate c* at which lower bound passes pi: c*(1-2pi)/2 = pi*l  (no DE, liar share l)
print("\nbreak-even careless-negation rate c* = 2*pi*l/(1-2pi):")
be = {}
for pi in (0.1, 0.3, 0.45):
    for l in (0.0, 0.05, 0.1):
        c = 2 * pi * l / (1 - 2 * pi); be[f"pi{pi}_l{l}"] = c
        print(f"  pi={pi} liars={l}: c*={c:.3f}")
out["breakeven_c"] = be
# break-even framing mean difference in control counts: |E yP - E yM| /2 must stay below pi*l (upward) or pi*(delta-l)/(1-delta)-ish
print("\nmirror-estimator bias per 0.01 of mean control-count difference between framings: 0.005;"
      " the kappa=0 set has width Es*delta/(1-delta) ~ 0.03, so a mean framing gap of ~0.06 control items moves the"
      " estimate by the whole width.")
json.dump(out, open(os.path.join(HERE, "r2_results.json"), "w"), indent=1,
          default=lambda o: None if o is None else float(o) if np.isscalar(o) else list(map(float, o)))
