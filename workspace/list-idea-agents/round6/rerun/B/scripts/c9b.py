# C9 retry for configs where damped iteration (0.5) cycled: smaller damping, keep only converged runs (resid<1e-9).
import numpy as np, json
from c9 import designs, solve, M  # re-runs c9 main loop on import is avoided below
from common import save, B
rng = np.random.default_rng(99)
out=[]; wins=0; nconv_fail=0
for pi in [0.1,0.2,0.4]:
  for J in [3,6]:
    for tmax in [0.25,0.5,1.0]:
      rec=dict(pi=pi,J=J,tmax=tmax)
      for name,q in zip(["binom","geom"], designs(pi,J)):
        shares=[]; bad=0
        for s in range(20):
          a0 = rng.uniform(0,1,M) if s>0 else np.zeros(M)
          a,r = solve(q,pi,tmax,a0,damp=0.02,it=200000)
          if r<1e-9: shares.append(float(q@a))
          else: bad+=1
        rec[name]=dict(n_conv=len(shares), share_min=min(shares) if shares else None, share_max=max(shares) if shares else None)
        nconv_fail+=bad
      rec["binom_lower"]= (rec["binom"]["share_max"] is not None and rec["geom"]["share_min"] is not None and rec["binom"]["share_max"]<rec["geom"]["share_min"])
      wins+=rec["binom_lower"]; out.append(rec)
      print(pi,J,tmax,rec["binom"],rec["geom"],rec["binom_lower"])
print("wins",wins,"nonconverged runs",nconv_fail)
json.dump(out,open(B+"/c9_rows_damp002.json","w"),indent=1)
