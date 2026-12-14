"""Idea P3: privacy-utility frontier of list designs against randomized response at equal privacy.

Holder-side (eps, delta) protection of a list with control pmf f on 0..J (truthful answers, trait independent of
the control count): every report r = 1..J has LR(r) = f(r-1)/f(r) <= e^eps, and the fully disclosing report J+1
has holder probability f(J) <= delta. (Reports below are benign: they lower the posterior.) Any f on 0..J is
achievable with J Guttman-type (nested threshold) control items, so the design space is the simplex.
Utility: Var(difference in means) with N respondents split equally ~ 2 (Var Y1 + Var Y0) / N,
Var Y1 = Var Y0 + pi (1 - pi) under independence. Var Y0 is concave in f, so minimise it by an LP at each fixed
mean on a fine grid of means.
Comparators at the same eps (delta = 0):
  one-sided RR (Mangat 1994 type): holders say yes, non-holders say yes w.p. e^-eps; Var = lam(1-lam)/(N(1-a)^2)
  Warner RR with p = e^eps/(1+e^eps); Var = [pi(1-pi) + p(1-p)/(2p-1)^2] / N.
Proposition (checked here): delta_min(eps, J) = e^{-eps J}(1 - e^{-eps}) / (1 - e^{-eps (J+1)}), attained only by the
truncated geometric pmf f(y) ~ e^{-eps y}; so no finite list gives (eps, 0) protection."""
import json
import numpy as np
from scipy.optimize import linprog
from common import MAIN, data, privacy_profile


def min_var(J, eps, delta, ngrid=400):
    y = np.arange(J + 1, dtype=float)
    best = (np.inf, None)
    A_ub, b_ub = [], []
    for r in range(1, J + 1):                    # f(r-1) - e^eps f(r) <= 0
        row = np.zeros(J + 1); row[r - 1] = 1; row[r] = -np.exp(eps); A_ub.append(row); b_ub.append(0.0)
    row = np.zeros(J + 1); row[J] = 1; A_ub.append(row); b_ub.append(delta)
    for m in np.linspace(0, J, ngrid):
        r = linprog(y ** 2, A_ub=A_ub, b_ub=b_ub, A_eq=[np.ones(J + 1), y], b_eq=[1.0, m],
                    bounds=[(0, None)] * (J + 1), method="highs")
        if r.status == 0:
            v = r.fun - m * m
            if v < best[0]:
                best = (v, r.x)
    return best


def delta_min(eps, J):
    a = np.exp(-eps)
    return a ** J * (1 - a) / (1 - a ** (J + 1))


def var_list(V0, pi, N):
    return 2 * (2 * V0 + pi * (1 - pi)) / N


def var_rr1(eps, pi, N):
    a = np.exp(-eps); lam = pi + (1 - pi) * a
    return lam * (1 - lam) / (N * (1 - a) ** 2)


def var_warner(eps, pi, N):
    p = np.exp(eps) / (1 + np.exp(eps))
    return (pi * (1 - pi) + p * (1 - p) / (2 * p - 1) ** 2) / N


def main():
    pi, N = 0.2, 1000
    rows = []
    print("Frontier: min Var(Y0) of a list with holder (eps, delta) protection; SE at N=1000, pi=0.2")
    for J in (3, 4, 5):
        for eps in (np.log(2), np.log(3), np.log(5), np.log(10)):
            dm = delta_min(eps, J)
            for delta in (dm * 1.0001, 0.01, 0.05, 0.10):
                if delta < dm:
                    continue
                v, f = min_var(J, eps, delta)
                if f is None:
                    continue
                se_l = np.sqrt(var_list(v, pi, N)); se_1 = np.sqrt(var_rr1(eps, pi, N))
                se_w = np.sqrt(var_warner(eps, pi, N))
                rows.append(dict(J=J, eps=eps, e_eps=float(np.exp(eps)), delta=delta, delta_min=dm, minVarY0=v,
                                 f=f.round(4).tolist(), se_list=se_l, se_rr_onesided=se_1, se_warner=se_w,
                                 n_ratio_list_vs_rr1=(se_l / se_1) ** 2))
                print(f"J={J} e^eps={np.exp(eps):4.1f} delta={delta:.4f} (min {dm:.4f}) VarY0={v:.3f} "
                      f"f={np.round(f,3)} SE list {se_l:.4f} RR1 {se_1:.4f} Warner {se_w:.4f} "
                      f"n-ratio list/RR1 {(se_l/se_1)**2:.2f}")
    # where the real lists sit
    print("\nReal designs: eps_int, delta = f(J), Var(Y0), and the frontier-optimal list at the same (eps, delta)")
    real = []
    for k in MAIN:
        d = data(k)
        p = privacy_profile(d.q0, 0.2)
        y = np.arange(d.J + 1); V0 = float(d.q0 @ y ** 2 - (d.q0 @ y) ** 2)
        eps = max(p["eps_int"], 1e-6)
        vopt, _ = min_var(d.J, eps, p["delta_ceiling"] + 1e-9, ngrid=200)
        dm = delta_min(eps, d.J)
        real.append(dict(key=k, J=d.J, eps_int=p["eps_int"], e_eps=float(np.exp(p["eps_int"])),
                         delta=p["delta_ceiling"], delta_min_at_eps=dm, VarY0=V0, VarY0_opt=vopt,
                         n_ratio_real_vs_rr1=var_list(V0, 0.2, 1) / var_rr1(eps, 0.2, 1)))
        print(f"{k:12s} J={d.J} e^eps_int={np.exp(p['eps_int']):6.2f} delta={p['delta_ceiling']:.3f} "
              f"(min at this eps {dm:.3f}) VarY0 {V0:.3f} frontier {vopt:.3f} n-ratio vs RR1 "
              f"{real[-1]['n_ratio_real_vs_rr1']:.2f}")
    dl = np.array([r["delta"] for r in real]); ee = np.array([r["e_eps"] for r in real])
    summ = dict(median_delta_real=float(np.median(dl)), max_delta_real=float(dl.max()),
                n_delta_over_10pct=int((dl > 0.10).sum()), median_e_eps_real=float(np.median(ee)),
                n_dominated_by_frontier=int(sum(r["VarY0_opt"] < r["VarY0"] - 1e-6 for r in real)),
                median_var_saving=float(np.median([1 - r["VarY0_opt"] / r["VarY0"] for r in real])),
                median_n_ratio_real_vs_rr1=float(np.median([r["n_ratio_real_vs_rr1"] for r in real])))
    print(json.dumps(summ, indent=1))
    json.dump(dict(frontier=rows, real=real, summary=summ), open("frontier_results.json", "w"), indent=1,
              default=float)


if __name__ == "__main__":
    main()
