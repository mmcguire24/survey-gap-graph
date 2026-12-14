"""C7-C10 (b4-RB1). Posterior probability that the no-design-effect model (with NoLiars + NoFalseConfessions) needs a
design effect, P(W1min > 0 | data), under independent Dirichlet(n + 1/2) posteriors for the control and treated count
laws (R posterior draws). W1min > 0 iff some Blair-Imai type share is negative (checked against the LP minimum of
E|Y1 - Y0| on the 31 datasets). Placebo splits: own random half splits of each raw control arm with an independent
seed per (list, rep) (not artefact_check.placebo_split, whose seed is shared across lists).

C7: K DGM for AMJ14_1 (BI shares, negatives set to 0, renormalised; fielded arm sizes), 1000 samples, R = 1000:
    share of samples with P(W1min > 0) > 0.95.
C8: 20 placebo splits per dataset; share with P > 0.95 among J = 4 datasets (and all).
C9: 31 real datasets vs the 95th percentile of P over the 620 placebo splits.
C10: Bonferroni type-share test (reject if any of the 2J+2 one-sided upper z-bounds at level 0.05/(2J+2) is < 0)
     on the 620 placebo splits.
"""
import os, sys, json
import numpy as np
from scipy.stats import norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rr
L = rr.L


def dirich(rng, n, R):
    g = rng.gamma(np.asarray(n, float) + 0.5, size=(R, len(n)))
    return g / g.sum(1, keepdims=True)


def post_p(rng, n0, n1, R=1000):
    Q0, Q1 = dirich(rng, n0, R), dirich(rng, n1, R)
    s1, s0 = rr.bi_shares(Q0, Q1)
    neg = (s1 < 0).any(1) | (s0 < 0).any(1)
    return float(neg.mean())


def w1min_formula(q0, q1):
    s1, s0 = rr.bi_shares(np.asarray(q0)[None], np.asarray(q1)[None])
    return float(np.clip(-s1, 0, None).sum() + np.clip(-s0, 0, None).sum())


def bonf_test(n0, n1, alpha=0.05):
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    N0, N1 = n0.sum(), n1.sum(); J = len(n0) - 1
    F0, F1 = np.cumsum(n0) / N0, np.cumsum(n1) / N1
    z = norm.ppf(1 - alpha / (2 * J + 2))
    for y in range(J + 1):
        a = F0[y] - F1[y]; va = F0[y] * (1 - F0[y]) / N0 + F1[y] * (1 - F1[y]) / N1
        F0m = F0[y - 1] if y else 0.0
        b = F1[y] - F0m; vb = F1[y] * (1 - F1[y]) / N1 + F0m * (1 - F0m) / N0
        if a + z * np.sqrt(max(va, 0)) < 0 or b + z * np.sqrt(max(vb, 0)) < 0:
            return True
    return False


def bi_projection(q0, q1):
    J = len(q0) - 1
    s1, s0 = rr.bi_shares(np.asarray(q0)[None], np.asarray(q1)[None])
    s1, s0 = np.clip(s1[0], 0, None), np.clip(s0[0], 0, None)
    tot = s1.sum() + s0.sum(); s1, s0 = s1 / tot, s0 / tot
    Q0 = s0 + s1; Q1 = np.zeros(J + 2); Q1[:J + 1] += s0; Q1[1:] += s1
    return Q0, Q1, int((s1 <= 1e-12).sum() + (s0 <= 1e-12).sum())


if __name__ == "__main__":
    with rr.Run(__file__, data=[rr.LISTS], seed=77, root=rr.RESULTS) as run:
        rng = np.random.default_rng(77)
        out = {}
        # check: W1min formula vs LP minimum of E|Y1-Y0| under NoLiars + NoFalseConfessions
        chk = []
        for k in rr.D.datasets():
            d = rr.D.load(k, "engine")
            lp = L.min_share(d, [L.NoLiars(), L.NoFalseConfessions()], lambda m: np.abs(m.y1 - m.y0).astype(float))
            chk.append(abs(lp - w1min_formula(d.q0, d.q1)))
        out["w1min_formula_vs_lp_maxabs"] = float(max(chk))
        # C7
        n0, n1, J = rr.counts("AMJ14_1")
        Q0, Q1, m0 = bi_projection(n0 / n0.sum(), n1 / n1.sum())
        ps = []
        for s in range(1000):
            a0 = rng.multinomial(n0.sum(), Q0); a1 = rng.multinomial(n1.sum(), Q1)
            ps.append(post_p(rng, a0, a1, 1000))
        ps = np.array(ps); r7 = float(np.mean(ps > 0.95))
        out["C7"] = dict(rate=r7, mcse=float(np.sqrt(r7 * (1 - r7) / 1000)), n_zero_shares=m0,
                         Q0=Q0.tolist(), Q1=Q1.tolist(), n0=int(n0.sum()), n1=int(n1.sum()))
        # placebos
        keys = rr.D.datasets()
        rows = []
        for k in keys:
            for rep in range(20):
                a, b, J = rr.placebo(k, rep)
                rows.append(dict(key=k, rep=rep, J=J, p=post_p(rng, a, b, 1000), p_R10000=post_p(rng, a, b, 10000),
                                 bonf=bool(bonf_test(a, b))))
        P = np.array([r["p"] for r in rows]); P10 = np.array([r["p_R10000"] for r in rows])
        J4 = np.array([r["J"] == 4 for r in rows])
        r8 = float(np.mean(P[J4] > 0.95))
        out["C8"] = dict(rate_J4=r8, n_J4=int(J4.sum()), mcse=float(np.sqrt(r8 * (1 - r8) / J4.sum())),
                         rate_J4_R10000=float(np.mean(P10[J4] > 0.95)),
                         rate_J3=float(np.mean(P[~J4] > 0.95)), rate_all=float(np.mean(P > 0.95)))
        # cluster-robust s.e. (20 splits of one dataset are not independent of each other's dataset effect)
        per = [np.mean([r["p"] > 0.95 for r in rows if r["key"] == k]) for k in keys if any(r["key"] == k and r["J"] == 4 for r in rows)]
        out["C8"]["se_by_dataset_cluster"] = float(np.std(per, ddof=1) / np.sqrt(len(per)))
        thr = float(np.quantile(P, 0.95)); thr10 = float(np.quantile(P10, 0.95))
        real = {}
        for k in keys:
            n0, n1, J = rr.counts(k)
            real[k] = dict(p=post_p(rng, n0, n1, 1000), p_R10000=post_p(rng, n0, n1, 10000), bonf=bool(bonf_test(n0, n1)))
        # threshold s.e. by bootstrap over placebo splits
        bt = [np.quantile(rng.choice(P, len(P)), 0.95) for _ in range(2000)]
        out["C9"] = dict(threshold=thr, threshold_boot_se=float(np.std(bt)), threshold_R10000=thr10,
                         above=[k for k, v in real.items() if v["p"] > thr],
                         above_R10000=[k for k, v in real.items() if v["p_R10000"] > thr10],
                         above_claimed_0_9978=[k for k, v in real.items() if v["p"] > 0.9978],
                         real_top=sorted(((v["p"], k) for k, v in real.items()), reverse=True)[:6])
        r10 = float(np.mean([r["bonf"] for r in rows]))
        out["C10"] = dict(rate=r10, n=len(rows), mcse=float(np.sqrt(r10 * (1 - r10) / len(rows))),
                          real_rejections=[k for k, v in real.items() if v["bonf"]])
        run.save("c7_c10.json", dict(summary=out, placebo_rows=rows, real=real, c7_p=ps.tolist()))
        print(json.dumps(out, indent=1))
