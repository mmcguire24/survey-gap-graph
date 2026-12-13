# Run: python fields/list_experiments/checks/le_c1_coverage.py. Result 2026-12-13: k=100 e=.015 simulated .580 vs formula .584; k=264 e=.01 .534 vs .527; k=30 .819 vs .839 (DL under-covers at small k).
# LE-C1 check: pooled list-minus-direct bias under a per-study design effect e_i, |e_i|<=Delta.
# Claims: (a) pooled estimand shifts by the weighted mean of e_i, so the identified set is [mu-Delta, mu+Delta];
# (b) with constant e the nominal 95% interval covers mu with prob Phi(1.96 - e/se) - Phi(-1.96 - e/se);
# (c) the sign of the pooled bias survives iff Delta < |muhat| - 1.96 se (breakdown value).
import numpy as np
from math import erf, sqrt
Phi=lambda x:0.5*(1+erf(x/sqrt(2)))
rng=np.random.default_rng(3)
mu,tau=0.05,0.06
for k,e in [(30,0.015),(100,0.015),(100,0.0),(264,0.01)]:
    cov=0;ses=[]
    for r in range(4000):
        s=rng.uniform(0.03,0.10,k)                    # per-study SE of (direct - list)
        d=rng.normal(mu,tau,k)+rng.normal(0,s)-e       # list inflated by e  -> direct-list falls by e
        # DerSimonian-Laird
        w=1/s**2; m0=(w*d).sum()/w.sum(); Q=(w*(d-m0)**2).sum()
        t2=max(0,(Q-(k-1))/(w.sum()-(w**2).sum()/w.sum()))
        W=1/(s**2+t2); mh=(W*d).sum()/W.sum(); se=1/np.sqrt(W.sum()); ses.append(se)
        cov+= (mh-1.96*se<=mu<=mh+1.96*se)
    se=np.mean(ses)
    print(f"k={k} e={e}: simulated coverage {cov/4000:.3f}, formula {Phi(1.96-e/se)-Phi(-1.96-e/se):.3f} (mean se {se:.4f})")
