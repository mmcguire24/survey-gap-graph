# Run: python3 r1b_primacy.py. 2026-12-13 printed: primacy truncation pi .05 err .1 eps_min 0.035 (z -2.46 at n=1000/arm); pi .3 err .2 eps_min 0.0206.
"""A4 redo: arm-symmetric primacy truncation that violates Blair-Imai (rare trait, likely displaced item)."""
import sys, json, itertools
import numpy as np
import os
sys.path.insert(0, os.environ.get("LISTLP_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "bounds")))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import listlp as L
from r1_error_checks import bi_shares, eps_min, zcell  # noqa (re-runs r1 quickly; fine)

def primacy(J, k, m, pc, pi, err):
    pc = np.array(pc); q0 = np.zeros(J + 1); q1 = np.zeros(J + 2)
    for c in itertools.product((0, 1), repeat=J):
        pr = np.prod(np.where(np.array(c) == 1, pc, 1 - pc))
        for z in (0, 1):
            pz = pi if z else 1 - pi
            y0 = sum(c)
            q0[y0] += pr * pz * (1 - err); q1[y0 + z] += pr * pz * (1 - err)
            trt = list(c[:k - 1]) + [z] + list(c[k - 1:])
            q0[sum(c[:m])] += pr * pz * err; q1[sum(trt[:m])] += pr * pz * err
    return q0, q1

out = {}
for pi in (.05, .10, .30):
    for err in (.05, .10, .20):
        q0, q1 = primacy(4, 2, 3, (.6, .5, .9, .3), pi, err)
        s0, s1 = bi_shares(q0, q1)
        D = float(np.arange(6) @ q1 - np.arange(5) @ q0)
        out[f'pi{pi}_err{err}'] = dict(min_share=round(float(min(s0.min(), s1.min())), 5), eps_min=round(eps_min(q0, q1), 5),
                                       min_z_n1000=round(zcell(q0, q1, 1000), 2), min_z_n3000=round(zcell(q0, q1, 3000), 2), DiM=round(D, 4))
for k, v in out.items(): print(k, v)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r1b_results.json'), 'w'), indent=1)
