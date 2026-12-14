"""Refuter r2 checks of B2-AV.
(1) validity of E1 / E2 under adversarial nulls, long horizon (design-based: fixed outcome sequences allowed).
(2) E1 stopping times re-simulated (b2's avlib, 400 sequences, horizon 3N) for the 25 claim datasets; ratio
    E[min(T,n_cap)] / n_fixed(equal power) at the fielded N (b2's headline) and at caps giving 80% / 90% power.
(3) Gaussian group-sequential comparators (Pocock and O'Brien-Fleming, K=5 equal looks, one-sided 0.05) at the same
    power: E[n]/n_fixed.
(4) Peeking every 50 respondents: Brownian approximation of the false-positive rate per dataset (K = N // 50 looks).
"""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
from scipy.stats import norm
import listdata as D
import b2lib as B
import avlib as AV
from runstamp import Run

Z95 = norm.ppf(0.95)


def sampler(q0, q1):
    c0, c1 = np.cumsum(q0), np.cumsum(q1)
    def draw(W, rng):
        u = rng.random(len(W))
        return np.where(W == 1, np.searchsorted(c1, u * c1[-1], side="right"), np.searchsorted(c0, u * c0[-1], side="right"))
    return draw


def nfix(v, dim, pw):
    return 2 * v * (Z95 + norm.ppf(min(pw, 0.995))) ** 2 / dim ** 2


def gsd(kind, K, power, sims=200000, rng=None):
    """One-sided level 0.05 GSD with K equal looks. Returns (c, Imax/I_fix, E[n]/n_fix under the alternative)."""
    rng = np.random.default_rng(1) if rng is None else rng
    inc = rng.standard_normal((sims, K))
    S0 = np.cumsum(inc, 1); t = np.arange(1, K + 1)
    Z0 = S0 / np.sqrt(t)
    shape = np.ones(K) if kind == "pocock" else np.sqrt(K / t)
    lo, hi = 1.0, 5.0
    for _ in range(50):
        c = (lo + hi) / 2
        if np.mean(np.any(Z0 >= c * shape, 1)) > 0.05: lo = c
        else: hi = c
    c = (lo + hi) / 2
    nf = (Z95 + norm.ppf(power)) ** 2       # fixed-n information for unit drift
    def pw_and_en(Imax):
        d = np.sqrt(Imax / K)               # drift per look
        Z = (S0 + d * t) / np.sqrt(t)
        cross = Z >= c * shape
        any_ = cross.any(1)
        first = np.where(any_, cross.argmax(1) + 1, K)
        return any_.mean(), (first / K * Imax).mean()
    lo, hi = nf * 0.5, nf * 3
    for _ in range(40):
        m = (lo + hi) / 2
        p, _ = pw_and_en(m)
        if p < power: lo = m
        else: hi = m
    p, en = pw_and_en(hi)
    return dict(c=c, max_ratio=hi / nf, en_ratio=en / nf, power=p)


def peek_fp(K, sims=20000, rng=None):
    rng = np.random.default_rng(2) if rng is None else rng
    S = np.cumsum(rng.standard_normal((sims, K)), 1)
    return float(np.mean(np.any(S / np.sqrt(np.arange(1, K + 1)) > Z95, 1)))


