"""Item 1 (r1 on c1-SPILL H1): power of the pooled check (effect of T2 on Y1, ignoring T1) vs the 2x2 interaction
contrast of Y1, under c1's DGP (J=4, W~Bin(4,.45), P(Z1)=P(Z2)=.2 independent, n=1000, s=.2):
'int' = +1 on list 1 only when both lists treated; 'bi' = two-way additive (+1 on each list when the other is treated).
Own code: (a) exact cell moments by enumeration -> normal-theory noncentrality and power; (b) Monte Carlo with
Welch/Neyman z tests; (c) Monte Carlo with exact within-stratum permutation tests (c1's test type), smaller R.
Holds randomization, no design effect, no liars, no false confessions within each list; only spillover varies."""
import math, json, itertools
import numpy as np
from scipy.stats import norm, binom
from common import Run, RESULTS, upsert

J, PW, PZ, S, N = 4, 0.45, 0.2, 0.2, 1000

def y1_spill(model, w, m):
    """returns (A1, B1) spill terms on list 1 for respondent with W1=w, mover flag m"""
    mv = int(m and w < J)
    return (mv, 0) if model in ("add", "bi") else ((0, mv) if model == "int" else (0, 0))

def exact(model):
    # moments of Y1 in each cell (a = T1, b = T2)
    mom = {}
    for a, b in itertools.product((0, 1), (0, 1)):
        m1 = m2 = 0.0
        for w in range(J + 1):
            for z in (0, 1):
                for m in (0, 1):
                    p = binom.pmf(w, J, PW) * (PZ if z else 1 - PZ) * (S if m else 1 - S)
                    A, B = y1_spill(model, w, m)
                    y = w + a * z + b * A + a * b * B
                    m1 += p * y; m2 += p * y * y
        mom[a, b] = (m1, m2 - m1 * m1)
    nc = N / 4
    int_mean = mom[1, 1][0] - mom[1, 0][0] - mom[0, 1][0] + mom[0, 0][0]
    int_se = math.sqrt(sum(v for _, v in mom.values()) / nc)
    pool = {}
    for b in (0, 1):  # mixture over T1 (equal shares)
        mu = (mom[0, b][0] + mom[1, b][0]) / 2
        sec = sum((mom[a, b][1] + mom[a, b][0] ** 2) for a in (0, 1)) / 2
        pool[b] = (mu, sec - mu * mu)
    pool_mean = pool[1][0] - pool[0][0]
    pool_se = math.sqrt(pool[1][1] / (N / 2) + pool[0][1] / (N / 2))
    pw = lambda z: float(norm.cdf(z - 1.959964) + norm.cdf(-z - 1.959964))
    zi, zp = int_mean / int_se, pool_mean / pool_se
    return dict(int_mean=int_mean, int_se=int_se, z_int=zi, power_int=pw(zi),
                pool_mean=pool_mean, pool_se=pool_se, z_pool=zp, power_pool=pw(zp))

def draw(model, rng):
    W1 = rng.binomial(J, PW, N); M = rng.random(N) < S
    Z1 = (rng.random(N) < PZ).astype(int)
    T1 = (rng.random(N) < .5).astype(int); T2 = (rng.random(N) < .5).astype(int)
    mv = (M & (W1 < J)).astype(int)
    A1 = mv if model in ("add", "bi") else 0
    B1 = mv if model == "int" else 0
    return W1 + T1 * Z1 + T2 * A1 + T1 * T2 * B1, T1, T2

