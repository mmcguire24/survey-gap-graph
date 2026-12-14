"""ADEMP simulation for idea B3-2 (plan in ../NOTES.md, written before running).
DGM1: two sensitive items, no design effect in any arm, no liars, no false confessions; correlated Y0, Z_A, Z_B.
DGM2: null, Z_A = Z_B = 0.
DGM3: as DGM1 but a design effect only in the both-items cell: 10% of AB respondents with Y0 >= 1 drop one control
      item (deflation); no liars, no false confessions.
Methods at equal total n = 1800: standard (control + A + B) equal thirds; standard at the optimal allocation
(from the population cell variances); factorial (control, A, B, AB) equal quarters with the main-effect contrast;
interaction contrast test (additivity check). Measures: bias, empirical SE, Wald 95% coverage, relative efficiency
(variance ratio), interaction-test rejection rate; MCSE reported.
"""
import json, os, sys
import numpy as np
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__))
R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, os.path.join(R4, "sandbox", "fields", "list_experiments", "pipeline"))
sys.path.insert(0, HERE)
import listdata as D, runstamp  # noqa: E402
from factorial import opt_alloc  # noqa: E402

Q0 = np.array(D.load("KCG97_1", coordinate="raw")["n0"], float); Q0 /= Q0.sum()
CUM = np.cumsum(Q0)
R = np.array([[1, .2, .1], [.2, 1, .3], [.1, .3, 1]])


def draw(rng, m, piA, piB):
    u = rng.multivariate_normal(np.zeros(3), R, size=m)
    y0 = np.searchsorted(CUM, norm.cdf(u[:, 0]))
    za = (norm.cdf(u[:, 1]) < piA).astype(int); zb = (norm.cdf(u[:, 2]) < piB).astype(int)
    return y0, za, zb


def respond(rng, y0, za, zb, cell, de):
    y = y0.copy()
    if cell == "AB" and de > 0:
        drop = (rng.random(len(y)) < de) & (y >= 1)
        y = y - drop
    return y + (za if "A" in cell else 0) + (zb if "B" in cell else 0)


def one(rng, n, piA, piB, de, w_std_opt):
    out = {}
    def cellstats(cell, m):
        y0, za, zb = draw(rng, m, piA, piB)
        y = respond(rng, y0, za, zb, cell, de)
        return y.mean(), y.var(ddof=1) / m
    # standard equal and optimal
    for nm, w in (("std_eq", [1 / 3] * 3), ("std_opt", w_std_opt)):
        ms = [cellstats(c, int(round(n * wi))) for c, wi in zip(["0", "A", "B"], w)]
        out[nm] = dict(A=(ms[1][0] - ms[0][0], np.sqrt(ms[1][1] + ms[0][1])),
                       B=(ms[2][0] - ms[0][0], np.sqrt(ms[2][1] + ms[0][1])))
    ms = {c: cellstats(c, n // 4) for c in ["0", "A", "B", "AB"]}
    est_A = (ms["A"][0] + ms["AB"][0] - ms["0"][0] - ms["B"][0]) / 2
    est_B = (ms["B"][0] + ms["AB"][0] - ms["0"][0] - ms["A"][0]) / 2
    se = np.sqrt(sum(v for _, v in ms.values())) / 2
    inter = ms["AB"][0] - ms["A"][0] - ms["B"][0] + ms["0"][0]
    out["fac_eq"] = dict(A=(est_A, se), B=(est_B, se), inter=(inter, 2 * se))
    return out


def pop_cell_vars(piA, piB, de, rng, m=400000):
    v = []
    for c in ["0", "A", "B"]:
        y0, za, zb = draw(rng, m, piA, piB); v.append(respond(rng, y0, za, zb, c, de).var())
    return v


def run_dgm(name, piA, piB, de, reps, n, seed):
    rng = np.random.default_rng(seed)
    a_opt, w = opt_alloc([(), (0,), (1,)], pop_cell_vars(piA, piB, de, rng), 2)
    res = {k: {"A": [], "B": []} for k in ("std_eq", "std_opt", "fac_eq")}
    inter = []
    for _ in range(reps):
        o = one(rng, n, piA, piB, de, w)
        for k in res:
            for it in ("A", "B"):
                res[k][it].append(o[k][it])
        inter.append(o["fac_eq"]["inter"])
    truth = {"A": piA, "B": piB}
    summ = {}
    for k in res:
        for it in ("A", "B"):
            e = np.array(res[k][it]); est, se = e[:, 0], e[:, 1]
            cov = np.mean(np.abs(est - truth[it]) <= 1.96 * se)
            summ[f"{k}_{it}"] = dict(bias=float(est.mean() - truth[it]), bias_mcse=float(est.std(ddof=1) / np.sqrt(reps)),
                                     emp_se=float(est.std(ddof=1)), mean_se=float(se.mean()), coverage=float(cov),
                                     coverage_mcse=float(np.sqrt(cov * (1 - cov) / reps)))
    for it in ("A", "B"):
        summ[f"var_ratio_std_opt_over_fac_{it}"] = (summ[f"std_opt_{it}"]["emp_se"] / summ[f"fac_eq_{it}"]["emp_se"]) ** 2
        summ[f"var_ratio_std_eq_over_fac_{it}"] = (summ[f"std_eq_{it}"]["emp_se"] / summ[f"fac_eq_{it}"]["emp_se"]) ** 2
    I = np.array(inter)
    rej = float(np.mean(np.abs(I[:, 0]) > 1.96 * I[:, 1]))
    summ["interaction_rejection"] = rej; summ["interaction_rejection_mcse"] = float(np.sqrt(rej * (1 - rej) / reps))
    summ["w_std_opt"] = w
    return dict(dgm=name, piA=piA, piB=piB, de_AB=de, n=n, reps=reps, summary=summ)


if __name__ == "__main__":
    root = os.path.join(R4, "refute", "r3", "work", "results")
    with runstamp.Run(__file__, data=[D.LISTS_PATH], seed=2026, root=root) as run:
        out = [run_dgm("DGM1_additive", .25, .10, 0.0, 3000, 1800, 2026),
               run_dgm("DGM2_null", 0.0, 0.0, 0.0, 3000, 1800, 2027),
               run_dgm("DGM3_AB_design_effect", .25, .10, 0.10, 3000, 1800, 2028)]
        run.save("mc.json", out)
        print(json.dumps(out, indent=1))