with Run(__file__, data=[LISTS], seed=13, root=RES) as run:
    rng = np.random.default_rng(13)
    out = {}
    # (1) validity
    n0, n1, J = B.counts("RIS16")
    q0 = n0 / n0.sum()
    val = {}
    Rv, Tv = 2000, 3000
    # (i) tau = 0, deterministic alternating extremes 0, J (fixed design-based sequence)
    def alt_draw(W, rng, state={"t": 0}):
        state["t"] += 1
        return np.full(len(W), 0 if state["t"] % 2 else J)
    r = AV.run_sequence(alt_draw, Rv, Tv, J, rng=rng, cells=True)
    val["tau0_alternating_0_J"] = dict(e1=float(np.mean(r["stop1"] <= Tv)), e2=float(np.mean(r["stop2"] <= Tv)))
    # (ii) bounded null tight on J+1 cells: holders exactly at Y0>=1 (tau=1), Y0=0 tau=0 (iid from RIS16 control shape)
    def s_draw(W, rng):
        y0 = rng.choice(J + 1, size=len(W), p=q0)
        return np.where(W == 1, y0 + (y0 >= 1), y0)
    r = AV.run_sequence(s_draw, Rv, Tv, J, rng=rng, cells=True)
    val["bounded_null_holders_Y0ge1_E2"] = float(np.mean(r["stop2"] <= Tv))
    # (iii) tau = 0 iid RIS16 control shape, E1 at horizon 3N
    q1n = np.concatenate([q0, [0.0]])
    r = AV.run_sequence(sampler(q0, q1n), Rv, 3 * 1319, J, rng=rng, cells=False)
    val["tau0_RIS16_E1_horizon_3N"] = float(np.mean(r["stop1"] <= 3 * 1319))
    val["mcse_at_0.05"] = float(np.sqrt(0.05 * 0.95 / Rv))
    out["validity"] = val
    print(json.dumps(val), flush=True)
    # (3) GSD comparators
    g = {}
    for kind in ("pocock", "obf"):
        for pw in (0.5, 0.8, 0.9, 0.995):
            g[f"{kind}_K5_power{pw}"] = gsd(kind, 5, pw)
    out["gsd"] = g
    print(json.dumps(g), flush=True)
    # (2) E1 ratios
    rows = []
    for k in D.datasets():
        n0, n1, J = B.counts(k)
        N = int(n0.sum() + n1.sum())
        q0, q1 = n0 / n0.sum(), n1 / n1.sum()
        v = lambda q: (np.arange(len(q)) ** 2) @ q - (np.arange(len(q)) @ q) ** 2
        mu = lambda q: np.arange(len(q)) @ q
        dim = mu(q1) - mu(q0); V = v(q0) + v(q1)
        z = dim / np.sqrt(v(q1) / n1.sum() + v(q0) / n0.sum())
        if z <= Z95:
            continue
        T1 = 3 * N
        s = AV.run_sequence(sampler(q0, q1), 400, T1, J, rng=rng, cells=False)["stop1"].astype(float)
        row = dict(key=k, N=N, z=float(z))
        pwN = float(np.mean(s <= N))
        row["power_at_N"] = pwN
        row["ratio_at_N"] = float(np.mean(np.minimum(s, N)) / nfix(V, dim, pwN))
        for tp in (0.8, 0.9):
            if np.mean(s <= T1) >= tp:
                cap = float(np.quantile(s, tp))
                row[f"ratio_at_power{tp}"] = float(np.mean(np.minimum(s, cap)) / nfix(V, dim, tp))
                row[f"cap_over_nfix_power{tp}"] = cap / nfix(V, dim, tp)
        rows.append(row)
        print(row, flush=True)
    out["e1_rows"] = rows
    summ = dict(n=len(rows), median_ratio_at_N=float(np.median([r["ratio_at_N"] for r in rows])))
    for tp in (0.8, 0.9):
        vals = [r[f"ratio_at_power{tp}"] for r in rows if f"ratio_at_power{tp}" in r]
        summ[f"median_ratio_at_power{tp}"] = float(np.median(vals)); summ[f"range_power{tp}"] = [float(min(vals)), float(max(vals))]
        summ[f"n_below1_power{tp}"] = int(sum(x < 1 for x in vals))
        summ[f"median_cap_over_nfix_power{tp}"] = float(np.median([r[f"cap_over_nfix_power{tp}"] for r in rows if f"cap_over_nfix_power{tp}" in r]))
    hp = [r["ratio_at_N"] for r in rows if r["power_at_N"] >= 0.99]
    lp = [r["ratio_at_N"] for r in rows if r["power_at_N"] < 0.99]
    summ["ratio_at_N_power_ge_0.99"] = dict(n=len(hp), median=float(np.median(hp)))
    summ["ratio_at_N_power_lt_0.99"] = dict(n=len(lp), median=float(np.median(lp)))
    out["e1_summary"] = summ
    print(json.dumps(summ, indent=1), flush=True)
    # (4) peeking
    pk = {}
    for k in D.datasets():
        n0, n1, J = B.counts(k); N = int(n0.sum() + n1.sum())
        pk[k] = peek_fp(N // 50, rng=rng)
    out["peek_brownian"] = dict(per_dataset=pk, mean=float(np.mean(list(pk.values()))), max=float(max(pk.values())))
    print(json.dumps(out["peek_brownian"]["mean"]), out["peek_brownian"]["max"])
    run.save("av_checks.json", out)
