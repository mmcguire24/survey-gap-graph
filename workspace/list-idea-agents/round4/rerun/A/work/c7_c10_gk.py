"""C7-C10: posterior P(W1min > 0) under Dirichlet(n + 1/2) arm posteriors (W1min = smallest E|Y1-Y0| consistent with
(q0, q1) under NoLiars + NoFalseConfessions, closed form in common.w1min, checked against the LP in c5_c6_tv.py),
and a Bonferroni type-share test (all 2J+2 Blair-Imai shares, one-sided z at 0.05/(2J+2), unpooled variances).
C7: K DGM of AMJ14_1 (BI shares with negatives set to 0, renormalised), fielded arm sizes, 1000 samples, R = 1000.
C8-C10: 20 placebo splits per dataset with independent seeds per dataset (SeedSequence.spawn), 620 splits."""
import sys, os, json
import numpy as np
from scipy.stats import norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

TOL = 1e-12


def p_pos(rng, a0, a1, R=1000):
    return float(np.mean(C.w1min(C.dirichlet(rng, a0, R), C.dirichlet(rng, a1, R)) > TOL))


def bi_shares(q0, q1):
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    F0m = np.concatenate([[0.0], F0])            # F0m[y] = F0(y-1)
    s1 = F0[:J + 1] - F1[:J + 1]                 # P(y0 = y, z = 1)
    s0 = F1[:J + 1] - F0m[:J + 1]                # P(y0 = y, z = 0)
    return s0, s1


def bonf_rejects(a0, a1, alpha=0.05):
    a0, a1 = np.asarray(a0, float), np.asarray(a1, float)
    n0, n1 = a0.sum(), a1.sum(); J = len(a0) - 1
    F0, F1 = np.cumsum(a0) / n0, np.cumsum(a1) / n1
    z = norm.ppf(1 - alpha / (2 * J + 2))
    v = lambda F, n: np.clip(F * (1 - F), 0, None) / n
    for y in range(J + 1):
        s1 = F0[y] - F1[y]; v1 = v(F0[y], n0) + v(F1[y], n1)
        s0 = F1[y] - (F0[y - 1] if y else 0.0); v0 = v(F1[y], n1) + (v(F0[y - 1], n0) if y else 0.0)
        if s1 + z * np.sqrt(v1) < 0 or s0 + z * np.sqrt(v0) < 0:
            return True
    return False


with C.Run(__file__, data=[C.LISTS], seed=2026, root=C.RESULTS) as run:
    ss = np.random.SeedSequence(2026)
    rng = np.random.default_rng(ss.spawn(1)[0])
    # C7
    n0, n1, J = C.engine_counts("AMJ14_1")
    s0, s1 = bi_shares(n0 / n0.sum(), n1 / n1.sum())
    s0, s1 = np.clip(s0, 0, None), np.clip(s1, 0, None); tot = s0.sum() + s1.sum(); s0, s1 = s0 / tot, s1 / tot
    Q0 = s0 + s1; Q1 = np.zeros(J + 2); Q1[:J + 1] += s0; Q1[1:] += s1
    ps = np.array([p_pos(rng, rng.multinomial(n0.sum(), Q0), rng.multinomial(n1.sum(), Q1)) for _ in range(1000)])
    rate7 = float(np.mean(ps > 0.95))
    c7 = dict(rate=rate7, mcse=float(np.sqrt(rate7 * (1 - rate7) / 1000)), n_zero_shares=int((s0 < 1e-12).sum() + (s1 < 1e-12).sum()),
              Q0=Q0.tolist(), Q1=Q1.tolist(), W1min_population=float(C.w1min(Q0, Q1)[0]), median_p=float(np.median(ps)))
    print("C7", c7, flush=True)
    # placebo splits, independent seeds per dataset
    keys = C.D.datasets()
    child = ss.spawn(len(keys) + 1)[1:]
    rows = []
    for k, sq in zip(keys, child):
        rk = np.random.default_rng(sq)
        raw = C.D.load(k, "raw")
        for r in range(20):
            a0, a1 = C.placebo(raw["n0"], rk)
            rows.append(dict(key=k, J=raw["J"], p=p_pos(rk, a0, a1), bonf=bonf_rejects(a0, a1)))
    P = np.array([x["p"] for x in rows])
    byJ = {J_: float(np.mean([x["p"] > 0.95 for x in rows if x["J"] == J_])) for J_ in (3, 4)}
    nJ = {J_: sum(x["J"] == J_ for x in rows) for J_ in (3, 4)}
    c8 = dict(share_by_J=byJ, n_by_J=nJ, share_all=float(np.mean(P > 0.95)),
              mcse_J4=float(np.sqrt(byJ[4] * (1 - byJ[4]) / nJ[4])))
    b = np.array([x["bonf"] for x in rows])
    c10 = dict(rate=float(b.mean()), n=len(rows), mcse=float(np.sqrt(b.mean() * (1 - b.mean()) / len(rows))))
    print("C8", c8, "\nC10", c10, flush=True)
    # C9 real data
    thr = float(np.quantile(P, 0.95))
    real = []
    for k in keys:
        n0, n1, J = C.engine_counts(k)
        real.append(dict(key=k, p=p_pos(rng, n0, n1), p_R20000=p_pos(rng, n0, n1, R=20000),
                         w1min_plugin=float(C.w1min(n0 / n0.sum(), n1 / n1.sum())[0])))
    above = [x["key"] for x in real if x["p"] > thr]
    above20k = [x["key"] for x in real if x["p_R20000"] > thr]
    c9 = dict(placebo_q95=thr, n_above=len(above), keys_above=above, keys_above_R20000=above20k,
              top=sorted([(x["key"], x["p"], x["p_R20000"]) for x in real], key=lambda t: -t[2])[:6])
    print("C9", c9, flush=True)
    run.save("c7_c10.json", dict(c7=c7, c8=c8, c9=c9, c10=c10, placebo_rows=rows, real_rows=real))
