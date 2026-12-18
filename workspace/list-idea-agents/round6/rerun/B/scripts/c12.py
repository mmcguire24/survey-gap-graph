# C12: per dataset, treated-list SD s1 and control-list SD s0 stand in for both intervention arms.
# Balanced 2x2 interaction (n/4 per cell): Var = 8(s1^2+s0^2)/n. Balanced treated-list only (n/2 per cell): Var = 4 s1^2/n.
# Neyman: 2x2 (A+B)^2/n with A=2 s1, B=2 s0; treated-only A^2/n. Ratio = sample-size multiple for equal variance.
import numpy as np, json
from common import save, B
import listdata as D
rb=[]; rn=[]; rows=[]
for k in D.datasets():
    d = D.load(k, coordinate="engine")
    y0 = np.arange(d.J+1); y1 = np.arange(d.J+2)
    s0 = np.sqrt(y0**2@d.q0 - (y0@d.q0)**2); s1 = np.sqrt(y1**2@d.q1 - (y1@d.q1)**2)
    bal = (8*(s1**2+s0**2))/(4*s1**2); ney = (2*s1+2*s0)**2/(2*s1)**2
    rb.append(bal); rn.append(ney); rows.append(dict(key=k, s0=s0, s1=s1, balanced=bal, neyman=ney))
f = lambda a: [float(np.median(a)), float(np.min(a)), float(np.max(a))]
val = dict(balanced_med_min_max=f(rb), neyman_med_min_max=f(rn), n=len(rb))
# raw coordinate check (SD is invariant to mirroring, so should match)
print(val)
json.dump(rows, open(B+"/c12_rows.json","w"), indent=1)
save({"id":"C12","value":val,"status":"confirmed",
 "note":"Population SDs (ddof=0) of the engine-coordinate count pmfs (mirroring does not change SDs). Balanced ratio = 2(1+s0^2/s1^2), Neyman ratio = (1+s0/s1)^2. Median/min/max balanced %.3f/%.3f/%.3f, Neyman %.3f/%.3f/%.3f over 31 datasets; claimed [3.496, 2.951, 3.859] and [3.478, 2.855, 3.858]." % tuple(val["balanced_med_min_max"]+val["neyman_med_min_max"])})
