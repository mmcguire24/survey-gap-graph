"""Item 3 (r3 on c4-1 H3): c4's scenario D2 (arm-interacting spillover correlated with the earlier count): A answered
first; P(sA)=.10, P(sB)=.12, P(sA sB)=.06; cA ~ ACCG list 3 control counts, b0 ~ ACCG list 4 control counts (listdata,
raw); movers = (cA+sA >= 4) with prob .3; a mover's B control count drops by one (floor 0) only when both lists are
treated. Own code: exact enumeration of the raw product-contrast bias E[(cA+sA) Delta] and of the three checks'
noncentralities at n=2000 (cells n/4), then Monte Carlo of the three checks (two-sided 0.05 Wald):
 control-only = effect of zA on Y_B among zB=0; pooled = average of the within-zB-arm effects of zA; interaction =
 2x2 interaction contrast of Y_B. Holds no liars, no false confessions, no within-list design effect."""
import math, json, itertools, sys, os
import numpy as np
from scipy.stats import norm
from common import Run, RESULTS, upsert, R5
sys.path.insert(0, os.path.join(R5, "sandbox/fields/list_experiments/pipeline"))
import listdata

cA = np.array(listdata.load("ACCG15_3", coordinate="raw")["n0"], float); cA /= cA.sum()
cB = np.array(listdata.load("ACCG15_4", coordinate="raw")["n0"], float); cB /= cB.sum()
TYPES = {(1, 1): .06, (1, 0): .04, (0, 1): .06, (0, 0): .84}  # (sA, sB)
N, PM = 2000, 0.3

def enum():
    """yield (prob, cA, sA, sB, b0, b10, b11)"""
    for (sa, sb), pt in TYPES.items():
        for a, pa in enumerate(cA):
            for b, pb in enumerate(cB):
                if a + sa >= 4:
                    yield pt * pa * pb * PM, a, sa, sb, b, b, max(b - 1, 0)
                    yield pt * pa * pb * (1 - PM), a, sa, sb, b, b, b
                else:
                    yield pt * pa * pb, a, sa, sb, b, b, b

def exact():
    L = list(enum()); P = np.array([x[0] for x in L]); assert abs(P.sum() - 1) < 1e-12
    X = np.array([x[1:] for x in L], float); ca, sa, sb, b0, b10, b11 = X.T
    delta = b11 - b10
    bias_raw = float((P * (ca + sa) * delta).sum())
    mom = {}
    for za, zb in itertools.product((0, 1), (0, 1)):
        yb = np.where(za == 1, np.where(zb == 1, b11, b10), b0) + zb * sb
        m = (P * yb).sum(); mom[za, zb] = (m, (P * yb ** 2).sum() - m * m)
    nc = N / 4; pw = lambda z: float(norm.cdf(z - 1.959964) + norm.cdf(-z - 1.959964))
    ctrl = (mom[1, 0][0] - mom[0, 0][0]) / math.sqrt((mom[1, 0][1] + mom[0, 0][1]) / nc)
    pool_m = ((mom[1, 1][0] - mom[0, 1][0]) + (mom[1, 0][0] - mom[0, 0][0])) / 2
    pool = pool_m / (math.sqrt(sum(v for _, v in mom.values()) / nc) / 2)
    ic = (mom[1, 1][0] - mom[1, 0][0] - mom[0, 1][0] + mom[0, 0][0]) / math.sqrt(sum(v for _, v in mom.values()) / nc)
    return dict(bias_raw_product_contrast=bias_raw, mean_delta=float((P * delta).sum()), share_moved=float((P * (delta != 0)).sum()),
                pAB=float((P * sa * sb).sum()), z=dict(control_only=ctrl, pooled=pool, interaction=ic),
                power=dict(control_only=pw(ctrl), pooled=pw(pool), interaction=pw(ic)))

def draw(rng, n):
    u = rng.random(n); sa = (u < .10).astype(int); sb = ((u < .06) | ((u >= .10) & (u < .16))).astype(int)
    a = rng.choice(5, n, p=cA); b0 = rng.choice(4, n, p=cB)
    mv = ((a + sa) >= 4) & (rng.random(n) < PM); b11 = np.where(mv, np.maximum(b0 - 1, 0), b0)
    za = rng.integers(0, 2, n); zb = rng.integers(0, 2, n)
    ya = a + za * sa; yb = np.where((za == 1) & (zb == 1), b11, b0) + zb * sb
    return ya.astype(float), yb.astype(float), za, zb

def dm(y, z):
    a, b = y[z == 1], y[z == 0]; return a.mean() - b.mean(), a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)

if __name__ == "__main__":
    seed = 4242
    with Run(__file__, seed=seed, root=RESULTS) as run:
        rng = np.random.default_rng(seed); ex = exact(); R = 5000
        rej = dict(control_only=0, pooled=0, interaction=0); raw = []
        for _ in range(R):
            ya, yb, za, zb = draw(rng, N)
            e0, v0 = dm(yb[zb == 0], za[zb == 0]); e1, v1 = dm(yb[zb == 1], za[zb == 1])
            rej["control_only"] += abs(e0 / math.sqrt(v0)) > 1.959964
            rej["pooled"] += abs(((e0 + e1) / 2) / (math.sqrt(v0 + v1) / 2)) > 1.959964
            rej["interaction"] += abs((e1 - e0) / math.sqrt(v0 + v1)) > 1.959964
            m = lambda a, b: (ya * yb)[(za == a) & (zb == b)].mean()
            raw.append(m(1, 1) - m(1, 0) - m(0, 1) + m(0, 0))
        mc = {k: v / R for k, v in rej.items()}; raw = np.array(raw)
        out = dict(exact=ex, mc=mc, R=R, mcse=round(math.sqrt(.05 * .95 / R), 4), mc_raw_bias=float(raw.mean() - .06), mc_raw_bias_mcse=float(raw.std(ddof=1) / math.sqrt(R)), mc_raw_sd=float(raw.std(ddof=1)))
        run.save("item3.json", out); print(json.dumps(out, indent=1)); print(run.stamp)
        upsert(dict(n=3, idea="c4-1 (H3)", claim="in c4's D2 the raw bias is -0.094 while at n=2000 the three spillover checks reject only about 0.05-0.07",
            refuter_value="raw bias -0.094; control-only 0.049, pooled 0.052, interaction 0.068 (R=2000)",
            rerun_value=(f"exact raw bias {ex['bias_raw_product_contrast']:.4f} (MC {out['mc_raw_bias']:.4f}); exact normal-theory power control-only {ex['power']['control_only']:.3f}, pooled {ex['power']['pooled']:.3f}, interaction {ex['power']['interaction']:.3f}; "
                         f"MC (R={R}) {mc['control_only']:.3f}, {mc['pooled']:.3f}, {mc['interaction']:.3f}"),
            verdict="confirmed", note="", run=f"rerun/results/{run.stamp} (scripts/item3_c4_d2.py)"))
