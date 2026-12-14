"""C3 (B2-AV): median over the claim datasets of E[min(T, q80(T))] / n_fixed(80% power) for b2's existence e-process E1.

E1 (definition from b2/scripts/avlib.py docstring and NOTES, own code): respondents arrive iid from the dataset's
observed arm laws (engine coordinate), W_t ~ Bernoulli(1/2). Predictable arm means m_a = (sum_a + J/2)/(n_a + 1).
AIPW pseudo-outcome phi = m1 - m0 + W (Y - m1)/p - (1 - W)(Y - m0)/(1 - p); its smallest possible value
Lo = min(m1 - m0 - m1/p, m1 - m0 - (J + 1 - m0)/(1 - p)). aGRAPA bet lam = clip(mu/(var + mu^2), 0, c/|Lo|), c = 0.5,
mu and var the running mean and variance of past phi with a prior (mean 0, second moment 1, weight 1).
K_t = prod(1 + lam phi); T = first t with K_t >= 20; horizon 3N (T = 3N + 1 if never).
Claim datasets: observed one-sided z = DiM / sqrt(v1/n1 + v0/n0) > 1.645 (population variances of the arm laws).
n_fixed(80%) = 2 (v1 + v0)(z_0.95 + z_0.80)^2 / DiM^2. q80 = 80th percentile of T.
1000 sequences per dataset (statement: 400); MC s.e. of the median ratio by bootstrap over sequences.
"""
import os, sys, json
import numpy as np
from scipy.stats import norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rr

Z95, Z80 = norm.ppf(0.95), norm.ppf(0.80)


def e1_stops(q0, q1, J, T, R, rng, p=0.5, c=0.5):
    c0, c1 = np.cumsum(q0), np.cumsum(q1)
    logK = np.zeros(R); thr = np.log(20.0)
    s1 = np.zeros(R); s0 = np.zeros(R); n1 = np.zeros(R); n0 = np.zeros(R)
    ps1 = np.zeros(R); ps2 = np.ones(R); pn = np.ones(R)
    stop = np.full(R, T + 1)
    active = np.ones(R, bool)
    for t in range(1, T + 1):
        W = rng.random(R) < p
        u = rng.random(R)
        Y = np.where(W, np.searchsorted(c1, u * c1[-1], side="right"),
                     np.searchsorted(c0, u * c0[-1], side="right")).astype(float)
        m1 = (s1 + J / 2) / (n1 + 1); m0 = (s0 + J / 2) / (n0 + 1)
        phi = m1 - m0 + np.where(W, (Y - m1) / p, -(Y - m0) / (1 - p))
        Lo = np.minimum(m1 - m0 - m1 / p, m1 - m0 - (J + 1 - m0) / (1 - p))
        mu = ps1 / pn; var = np.maximum(ps2 / pn - mu ** 2, 1e-6)
        lam = np.clip(mu / (var + mu ** 2), 0.0, c / np.maximum(np.abs(Lo), 1e-9))
        lam = np.where(active, lam, 0.0)
        logK += np.log1p(lam * phi)
        newly = active & (logK >= thr)
        stop[newly] = t
        ps1 += np.where(active, phi, 0); ps2 += np.where(active, phi ** 2, 0); pn += active
        active &= ~newly
        n1 += W; n0 += ~W; s1 += W * Y; s0 += (~W) * Y
        if not active.any():
            break
    return stop


if __name__ == "__main__":
    R = 1000
    with rr.Run(__file__, data=[rr.LISTS], seed=33, root=rr.RESULTS) as run:
        rng = np.random.default_rng(33)
        rows = []
        for k in rr.D.datasets():
            n0, n1, J = rr.counts(k)
            q0, q1 = n0 / n0.sum(), n1 / n1.sum()
            v = lambda q: (np.arange(len(q)) ** 2) @ q - (np.arange(len(q)) @ q) ** 2
            dim = np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0
            z = dim / np.sqrt(v(q1) / n1.sum() + v(q0) / n0.sum())
            if not z > 1.6448536269514722:
                rows.append(dict(key=k, claim=False, z=float(z))); continue
            N = int(n0.sum() + n1.sum()); T = 3 * N
            st = e1_stops(q0, q1, J, T, R, rng)
            n80 = 2 * (v(q0) + v(q1)) * (Z95 + Z80) ** 2 / dim ** 2
            q80 = np.quantile(st, 0.8)
            ratio = float(np.mean(np.minimum(st, q80)) / n80) if q80 <= T else None
            boot = []
            for _ in range(300):
                b = rng.choice(st, len(st)); qb = np.quantile(b, 0.8)
                boot.append(np.mean(np.minimum(b, qb)) / n80 if qb <= T else np.nan)
            rows.append(dict(key=k, claim=True, z=float(z), N=N, n80_fixed=float(n80), q80=float(q80),
                             power_by_3N=float(np.mean(st <= T)), ratio=ratio, boot=np.array(boot).tolist(),
                             q80_over_n80=float(q80 / n80)))
            print(k, N, round(n80, 1), q80, ratio, flush=True)
        cl = [r for r in rows if r["claim"]]
        rat = np.array([r["ratio"] if r["ratio"] is not None else np.nan for r in cl])
        B = np.array([r["boot"] for r in cl])            # (datasets, 300)
        med_boot = np.nanmedian(B, axis=0)
        summ = dict(n_claim=len(cl), median=float(np.nanmedian(rat)), mcse_boot=float(np.nanstd(med_boot)),
                    mcse_at_400_seq=float(np.nanstd(med_boot) * np.sqrt(R / 400)),
                    min=float(np.nanmin(rat)), max=float(np.nanmax(rat)), n_below_1=int(np.sum(rat < 1)),
                    n_undefined=int(np.isnan(rat).sum()),
                    q80_over_n80_median=float(np.median([r["q80_over_n80"] for r in cl])))
        run.save("c3.json", dict(rows=rows, summary=summ, R=R))
        print(json.dumps(summ, indent=1))
