# Run: python3 des1_mirror_estimator.py   (numpy, scipy only; no engine needed)
# Printed on 2026-12-13: exact at 750/750: SD DiM 0.0495, mirror 0.0263 (variance ratio 0.28); means DiM 0.2465, mirror 0.2850
# (target 0.285); MC R=4000: SD 0.0505 / 0.0257; careless negation c=0.10: mirror bias 0.0208 (c(1-2Es)/2 = 0.0215);
# acquiescence a=0.10: mirror bias 0.0215, DiM bias 0.0715; mean design-effect test power, 500 per arm: 0.116.
"""Independent check of the DES1 (mirror arm) point-estimator claims, with no LP.

Population (as in the idea agent's synthetic DGP): J = 4 independent control items with p = (.2,.4,.6,.8); trait
pi = 0.3 independent of controls; 5% of holders are liars (omit "did X" in T+, count "did NOT do X" in T-);
topic-driven deflation: 4% of everyone lower their control count by 1 (if >= 1) on both sensitive lists.
Arms: C (controls), T+ (controls + "I did X"), T- (controls + "I did NOT do X").
DiM = mean(T+) - mean(C); mirror = (mean(T+) - mean(T-) + 1)/2. N = 1500 total, two arms of 750 each.
"""
import json, os
from itertools import product
import numpy as np
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__))
J, P, PI, LIAR, DFL = 4, (0.2, 0.4, 0.6, 0.8), 0.3, 0.05, 0.04


def control_pmf():
    q = np.zeros(J + 1)
    for bits in product((0, 1), repeat=J):
        q[sum(bits)] += np.prod([p if b else 1 - p for p, b in zip(P, bits)])
    return q


def arms(c_neg=0.0, acq=0.0, dfl=DFL):
    """pmfs of C, T+, T-. c_neg: share of everyone who misses the 'not' (counts T- item iff they truly did X).
    acq: share of everyone who counts the sensitive statement in both framings."""
    q0 = control_pmf()
    q1 = q0.copy()                                   # deflated control count on sensitive lists
    moved = dfl * q0[1:]; q1[1:] -= moved; q1[:-1] += moved
    C = q0.copy(); TP = np.zeros(J + 2); TM = np.zeros(J + 2)
    Es = PI * (1 - LIAR)
    for y, qy in enumerate(q1):
        # (share, sP, cM) groups, independent of y
        groups = []
        for z, pz in ((1, PI), (0, 1 - PI)):
            for liar, pl in (((1, LIAR), (0, 1 - LIAR)) if z else ((0, 1.0),)):
                s = z * (1 - liar)                   # reported "did X" in T+
                base = pz * pl
                groups.append((base * (1 - c_neg - acq), s, 1 - s))      # normal reader
                groups.append((base * c_neg, s, z))                      # misses the 'not': counts T- iff did X
                groups.append((base * acq, 1, 1))                        # acquiescent: counts both
        for w, sP, cM in groups:
            TP[y + sP] += qy * w; TM[y + cM] += qy * w
    return C, TP, TM, Es


def mean_var(q):
    y = np.arange(len(q)); m = q @ y
    return m, q @ y ** 2 - m * m


out = {}
C, TP, TM, Es = arms()
(m0, v0), (mP, vP), (mM, vM) = mean_var(C), mean_var(TP), mean_var(TM)
n = 750
sd_dim = np.sqrt(vP / n + v0 / n); sd_mir = np.sqrt((vP + vM) / (4 * n))
out["exact"] = dict(mean_dim=mP - m0, mean_mirror=(mP - mM + 1) / 2, target_Es=Es, sd_dim=sd_dim, sd_mirror=sd_mir,
                    var_ratio=(sd_mir / sd_dim) ** 2)
print("exact:", {k: round(v, 4) for k, v in out["exact"].items()})

rng = np.random.default_rng(20261213)
R = 4000
dim = np.empty(R); mir = np.empty(R)
for r in range(R):
    c = rng.choice(J + 1, n, p=C); tp = rng.choice(J + 2, n, p=TP); tm = rng.choice(J + 2, n, p=TM)
    dim[r] = tp.mean() - c.mean(); mir[r] = (tp.mean() - tm.mean() + 1) / 2
out["mc"] = dict(R=R, mean_dim=dim.mean(), sd_dim=dim.std(), mean_mirror=mir.mean(), sd_mirror=mir.std())
print("MC:", {k: round(float(v), 4) for k, v in out["mc"].items()})

# misresponse biases (population)
for name, kw in (("careless_negation_0.10", dict(c_neg=0.10)), ("acquiescence_0.10", dict(acq=0.10))):
    C2, TP2, TM2, Es2 = arms(**kw)
    m0b, mPb, mMb = mean_var(C2)[0], mean_var(TP2)[0], mean_var(TM2)[0]
    out[name] = dict(mirror_bias=(mPb - mMb + 1) / 2 - Es2, formula_mirror=0.10 * (1 - 2 * Es2) / 2)
    # DiM bias relative to its own no-misresponse value (the item-level part only)
    out[name]["dim_item_bias"] = (mPb - m0b) - (mP - m0)
    print(name, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in out[name].items()})

# mean design-effect test (three arms of 500): T = (muP + muM - 1)/2 - mu0, two-sided 5%
n3 = 500
shift = (mP + mM - 1) / 2 - m0
se = np.sqrt((vP + vM) / (4 * n3) + v0 / n3)
power = norm.cdf(-1.96 + abs(shift) / se) + norm.cdf(-1.96 - abs(shift) / se)
out["de_test"] = dict(shift=shift, se=se, power=power)
print("design-effect test: shift %.4f se %.4f power %.3f" % (shift, se, power))
json.dump(out, open(os.path.join(HERE, "des1_mirror_estimator_results.json"), "w"), indent=1, default=float)
