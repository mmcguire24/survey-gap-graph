"""Refuter r3: independent tests of B3-2 headlines.
F1 (1+sqrt K)^2/4 re-derived by brute-force allocation optimisation (SLSQP, own code); and the same ratio when
   cell variances are those a list actually produces (sensitive items add variance: Var(Y0 + sum_s Z_k)),
   both designs at their own optimal allocation, items independent of each other and of Y0.
F2 real-data K = 2 gains (AALL, KCG97, MPY14) with own weighted-least-squares code and SLSQP allocations.
F3 K = 1: 50/50 efficiency over listdata.datasets().
F4 DGM3 (design effect only in the both-items cell; no liars, no false confessions): closed-form bias and
   interaction-test power from population cell variances, and an own Monte Carlo (own DGM code).
No bound or prevalence is computed with the design effect and liars relaxed together (liars are never relaxed).
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, os.path.join(R4, "sandbox/fields/list_experiments/pipeline"))
import listdata as D, runstamp  # noqa


def wls_cov(cells, w, v, K):
    X = np.array([[1.0] + [float(k in s) for k in range(K)] for s in cells])
    return np.linalg.inv(X.T @ (X * (np.asarray(w) / np.asarray(v))[:, None]))


def best_alloc(cells, v, K, which=None):
    which = list(range(1, K + 1)) if which is None else which
    def f(w):
        w = np.maximum(w, 1e-9)
        try: return float(np.trace(wls_cov(cells, w, v, K)[np.ix_(which, which)]))
        except np.linalg.LinAlgError: return 1e9
    n = len(cells); best = None
    for s in range(6):
        w0 = np.random.default_rng(s).dirichlet(np.ones(n))
        r = minimize(f, w0, method="SLSQP", bounds=[(1e-6, 1)] * n,
                     constraints=[dict(type="eq", fun=lambda w: w.sum() - 1)], options=dict(ftol=1e-14, maxiter=500))
        if best is None or r.fun < best.fun: best = r
    return float(best.fun), best.x.tolist()


def cells_std(K): return [()] + [(k,) for k in range(K)]
def cells_fac(K): return [tuple(s) for r in range(K + 1) for s in itertools.combinations(range(K), r)]


def f1():
    out = []
    for K in (1, 2, 3, 4):
        a_s, _ = best_alloc(cells_std(K), [1.0] * (K + 1), K)
        a_f = np.trace(wls_cov(cells_fac(K), [1 / 2 ** K] * 2 ** K, [1.0] * 2 ** K, K)[1:, 1:])
        out.append(dict(K=K, homosk_ratio=a_s / a_f, closed=(1 + np.sqrt(K)) ** 2 / 4))
    # realistic cell variances: Var(Y0) = s0sq, items independent Bernoulli(p), independent of Y0
    real = []
    for s0sq in (0.5, 0.8, 1.2):
        for p in (0.1, 0.3, 0.5):
            for K in (2, 3, 4, 8):
                v = p * (1 - p)
                vs = [s0sq + len(s) * v for s in cells_std(K)]
                # standard design closed form at optimal allocation, per item: (s0 + sqrt(K) s1)^2
                std = (np.sqrt(s0sq) + np.sqrt(K) * np.sqrt(s0sq + v)) ** 2
                # factorial: equal allocation main-effect contrast (closed form 4(s0sq + K v/2)); for K <= 4 also
                # numerically optimal allocation with GLS
                fac_eq = 4 * (s0sq + K * v / 2)
                if K <= 3:
                    a_f, _ = best_alloc(cells_fac(K), [s0sq + len(s) * v for s in cells_fac(K)], K); fac_opt = a_f / K
                else:
                    fac_opt = None
                real.append(dict(var_Y0=s0sq, p=p, K=K, ratio_vs_fac_equal=std / fac_eq,
                                 ratio_vs_fac_opt=None if fac_opt is None else std / fac_opt,
                                 homosk_claim=(1 + np.sqrt(K)) ** 2 / 4))
    return dict(homoskedastic=out, realistic=real)


def mom(c):
    c = np.asarray(c, float); p = c / c.sum(); y = np.arange(len(c)); m = p @ y
    return float(m), float(p @ (y - m) ** 2), int(c.sum())


def f2():
    out = []
    for a, b in (("AALL1", "AALL2"), ("KCG97_1", "KCG97_2"), ("MPY14_1", "MPY14_2")):
        ra, rb = D.load(a, "raw"), D.load(b, "raw")
        m0, v0, n0 = mom(ra["n0"]); mA, vA, nA = mom(ra["n1"]); mB, vB, nB = mom(rb["n1"])
        pA, pB = np.clip(mA - m0, 0, 1), np.clip(mB - m0, 0, 1)
        N = n0 + nA + nB; rows = []
        for c in (max(0, pA + pB - 1) - pA * pB, 0.0, min(pA, pB) - pA * pB):
            vAB = vA + vB - v0 + 2 * c
            s_opt = (np.sqrt(2 * v0) + np.sqrt(vA) + np.sqrt(vB)) ** 2       # closed form, standard, A-criterion
            s_num, _ = best_alloc(cells_std(2), [v0, vA, vB], 2)
            s_fld = np.trace(wls_cov(cells_std(2), [n0 / N, nA / N, nB / N], [v0, vA, vB], 2)[1:, 1:])
            f_opt, wf = best_alloc(cells_fac(2), [v0, vA, vB, vAB], 2)
            f_eq = np.trace(wls_cov(cells_fac(2), [.25] * 4, [v0, vA, vB, vAB], 2)[1:, 1:])
            # standard design WITH the same extra assumption is not available (no both-items cell), so also report
            # the per-item A-only criterion for the item with the larger prevalence
            rows.append(dict(cov=c, gain_opt_opt=s_opt / f_opt, std_closed_vs_numeric=s_opt - s_num,
                             gain_fielded_vs_fac_equal=s_fld / f_eq, w_fac_opt=wf,
                             se_piA_fielded=float(np.sqrt(wls_cov(cells_std(2), [n0 / N, nA / N, nB / N], [v0, vA, vB], 2)[1, 1] / N)),
                             se_piA_fac_eq=float(np.sqrt(wls_cov(cells_fac(2), [.25] * 4, [v0, vA, vB, vAB], 2)[1, 1] / N))))
        out.append(dict(study=a, n=(n0, nA, nB), var=(v0, vA, vB), pi=(float(pA), float(pB)), rows=rows))
    return out


def f3():
    eff = []
    for k in D.datasets():
        r = D.load(k, "raw"); _, v0, n0 = mom(r["n0"]); _, v1, n1 = mom(r["n1"])
        s0, s1 = np.sqrt(v0), np.sqrt(v1)
        av = lambda w: v0 / (1 - w) + v1 / w
        eff.append(dict(key=k, e5050=(s0 + s1) ** 2 / (2 * (v0 + v1)), w_opt=s1 / (s0 + s1),
                        e_fielded=(s0 + s1) ** 2 / av(n1 / (n0 + n1))))
    e = [x["e5050"] for x in eff]; w = [x["w_opt"] for x in eff]
    return dict(n=len(eff), min_e5050=min(e), median_e5050=float(np.median(e)), w_opt_range=(min(w), max(w)),
                fielded_below_095=[(x["key"], round(x["e_fielded"], 3)) for x in eff if x["e_fielded"] < 0.95])


# ---------------- F4: own DGM3 code
Q0 = np.asarray(D.load("KCG97_1", "raw")["n0"], float); Q0 /= Q0.sum(); CUM = np.cumsum(Q0)
RHO = np.array([[1, .2, .1], [.2, 1, .3], [.1, .3, 1]]); CH = np.linalg.cholesky(RHO)


def gen(rng, n, pA, pB):
    u = rng.standard_normal((n, 3)) @ CH.T
    y0 = np.minimum(np.searchsorted(CUM, norm.cdf(u[:, 0]), side="left"), len(Q0) - 1)
    return y0, (norm.cdf(u[:, 1]) < pA).astype(int), (norm.cdf(u[:, 2]) < pB).astype(int)


def report(rng, y0, za, zb, cell, delta):
    y = y0.copy()
    if cell == "AB":
        y = y - ((rng.random(len(y)) < delta) & (y >= 1))
    return y + za * ("A" in cell) + zb * ("B" in cell)


def f4(reps=2000, n=1800, delta=0.10, pA=.25, pB=.10, seed=99):
    rng = np.random.default_rng(seed)
    big = 2_000_000
    y0, za, zb = gen(rng, big, pA, pB)
    P1 = float(np.mean(y0 >= 1))
    pv = {c: float(report(rng, y0, za, zb, c, delta).var()) for c in ("0", "A", "B", "AB")}
    pm = {c: float(report(rng, y0, za, zb, c, delta).mean()) for c in ("0", "A", "B", "AB")}
    se_inter = np.sqrt(sum(pv.values()) / (n / 4)); mu_inter = pm["AB"] - pm["A"] - pm["B"] + pm["0"]
    power_cf = float(norm.cdf(abs(mu_inter) / se_inter - 1.96) + norm.cdf(-abs(mu_inter) / se_inter - 1.96))
    bias_cf = -delta * P1 / 2
    estA, seA, rej = [], [], []
    for _ in range(reps):
        st = {}
        for c in ("0", "A", "B", "AB"):
            y = report(rng, *gen(rng, n // 4, pA, pB), c, delta); st[c] = (y.mean(), y.var(ddof=1) / (n // 4))
        eA = (st["A"][0] + st["AB"][0] - st["0"][0] - st["B"][0]) / 2; se = np.sqrt(sum(v for _, v in st.values())) / 2
        I = st["AB"][0] - st["A"][0] - st["B"][0] + st["0"][0]
        estA.append(eA); seA.append(se); rej.append(abs(I) > 1.96 * 2 * se)
    estA, seA = np.array(estA), np.array(seA)
    return dict(P_Y0_ge1=P1, bias_closed=bias_cf, bias_mc=float(estA.mean() - pA),
                bias_mcse=float(estA.std(ddof=1) / np.sqrt(reps)),
                coverage_A=float(np.mean(np.abs(estA - pA) <= 1.96 * seA)),
                interaction_mean=mu_inter, power_closed=power_cf, power_mc=float(np.mean(rej)),
                power_mcse=float(np.sqrt(np.mean(rej) * (1 - np.mean(rej)) / reps)),
                n_for_80pct_power=float(((1.96 + 0.8416) * np.sqrt(sum(pv.values()) * 4) / abs(mu_inter)) ** 2))


if __name__ == "__main__":
    with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=99, root=os.path.join(R4, "refute/r3/work/results")) as run:
        res = dict(F1=f1(), F2=f2(), F3=f3(), F4=f4())
        for k, v in res.items(): run.save(k + ".json", v)
        print(json.dumps(res, indent=1, default=str))
