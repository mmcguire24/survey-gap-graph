"""C1 and C2 (B2-RI). Own simulation of b2's design-based alternatives and of the bounded-null size of the exact
Bonferroni Fisher cell test.

C1 DGMs (definitions from b2/scripts/sim_ri.py docstring): control shapes of KCG97_1, AMJ14_1, RIS16, GLYNN13
(engine coordinate), N in {200, 500, 1000}, N0 = N//2, complete randomization; Z ~ Bernoulli(0.2) independent of Y(0);
A1(e) each respondent with Y(0) >= 1 loses one control item when treated with prob e; A2(e) with prob e reports 0
control items when treated; A3(e) each with Y(0) < J gains one with prob e; e in {0.03, 0.06, 0.10}.
4 x 3 x 9 = 108 alternative cells (b2's NOTES say 81; its run has 108). P = 4 independent populations per cell,
R = 500 assignments each. Tests at 5%: exact Bonferroni (2J min Fisher cell p), z Bonferroni (2J min one-sided z),
own implementation of R list::ict.test (printed Bonferroni p).

C2: RIS16 control shape (engine coordinate), N = 1319, N0 = 676, holders exactly the respondents with Y(0) >= 1
(Z = 1{Y(0) >= 1}, no design effect, no liars: tau in {0,1}, a point of the bounded null). Exact Bonferroni rejection
rate over random assignments. Population: (a) control shape scaled to N by largest remainder; (b) 10 iid draws.
"""
import os, sys, json
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rr

KEYS = ["KCG97_1", "AMJ14_1", "RIS16", "GLYNN13"]
P_POP, R_ASG = 4, 500


def make_pop(q0, N, dgm, e, rng):
    J = len(q0) - 1
    y0 = rng.choice(J + 1, size=N, p=q0)
    z = (rng.random(N) < 0.2).astype(int)
    y1 = y0.copy()
    m = rng.random(N) < e
    if dgm == "A1":
        s = m & (y0 >= 1); y1[s] -= 1
    elif dgm == "A2":
        y1[m] = 0
    elif dgm == "A3":
        s = m & (y0 < J); y1[s] += 1
    return y0, y1 + z


def assign_counts(y0, Y1, J, N0, R, rng):
    N = len(y0)
    c0 = np.zeros((R, J + 1), int); c1 = np.zeros((R, J + 2), int)
    for r in range(R):
        ctrl = np.zeros(N, bool); ctrl[rng.permutation(N)[:N0]] = True
        a = np.bincount(y0[ctrl], minlength=J + 1); b = np.bincount(Y1[~ctrl], minlength=J + 2)
        c0[r] = np.cumsum(a); c1[r] = np.cumsum(b)
    return c0, c1


def run_cell(args):
    key, N, dgm, e, pop, seed = args
    rng = np.random.default_rng(seed)
    n0, n1, J = rr.counts(key)
    q0 = n0 / n0.sum()
    N0 = N // 2; N1 = N - N0
    y0, Y1 = make_pop(q0, N, dgm, e, rng)
    c0, c1 = assign_counts(y0, Y1, J, N0, R_ASG, rng)
    pz, pe = rr.cell_tests(c0, c1, N0, N1, J)
    exact = np.minimum(1, 2 * J * pe.min(1)) <= 0.05
    zb = np.minimum(1, 2 * J * pz.min(1)) <= 0.05
    a0 = np.diff(np.concatenate([np.zeros((R_ASG, 1), int), c0], 1), axis=1)
    a1 = np.diff(np.concatenate([np.zeros((R_ASG, 1), int), c1], 1), axis=1)
    ict = np.array([rr.ict_test(a0[r], a1[r])["p"] <= 0.05 for r in range(R_ASG)])
    return dict(key=key, N=N, dgm=dgm, e=e, pop=pop, exact_bonf=float(exact.mean()), z_bonf=float(zb.mean()),
                ict=float(ict.mean()))


def c2(rng, R=20000):
    n0, n1, J = rr.counts("RIS16")
    N, N0 = 1319, 676
    q0 = n0 / n0.sum()
    raw = q0 * N; base = np.floor(raw).astype(int)
    base[np.argsort(-(raw - base))[:N - base.sum()]] += 1
    pops = {"scaled": np.repeat(np.arange(J + 1), base)}
    for i in range(10):
        pops[f"iid{i}"] = rng.choice(J + 1, size=N, p=q0)
    out = {}
    for name, y0 in pops.items():
        Y1 = y0 + (y0 >= 1)
        RR = R if name == "scaled" else 4000
        c0, c1 = assign_counts(y0, Y1, J, N0, RR, rng)
        pz, pe = rr.cell_tests(c0, c1, N0, N - N0, J)
        rej = np.minimum(1, 2 * J * pe.min(1)) <= 0.05
        blocks = rej[: (RR // 2000) * 2000].reshape(-1, 2000).mean(1)
        out[name] = dict(R=RR, rate=float(rej.mean()), mcse=float(np.sqrt(rej.mean() * (1 - rej.mean()) / RR)),
                         rate_per_2000_block=blocks.round(4).tolist(), y0_counts=np.bincount(y0, minlength=J + 1).tolist())
    iid = [out[f"iid{i}"]["rate"] for i in range(10)]
    out["iid_mean"] = dict(rate=float(np.mean(iid)), mcse=float(np.sqrt(np.mean(iid) * (1 - np.mean(iid)) / 40000)))
    return out


if __name__ == "__main__":
    with rr.Run(__file__, data=[rr.LISTS], seed=20261214, root=rr.RESULTS) as run:
        ss = np.random.SeedSequence(20261214)
        jobs = []
        dgms = [(g, e) for g in ("A1", "A2", "A3") for e in (0.03, 0.06, 0.10)]
        seeds = ss.spawn(len(KEYS) * 3 * len(dgms) * P_POP + 1)
        i = 0
        for key in KEYS:
            for N in (200, 500, 1000):
                for g, e in dgms:
                    for p in range(P_POP):
                        jobs.append((key, N, g, e, p, seeds[i])); i += 1
        with Pool(4) as pool:
            rows = pool.map(run_cell, jobs, chunksize=4)
        rep = {m: [float(np.mean([r[m] for r in rows if r["pop"] == p])) for p in range(P_POP)]
               for m in ("exact_bonf", "z_bonf", "ict")}
        mean = {m: float(np.mean(v)) for m, v in rep.items()}
        se = {m: float(np.std(v, ddof=1) / np.sqrt(P_POP)) for m, v in rep.items()}
        gap = mean["ict"] - mean["exact_bonf"]; part = mean["z_bonf"] - mean["exact_bonf"]
        byN = {N: {m: float(np.mean([r[m] for r in rows if r["N"] == N])) for m in ("exact_bonf", "z_bonf", "ict")}
               for N in (200, 500, 1000)}
        c2out = c2(np.random.default_rng(seeds[-1]))
        summ = dict(n_alt_cells=len(rows) // P_POP, mean_power=mean, mcse_between_populations=se, per_population=rep,
                    gap_ict_minus_exact=gap, z_minus_exact=part, share_of_gap_from_exactness=part / gap,
                    mean_power_by_N=byN, c2=c2out)
        run.save("c1_c2.json", dict(rows=rows, summary=summ, P=P_POP, R=R_ASG))
        print(json.dumps(summ, indent=1))