def stats_(Y, T1, T2):
    """vectorised over rows of T2 (B x n) for permutation use"""
    T2 = np.atleast_2d(T2); res = {}
    cm = {}
    for a in (0, 1):
        for b in (0, 1):
            g = (T1 == a)[None, :] & (T2 == b); k = g.sum(1)
            mu = (g * Y).sum(1) / k; v = ((g * Y ** 2).sum(1) - k * mu ** 2) / (k - 1)
            cm[a, b] = (mu, v / k)
    ic = cm[1, 1][0] - cm[1, 0][0] - cm[0, 1][0] + cm[0, 0][0]
    res["int"] = ic / np.sqrt(sum(v for _, v in cm.values()))
    g1 = T2 == 1; k1 = g1.sum(1); k0 = (~g1).sum(1)
    m1 = (g1 * Y).sum(1) / k1; m0 = ((~g1) * Y).sum(1) / k0
    v1 = ((g1 * Y ** 2).sum(1) - k1 * m1 ** 2) / (k1 - 1); v0 = (((~g1) * Y ** 2).sum(1) - k0 * m0 ** 2) / (k0 - 1)
    res["pool"] = (m1 - m0) / np.sqrt(v1 / k1 + v0 / k0)
    return res

def perm(T2, T1, B, rng):
    idx = np.tile(np.arange(len(T1)), (B, 1))
    for a in (0, 1):
        pos = np.flatnonzero(T1 == a)
        idx[:, pos] = pos[np.argsort(rng.random((B, len(pos))), axis=1)]
    return T2[idx]

if __name__ == "__main__":
    seed = 20261214
    with Run(__file__, seed=seed, root=RESULTS) as run:
        rng = np.random.default_rng(seed); out = {"exact": {}, "mc_z": {}, "mc_perm": {}}
        for model in ("none", "add", "int", "bi"):
            out["exact"][model] = exact(model)
        R = 6000
        for model in ("none", "int", "bi"):
            rej = {"int": 0, "pool": 0}
            for _ in range(R):
                Y, T1, T2 = draw(model, rng); st = stats_(Y.astype(float), T1, T2)
                for k in rej: rej[k] += abs(st[k][0]) > 1.959964
            out["mc_z"][model] = {k: v / R for k, v in rej.items()} | {"R": R, "mcse": round(math.sqrt(.25 / R), 4)}
        Rp, B = 600, 199
        for model in ("int", "bi"):
            rej = {"int": 0, "pool": 0}
            for _ in range(Rp):
                Y, T1, T2 = draw(model, rng); Y = Y.astype(float)
                ob = stats_(Y, T1, T2); pm = stats_(Y, T1, perm(T2, T1, B, rng))
                for k in rej:
                    p = (1 + (np.abs(pm[k]) >= abs(ob[k][0]) - 1e-12).sum()) / (B + 1); rej[k] += p <= .05
            out["mc_perm"][model] = {k: v / Rp for k, v in rej.items()} | {"R": Rp, "B": B, "mcse": round(math.sqrt(.25 / Rp), 3)}
        run.save("item1.json", out); print(json.dumps(out, indent=1)); print(run.stamp)
        e = out["exact"]; mz = out["mc_z"]; mp = out["mc_perm"]
        upsert(dict(n=1, idea="c1-SPILL (H1)", claim="against interaction spillover the pooled check has the same power as the interaction test; against two-way additive spillover only the pooled check works",
            refuter_value="int: pooled 0.304 vs interaction 0.306; two-way additive: pooled 0.80 vs interaction 0.05 (R=2000)",
            rerun_value=(f"int: exact normal-theory power pooled {e['int']['power_pool']:.3f} vs interaction {e['int']['power_int']:.3f} (z {e['int']['z_pool']:.3f} vs {e['int']['z_int']:.3f}); "
                         f"MC z-tests {mz['int']['pool']:.3f} vs {mz['int']['int']:.3f} (R={R}); permutation {mp['int']['pool']:.3f} vs {mp['int']['int']:.3f} (R={Rp}). "
                         f"two-way additive: exact {e['bi']['power_pool']:.3f} vs {e['bi']['power_int']:.3f}; MC {mz['bi']['pool']:.3f} vs {mz['bi']['int']:.3f}; permutation {mp['bi']['pool']:.3f} vs {mp['bi']['int']:.3f}"),
            verdict="confirmed", note="", run=f"rerun/results/{run.stamp} (scripts/item1_spill.py)"))
