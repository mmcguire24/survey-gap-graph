"""Idea B2-AV on the 31 datasets: anytime-valid design-based e-processes vs fixed-n tests.

Populations: each dataset's empirical arm distributions (q0, q1); respondents arrive iid, Bernoulli(1/2) arms.
Alternatives (real shapes): E1 existence e-process vs fixed-n one-sided DiM z-test; E2 design-effect e-process vs
fixed-n list::ict.test port and the exact cell test, both at the fielded N.
Nulls (placebo shapes): tau0 = q1 is q0 with an empty top cell (boundary of E1's null and of the deflation side);
tau1 = q1 is q0 shifted up one count (boundary of the inflation side). Naive peeking: one-sided DiM z-test after every
50 respondents up to the fielded N, stop at the first z > 1.645.
Plan fixed before running: R = 400 sequences per dataset (E1 horizon 3N, E2 horizon N), R = 400 fixed-n samples;
'claim datasets' = those whose own fielded data give a one-sided DiM z > 1.645 (chosen from the data's own claim,
not from these results).
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b2lib as B
import avlib as AV
from runstamp import Run

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "results"))
R = 400
Z95, Z80 = 1.6448536269514722, 0.8416212335729143


def sampler(q0, q1):
    c0, c1 = np.cumsum(q0), np.cumsum(q1)
    def draw(W, rng):
        u = rng.random(len(W))
        y0 = np.searchsorted(c0, u * c0[-1], side="right")
        y1 = np.searchsorted(c1, u * c1[-1], side="right")
        return np.where(W == 1, y1, y0)
    return draw


def fixed_tests(q0, q1, N, J, rng, reps=R):
    ict = ex = 0
    for _ in range(reps):
        m1 = rng.binomial(N, 0.5); m0 = N - m1
        a0 = rng.multinomial(m0, q0); a1 = rng.multinomial(m1, q1)
        ict += B.bi_ict_test(a0, a1)["bonferroni"] <= 0.05
        ex += B.exact_test(a0, a1)["bonf"] <= 0.05
    return ict / reps, ex / reps


def moments(q):
    v = np.arange(len(q)); m = v @ q; return m, (v ** 2) @ q - m ** 2


with Run(__file__, data=[B.LISTS], seed=7, root=ROOT) as run:
    rng = np.random.default_rng(7)
    rows = []
    for k in B.D.datasets():
        n0, n1, J = B.counts(k)
        N = int(n0.sum() + n1.sum())
        q0, q1 = n0 / n0.sum(), n1 / n1.sum()
        mu0, v0 = moments(q0); mu1, v1 = moments(q1)
        dim = mu1 - mu0
        z_obs = dim / np.sqrt(v1 / n1.sum() + v0 / n0.sum())
        n80_fixed = 2 * (v1 + v0) * (Z95 + Z80) ** 2 / dim ** 2 if dim > 0 else float("inf")
        draw = sampler(q0, q1)
        T1 = 3 * N
        r1 = AV.run_sequence(draw, R, T1, J, rng=rng, cells=False)
        s1 = r1["stop1"]
        r2 = AV.run_sequence(draw, R, N, J, rng=rng, cells=True)
        ict_pow, ex_pow = fixed_tests(q0, q1, N, J, rng)
        # nulls
        q1n = np.concatenate([q0, [0.0]]); q1s = np.concatenate([[0.0], q0])
        rn = AV.run_sequence(sampler(q0, q1n), R, N, J, rng=rng, cells=True, peek_every=50)
        rs = AV.run_sequence(sampler(q0, q1s), R, N, J, rng=rng, cells=True)
        row = dict(key=k, J=J, N=N, dim=float(dim), z_obs=float(z_obs), claim=bool(z_obs > Z95),
                   n80_fixed=float(n80_fixed),
                   e1_power_at_N=float(np.mean(s1 <= N)), fixed_dim_power_at_N=float(np.mean(r2["fixed_reject"])),
                   e1_median_stop=float(np.median(s1)) if np.mean(s1 <= T1) >= .5 else None,
                   e1_n80=float(np.quantile(s1, .8)) if np.mean(s1 <= T1) >= .8 else None,
                   e1_mean_stop_capped_at_N=float(np.mean(np.minimum(s1, N))),
                   e2_power_at_N=float(np.mean(r2["stop2"] <= N)), ict_power_at_N=ict_pow, exact_power_at_N=ex_pow,
                   null_tau0=dict(e1=float(np.mean(rn["stop1"] <= N)), e2=float(np.mean(rn["stop2"] <= N)),
                                  fixed_z=float(np.mean(rn["fixed_reject"])), peek50=float(np.mean(rn["peek_reject"]))),
                   null_tau1=dict(e2=float(np.mean(rs["stop2"] <= N))))
        if row["e1_n80"] is not None and np.isfinite(n80_fixed):
            row["n80_ratio_seq_over_fixed"] = row["e1_n80"] / n80_fixed
        rows.append(row)
        print(k, {kk: (round(v, 3) if isinstance(v, float) else v) for kk, v in row.items() if kk not in ("key",)}, flush=True)
    claims = [r for r in rows if r["claim"]]
    ratios = [r["n80_ratio_seq_over_fixed"] for r in claims if "n80_ratio_seq_over_fixed" in r]
    summ = dict(n_datasets=len(rows), n_claim=len(claims),
                n80_ratio_median=float(np.median(ratios)) if ratios else None,
                n80_ratio_range=[float(min(ratios)), float(max(ratios))] if ratios else None, n_ratio=len(ratios),
                e1_power_at_N_mean_claims=float(np.mean([r["e1_power_at_N"] for r in claims])),
                fixed_power_at_N_mean_claims=float(np.mean([r["fixed_dim_power_at_N"] for r in claims])),
                e1_mean_stop_share_of_N_claims=float(np.mean([r["e1_mean_stop_capped_at_N"] / r["N"] for r in claims])),
                null_max=dict(e1=max(r["null_tau0"]["e1"] for r in rows), e2_tau0=max(r["null_tau0"]["e2"] for r in rows),
                              e2_tau1=max(r["null_tau1"]["e2"] for r in rows),
                              fixed_z=max(r["null_tau0"]["fixed_z"] for r in rows)),
                null_mean=dict(e1=float(np.mean([r["null_tau0"]["e1"] for r in rows])),
                               peek50=float(np.mean([r["null_tau0"]["peek50"] for r in rows])),
                               peek50_max=max(r["null_tau0"]["peek50"] for r in rows),
                               fixed_z=float(np.mean([r["null_tau0"]["fixed_z"] for r in rows]))),
                de_power_mean=dict(e2=float(np.mean([r["e2_power_at_N"] for r in rows])),
                                   ict=float(np.mean([r["ict_power_at_N"] for r in rows])),
                                   exact=float(np.mean([r["exact_power_at_N"] for r in rows]))))
    run.save("av_real.json", dict(rows=rows, summary=summ, R=R))
    print(json.dumps(summ, indent=1))
