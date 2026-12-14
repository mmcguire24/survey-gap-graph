"""C3: E[min(T, q80(T))] / n_fixed(80%) for b2's E1 existence e-process, own implementation of the definition in
b2/scripts/avlib.py docstring: Bernoulli(1/2) arms, AIPW pseudo-outcome with predictable arm means (pseudo-count:
mean J/2, weight 1), aGRAPA bets lam = clip(mu/(var+mu^2), 0, c/|L|), c = 0.5, prior mean 0 var 1 weight 1,
reject when K_t >= 20. 400 sequences per claim dataset, horizon 3N, outcomes drawn from the observed arm laws.
Claim datasets: one-sided DiM z > 1.645 on the fielded data. n_fixed(80%) = 2 (v0+v1)(z.95+z.80)^2 / dim^2."""
import sys, os, json
import numpy as np
from scipy.stats import norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

R, C_BET, P = 400, 0.5, 0.5
Z95, Z80 = norm.ppf(.95), norm.ppf(.80)


def e1_stops(q0, q1, T, rng):
    J = len(q0) - 1
    c0, c1 = np.cumsum(q0), np.cumsum(q1)
    S1 = np.zeros(R); S2 = np.ones(R); n = np.ones(R); logK = np.zeros(R)
    a1 = np.zeros(R); a0 = np.zeros(R); s1 = np.zeros(R); s0 = np.zeros(R)
    stop = np.full(R, T + 1); thr = np.log(20.0)
    for t in range(1, T + 1):
        act = stop > T
        if not act.any():
            break
        W = rng.random(R) < P
        u = rng.random(R)
        Y = np.where(W, np.searchsorted(c1, u * c1[-1], side="right"), np.searchsorted(c0, u * c0[-1], side="right")).astype(float)
        m1 = (s1 + J / 2) / (a1 + 1); m0 = (s0 + J / 2) / (a0 + 1)
        phi = m1 - m0 + np.where(W, (Y - m1) / P, -(Y - m0) / (1 - P))
        Lo = np.minimum(m1 - m0 + (0.0 - m1) / P, m1 - m0 - (J + 1.0 - m0) / (1 - P))
        mu = S1 / n; var = np.maximum(S2 / n - mu ** 2, 1e-6)
        lam = np.clip(mu / (var + mu ** 2), 0.0, C_BET / np.maximum(np.abs(Lo), 1e-9))
        lam = np.where(act, lam, 0.0)
        logK += np.log1p(lam * phi)
        stop = np.where(act & (logK >= thr), t, stop)
        S1 += np.where(act, phi, 0); S2 += np.where(act, phi ** 2, 0); n += act
        a1 += W; a0 += ~W; s1 += W * Y; s0 += (~W) * Y
    return stop


def ratio(stop, T, n80):
    if np.mean(stop <= T) < 0.8:
        return None
    q = np.quantile(stop, 0.8)
    return float(np.mean(np.minimum(stop, q)) / n80)


with C.Run(__file__, data=[C.LISTS], seed=77, root=C.RESULTS) as run:
    rng = np.random.default_rng(77)
    rows = []
    for k in C.D.datasets():
        n0, n1, J = C.engine_counts(k)
        q0, q1 = n0 / n0.sum(), n1 / n1.sum()
        v = lambda q: (np.arange(len(q)) ** 2) @ q - (np.arange(len(q)) @ q) ** 2
        m = lambda q: np.arange(len(q)) @ q
        dim = m(q1) - m(q0); z = dim / np.sqrt(v(q1) / n1.sum() + v(q0) / n0.sum())
        if not z > Z95:
            rows.append(dict(key=k, claim=False, z=float(z))); continue
        N = int(n0.sum() + n1.sum()); T = 3 * N
        n80 = 2 * (v(q0) + v(q1)) * (Z95 + Z80) ** 2 / dim ** 2
        st = e1_stops(q0, q1, T, rng)
        r = ratio(st, T, n80)
        bs = [ratio(st[rng.integers(0, R, R)], T, n80) for _ in range(200)]
        bs = [b for b in bs if b is not None]
        rows.append(dict(key=k, claim=True, z=float(z), N=N, n80_fixed=float(n80), power_3N=float(np.mean(st <= T)),
                         q80=float(np.quantile(st, .8)), ratio=r, ratio_boot_se=float(np.std(bs)) if bs else None,
                         stops=st.tolist()))
        print(k, J, N, round(z, 2), r, rows[-1]["ratio_boot_se"], rows[-1]["power_3N"], flush=True)
    cl = [x for x in rows if x["claim"]]
    rat = np.array([x["ratio"] for x in cl if x["ratio"] is not None])
    # MC error of the median: bootstrap sequences within every dataset jointly
    meds = []
    for _ in range(200):
        vals = []
        for x in cl:
            st = np.asarray(x["stops"]); vals.append(ratio(st[rng.integers(0, R, R)], 3 * x["N"], x["n80_fixed"]))
        vals = [v_ for v_ in vals if v_ is not None]
        meds.append(np.median(vals))
    summ = dict(n_claim=len(cl), n_with_ratio=int(len(rat)), median=float(np.median(rat)), min=float(rat.min()),
                max=float(rat.max()), n_below_1=int((rat < 1).sum()), median_mcse=float(np.std(meds)))
    for x in rows:
        x.pop("stops", None)
    run.save("c3.json", dict(summary=summ, rows=rows))
    print(json.dumps(summ, indent=1))
