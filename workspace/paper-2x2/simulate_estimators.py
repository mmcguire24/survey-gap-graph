"""Monte Carlo study of plug-in estimators for the 2x2 (factorial) list experiment. SYNTHETIC DATA ONLY.

DGP (illustrative, not calibrated to any real survey):
  (U_A, U_B, eta) trivariate normal, corr(U_A, U_B) = rho, corr(U_., eta) = 0.3.
  Z_A = 1{U_A > q_A}, pi_A = 0.30; Z_B = 1{U_B > q_B}, pi_B = 0.20.
  Control items: J = 4 per list, independent Bernoulli given eta, logit = -0.4 + 0.8 eta (list A), 0.2 + 0.8 eta (B).
Designs at a fixed number of respondents n (complete randomisation, n/4 per cell):
  F   two lists, (t_A, t_B) crossed. Estimators: raw product DiD; control-variate (CV) DiD
      DiD(R_A R_B) - b1 DiD(R_A) - b2 DiD(R_B), b chosen to minimise the variance estimate (DiD(R_A), DiD(R_B)
      have mean zero under the model, also under cross-list spillover).
  S1  one list (list A's 4 items) with four arms C, +A, +B, +AB (round-1 idea EST4): P11 = DiD(R^2)/2, raw and CV.
  DQ  benchmark: both traits asked directly and answered truthfully (infeasible in practice).
Inference: Neyman variance sum_c Var_c / n_c; delta method for Cov(Z_A, Z_B) = P11 - pi_A pi_B.
Spillover scenarios (F, n = 5000): one-way (A asked first; treatment on A lowers Y_B by 1 for 10% of people)
and two-way (the same people also lower Y_A by 1 when B is treated): raw DiD bias should be 0 and E[dY_A dY_B].

Run: python3 simulate_estimators.py  -> simulate_estimators_results.json
"""
import json, os
import numpy as np
from scipy.stats import multivariate_normal, norm

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 20261213
J = 4
PI_A, PI_B = 0.30, 0.20
CELLS = [(0, 0), (1, 0), (0, 1), (1, 1)]
SGN = np.array([1, -1, -1, 1])
AW = np.array([-0.5, 0.5, -0.5, 0.5])   # pi_A weights (average of the two within-t_B contrasts)
BW = np.array([-0.5, -0.5, 0.5, 0.5])


def truth(rho):
    qa, qb = norm.ppf(1 - PI_A), norm.ppf(1 - PI_B)
    p11 = multivariate_normal(mean=[0, 0], cov=[[1, rho], [rho, 1]]).cdf([-qa, -qb])
    return float(p11), float(p11 - PI_A * PI_B)


def draw(rng, n, rho):
    C = np.array([[1, rho, .3], [rho, 1, .3], [.3, .3, 1]])
    U = rng.multivariate_normal(np.zeros(3), C, size=n)
    za = (U[:, 0] > norm.ppf(1 - PI_A)).astype(int)
    zb = (U[:, 1] > norm.ppf(1 - PI_B)).astype(int)
    eta = U[:, 2]
    ya = rng.binomial(J, 1 / (1 + np.exp(-(-0.4 + 0.8 * eta))))
    yb = rng.binomial(J, 1 / (1 + np.exp(-(0.2 + 0.8 * eta))))
    return ya, za, yb, zb


