"""Check: eps_min = max_y (F1(y)-F0(y))_+ + max_y (F0(y-1)-F1(y))_+  (two one-sided KS dominance gaps) vs the LP."""
import numpy as np
from common import L, KEYS31, boot
def closed(d):
    F0, F1 = np.cumsum(d.q0), np.cumsum(d.q1)[:-1]
    a = max(0.0, np.max(F1 - F0)); b = max(0.0, np.max(np.r_[0.0, F0[:-1]] - F1))
    return a + b
rng=np.random.default_rng(1); bad=0; tot=0
for k in KEYS31:
    for _ in range(30):
        d=boot(k,rng); tot+=1
        bad += abs(L.min_design_effect(d)-closed(d))>1e-7
print("disagreements", bad, "of", tot)
