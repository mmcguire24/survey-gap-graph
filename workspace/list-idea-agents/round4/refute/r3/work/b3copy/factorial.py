"""Idea B3-2: weighing-design (factorial) lists for K sensitive items, and optimal allocation (design theory).

Model (assumptions: randomization, no design effect extended to every arm -- adding any set of sensitive items moves
no control answer and no other sensitive answer --, no liars, no false confessions): a respondent in cell s (a subset
of the K sensitive items) reports Y = Y0 + sum_{k in s} Z_k. Cell means are mu_0 + sum_{k in s} pi_k.

Part 1  closed forms checked numerically: GLS variance of each pi_k under (a) the Blair-Imai multi-item design
        (control + K one-item arms) at its optimal allocation, (b) the 2^K factorial; homoskedastic ratio
        (1 + sqrt K)^2 / 4; lower bound 4 sigma^2/n for any single-count design (centred column norm <= n/4).
Part 2  real data, K = 2 (the three studies in the 31 whose two lists share one control arm: AALL, KCG97, MPY14):
        cell variances from the counts; the both-items cell variance is identified up to Cov(Z_A, Z_B), taken over
        its Frechet range; variance of (pi_A, pi_B) at equal total n for the published allocation, the optimal
        standard allocation, the equal factorial and the optimal factorial; holder ceiling exposure.
Part 3  K = 1 on all 31 datasets: Neyman-optimal treated share and the efficiency of 50/50 and of the fielded split.
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, os.path.join(R4, "sandbox", "fields", "list_experiments", "pipeline"))
import listdata as D, runstamp  # noqa: E402


def gls_cov(cells, w, var, K):
    """Asymptotic n*Cov of GLS (mu0, pi_1..pi_K) with cell weights w (shares of n) and cell variances var."""
    X = np.array([[1.0] + [1.0 if k in s else 0.0 for k in range(K)] for s in cells])
    W = np.diag(np.asarray(w) / np.asarray(var))
    return np.linalg.inv(X.T @ W @ X)


def a_crit(cells, w, var, K):
    C = gls_cov(cells, w, var, K)
    return float(np.trace(C[1:, 1:]))


def opt_alloc(cells, var, K):
    def f(th):
        w = np.exp(th) / np.exp(th).sum()
        try:
            return a_crit(cells, w, var, K)
        except np.linalg.LinAlgError:
            return 1e9
    best = None
    for s in range(5):
        th0 = np.random.default_rng(s).normal(0, .3, len(cells))
        r = minimize(f, th0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-9, fatol=1e-12))
        if best is None or r.fun < best.fun:
            best = r
    w = np.exp(best.x) / np.exp(best.x).sum()
    return float(best.fun), w.tolist()


def part1():
    out = []
    for K in (1, 2, 3, 4, 6, 8):
        std = [()] + [(k,) for k in range(K)]
        fac = [tuple(s) for r in range(K + 1) for s in itertools.combinations(range(K), r)]
        a_std, w_std = opt_alloc(std, [1.0] * len(std), K)
        a_fac = a_crit(fac, [1 / len(fac)] * len(fac), [1.0] * len(fac), K)
        out.append(dict(K=K, per_item_var_std_opt=a_std / K, closed_std=(1 + np.sqrt(K)) ** 2,
                        per_item_var_factorial_equal=a_fac / K, closed_fac=4.0,
                        ratio=a_std / a_fac, closed_ratio=(1 + np.sqrt(K)) ** 2 / 4,
                        control_share_std_opt=w_std[0], closed_control_share=np.sqrt(K) / (K + np.sqrt(K))))
    return out


def moments(counts):
    c = np.asarray(counts, float); p = c / c.sum(); y = np.arange(len(c))
    m = float(p @ y); return m, float(p @ (y - m) ** 2), int(c.sum()), p


def part2():
    pairs = [("AALL1", "AALL2"), ("KCG97_1", "KCG97_2"), ("MPY14_1", "MPY14_2")]
    res = []
    for a, b in pairs:
        ra, rb = D.load(a, coordinate="raw"), D.load(b, coordinate="raw")
        assert ra["n0"] == rb["n0"], "expected a shared control arm"
        J = ra["J"]
        m0, v0, n0, p0 = moments(ra["n0"]); mA, vA, nA, pA = moments(ra["n1"]); mB, vB, nB, pB = moments(rb["n1"])
        piA, piB = float(np.clip(mA - m0, 0, 1)), float(np.clip(mB - m0, 0, 1))
        cov_lo, cov_hi = max(0.0, piA + piB - 1) - piA * piB, min(piA, piB) - piA * piB
        N = n0 + nA + nB
        std = [(), (0,), (1,)]; fac = [(), (0,), (1,), (0, 1)]
        rows = []
        for cov in (cov_lo, 0.0, cov_hi):
            vAB = vA + vB - v0 + 2 * cov
            var_std = [v0, vA, vB]; var_fac = [v0, vA, vB, vAB]
            a_pub = a_crit(std, [n0 / N, nA / N, nB / N], var_std, 2)
            a_std_eq = a_crit(std, [1 / 3] * 3, var_std, 2)
            a_std_opt, w_std = opt_alloc(std, var_std, 2)
            a_fac_eq = a_crit(fac, [1 / 4] * 4, var_fac, 2)
            a_fac_opt, w_fac = opt_alloc(fac, var_fac, 2)
            rows.append(dict(cov_ZA_ZB=cov, var_AB=vAB, A_published=a_pub, A_std_equal=a_std_eq,
                             A_std_opt=a_std_opt, w_std_opt=w_std, A_fac_equal=a_fac_eq, A_fac_opt=a_fac_opt,
                             w_fac_opt=w_fac, gain_std_opt_over_fac_opt=a_std_opt / a_fac_opt,
                             gain_published_over_fac_equal=a_pub / a_fac_eq,
                             se_piA_published_at_N=float(np.sqrt(gls_cov(std, [n0 / N, nA / N, nB / N], var_std, 2)[1, 1] / N)),
                             se_piA_fac_equal_at_N=float(np.sqrt(gls_cov(fac, [.25] * 4, var_fac, 2)[1, 1] / N))))
        # holder ceiling exposure (share of A-arm respondents fully revealed as A-holders), raw coordinates:
        # a YES-coded list reveals at count J+1; a NO-coded list (MPY14) reveals a holder of the sensitive answer at 0.
        yes = ra["meta"]["coding"] == "sensitive_answer_yes"
        revA = float(pA[J + 1] if yes else pA[0]); revB = float(pB[J + 1] if yes else pB[0])
        res.append(dict(study=a.split("_")[0] if "_" in a else a[:-1], lists=[a, b], J=J, n=[n0, nA, nB],
                        coding=ra["meta"]["coding"], var_control=v0, var_A=vA, var_B=vB, pi_hat=[piA, piB],
                        cov_range=[cov_lo, cov_hi], rows=rows,
                        reveal_A_standard=revA,
                        reveal_A_factorial_upper=(revA + min(revA, revB)) / 2 if yes else None,
                        note_reveal="factorial: half the A-containing respondents are in the AB cell, where a "
                                    "YES-coded count J+1 no longer singles out A; full A+B reveal needs Y0=J and both "
                                    "items, at most min(revA, revB) of a cell. For NO-coded lists the analogous floor "
                                    "argument applies in mirrored coordinates; not computed."))
    return res


def part3():
    out = []
    for key in D.datasets():
        r = D.load(key, coordinate="raw")
        m0, v0, n0, _ = moments(r["n0"]); m1, v1, n1, _ = moments(r["n1"])
        s0, s1 = np.sqrt(v0), np.sqrt(v1)
        w1 = s1 / (s0 + s1)
        def avar(w): return v0 / (1 - w) + v1 / w
        out.append(dict(key=key, sd0=s0, sd1=s1, opt_treated_share=w1, fielded_treated_share=n1 / (n0 + n1),
                        eff_5050=avar(w1) / avar(0.5), eff_fielded=avar(w1) / avar(n1 / (n0 + n1))))
    return out


if __name__ == "__main__":
    root = os.path.join(R4, "refute", "r3", "work", "results")
    with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=0, root=root) as run:
        p1 = part1(); run.save("part1_closed_forms.json", p1)
        p2 = part2(); run.save("part2_k2_studies.json", p2)
        p3 = part3(); run.save("part3_allocation_31.json", p3)
        e5 = [x["eff_5050"] for x in p3]; ef = [x["eff_fielded"] for x in p3]; w = [x["opt_treated_share"] for x in p3]
        summ = dict(n_datasets=len(p3), eff_5050_min=min(e5), eff_5050_median=float(np.median(e5)),
                    eff_fielded_min=min(ef), eff_fielded_median=float(np.median(ef)),
                    eff_fielded_below_095=[x["key"] for x in p3 if x["eff_fielded"] < 0.95],
                    opt_treated_share_range=[min(w), max(w)], opt_treated_share_median=float(np.median(w)),
                    k2=[dict(study=r["study"], gain_std_opt_over_fac_opt=[x["gain_std_opt_over_fac_opt"] for x in r["rows"]],
                             gain_published_over_fac_equal=[x["gain_published_over_fac_equal"] for x in r["rows"]],
                             se_piA=[(x["se_piA_published_at_N"], x["se_piA_fac_equal_at_N"]) for x in r["rows"]],
                             reveal=(r["reveal_A_standard"], r["reveal_A_factorial_upper"])) for r in p2])
        run.save("summary.json", summ)
        print(json.dumps(p1, indent=1)); print(json.dumps(summ, indent=1))