def cells(n, rng):
    lab = np.repeat(np.arange(4), n // 4)
    rng.shuffle(lab)
    return lab


def est_F(ra, rb, lab, cv):
    X = np.column_stack([ra * rb, ra, rb]).astype(float)
    m = np.array([X[lab == c].mean(0) for c in range(4)])
    S = [np.cov(X[lab == c].T) / (lab == c).sum() for c in range(4)]
    if cv:
        Ssum = sum(S)
        beta = np.linalg.solve(Ssum[1:, 1:], Ssum[1:, 0])
    else:
        beta = np.zeros(2)
    W = [np.array([[SGN[c], -SGN[c] * beta[0], -SGN[c] * beta[1]], [0, AW[c], 0], [0, 0, BW[c]]]) for c in range(4)]
    th = sum(W[c] @ m[c] for c in range(4))
    V = sum(W[c] @ S[c] @ W[c].T for c in range(4))
    p11, pa, pb = th
    g = np.array([1, -pb, -pa])
    return p11, np.sqrt(V[0, 0]), p11 - pa * pb, np.sqrt(g @ V @ g), pa, np.sqrt(V[1, 1])


def est_S1(r, lab, cv):
    X = np.column_stack([r * r, r]).astype(float)
    m = np.array([X[lab == c].mean(0) for c in range(4)])
    S = [np.cov(X[lab == c].T) / (lab == c).sum() for c in range(4)]
    beta = (sum(S)[1, 0] / sum(S)[1, 1]) if cv else 0.0
    # pi_A: arms +A and +AB minus C and +B (R has both items additively)
    W = [np.array([[0.5 * SGN[c], -0.5 * SGN[c] * beta], [0, AW[c]], [0, BW[c]]]) for c in range(4)]
    th = sum(W[c] @ m[c] for c in range(4))
    V = sum(W[c] @ S[c] @ W[c].T for c in range(4))
    p11, pa, pb = th
    g = np.array([1, -pb, -pa])
    return p11, np.sqrt(V[0, 0]), p11 - pa * pb, np.sqrt(g @ V @ g)


def summarise(est, se, tr):
    est, se = np.array(est), np.array(se)
    return dict(bias=float(est.mean() - tr), sd=float(est.std(ddof=1)), mean_se=float(se.mean()),
                coverage95=float(np.mean(np.abs(est - tr) <= 1.96 * se)))


def main(reps=2000):
    rng = np.random.default_rng(SEED)
    out = dict(settings=dict(J=J, pi_A=PI_A, pi_B=PI_B, reps=reps, seed=SEED), runs=[])
    for rho in (0.0, 0.5):
        p11_t, cov_t = truth(rho)
        for n in (1000, 2000, 5000, 10000):
            acc = {k: ([], [], [], []) for k in ("F_raw", "F_cv", "S1_raw", "S1_cv")}
            dq, pa_sd = [], []
            for _ in range(reps):
                ya, za, yb, zb = draw(rng, n, rho)
                lab = cells(n, rng)
                tA = np.array([CELLS[c][0] for c in range(4)])[lab]
                tB = np.array([CELLS[c][1] for c in range(4)])[lab]
                ra, rb = ya + tA * za, yb + tB * zb
                for cv, k in ((False, "F_raw"), (True, "F_cv")):
                    p, s, c, sc, pa, spa = est_F(ra, rb, lab, cv)
                    for lst, v in zip(acc[k], (p, s, c, sc)):
                        lst.append(v)
                    if cv:
                        pa_sd.append(spa)
                r1 = ya + tA * za + tB * zb
                for cv, k in ((False, "S1_raw"), (True, "S1_cv")):
                    vals = est_S1(r1, lab, cv)
                    for lst, v in zip(acc[k], vals):
                        lst.append(v)
                dq.append(np.mean(za * zb))
            row = dict(rho=rho, n=n, p11=p11_t, cov=cov_t, direct_question_sd=float(np.std(dq, ddof=1)),
                       pi_A_se_mean=float(np.mean(pa_sd)))
            for k, (p, s, c, sc) in acc.items():
                row[k] = dict(p11=summarise(p, s, p11_t), cov=summarise(c, sc, cov_t))
            out["runs"].append(row)
            print(rho, n, {k: round(row[k]["p11"]["sd"], 4) for k in acc}, "cov cover",
                  {k: round(row[k]["cov"]["coverage95"], 3) for k in acc}, flush=True)

    # sample size for 80% power (two-sided 5%) to detect cov at rho = 0.5, from the n = 10000 SDs (sd ~ 1/sqrt(n))
    r = [x for x in out["runs"] if x["rho"] == 0.5 and x["n"] == 10000][0]
    out["n_for_80pct_power_cov_rho0.5"] = {k: int(np.ceil((r[k]["cov"]["sd"] * np.sqrt(10000) * (1.96 + 0.8416)
                                                            / r["cov"]) ** 2)) for k in ("F_raw", "F_cv", "S1_raw", "S1_cv")}

    # spillover illustration (population-level bias, checked by simulation)
    spill = []
    rho, n = 0.5, 5000
    p11_t, _ = truth(rho)
    for mode in ("one_way", "two_way"):
        ests, dd = [], []
        for _ in range(500):
            ya, za, yb, zb = draw(rng, n, rho)
            lab = cells(n, rng)
            tA = np.array([CELLS[c][0] for c in range(4)])[lab]
            tB = np.array([CELLS[c][1] for c in range(4)])[lab]
            react = rng.random(n) < 0.10
            dyb = -(react & (yb > 0)).astype(int)                  # Y_B(tA=T) - Y_B(tA=C)
            dya = -(react & (ya > 0)).astype(int) if mode == "two_way" else np.zeros(n, int)
            ra = ya + tB * dya + tA * za
            rb = yb + tA * dyb + tB * zb
            ests.append(est_F(ra, rb, lab, False)[0])
            dd.append(np.mean(dya * dyb))
        spill.append(dict(mode=mode, bias=float(np.mean(ests) - p11_t), mc_se=float(np.std(ests) / np.sqrt(500)),
                          E_dYA_dYB=float(np.mean(dd))))
    out["spillover"] = spill
    return out


if __name__ == "__main__":
    res = main()
    json.dump(res, open(os.path.join(HERE, "simulate_estimators_results.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "runs"}, indent=1))
