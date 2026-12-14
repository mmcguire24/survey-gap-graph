"""Refuter checks for PRIV3. numpy/scipy only. Independent of the proposer's code."""
import json, os
import numpy as np
from scipy.optimize import linprog, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
LISTS = {d["key"]: d for d in json.load(open(os.path.join(HERE, "..", "engine", "data", "lists.json")))["lists"]}
out = {}

# ---------- 1. delta_min closed form, by brute LP (probabilistic/pointwise definition) ----------
def lp_min_fJ(J, E):
    # min f(J) s.t. f(r-1) <= E f(r), sum f = 1, f >= 0
    A = []; b = []
    for r in range(1, J + 1):
        row = np.zeros(J + 1); row[r - 1] = 1; row[r] = -E; A.append(row); b.append(0)
    c = np.zeros(J + 1); c[J] = 1
    res = linprog(c, A_ub=A, b_ub=b, A_eq=[np.ones(J + 1)], b_eq=[1], bounds=[(0, None)] * (J + 1), method="highs")
    return res.fun, res.x

def closed(J, E):
    return (E - 1) / (E ** (J + 1) - 1)

# hockey-stick (standard approximate-DP) delta, holder->nonholder direction only
def hs_delta(f, E):
    J = len(f) - 1
    p1 = np.r_[0, f]; p0 = np.r_[f, 0]
    return np.maximum(0, p1 - E * p0).sum()

def lp_min_hs(J, E):
    # min sum_r t_r s.t. t_r >= p1(r) - E p0(r), t>=0 ; variables f(0..J), t(0..J+1)
    n = J + 1; m = J + 2
    c = np.r_[np.zeros(n), np.ones(m)]
    A = []; b = []
    for r in range(m):
        row = np.zeros(n + m)
        if r >= 1: row[r - 1] += 1          # p1(r) = f(r-1)
        if r <= J: row[r] -= E               # p0(r) = f(r)
        row[n + r] = -1; A.append(row); b.append(0)
    Aeq = [np.r_[np.ones(n), np.zeros(m)]]
    res = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[1], bounds=[(0, None)] * (n + m), method="highs")
    return res.fun, res.x[:n]

rows = []
for J in (2, 3, 4, 5):
    for E in (2, 3, 5, 10):
        v, f = lp_min_fJ(J, E); hs, fh = lp_min_hs(J, E)
        rows.append(dict(J=J, E=E, closed=closed(J, E), lp=v, lp_hockey_stick=hs, f_hs=np.round(fh, 4).tolist()))
        print(f"J={J} e^eps={E}: closed {closed(J,E):.5f} LP {v:.5f} | min hockey-stick delta {hs:.5f} f={np.round(fh,4)}")
out["delta_min"] = rows
print("J=4,e^eps=3 delta_min =", closed(4, 3), "geometric f =", np.round(3.0 ** -np.arange(5) / (3.0 ** -np.arange(5)).sum(), 4))

# two-sided (standard LDP) version: min max over both directions of the pointwise-exposed mass
def lp_two_sided(J, E):
    # variables f, s ; min s ; f(J) <= s, f(0) <= s ; f(r-1) <= E f(r), f(r) <= E f(r-1)
    n = J + 1; A = []; b = []
    for r in range(1, J + 1):
        row = np.zeros(n + 1); row[r - 1] = 1; row[r] = -E; A.append(row); b.append(0)
        row = np.zeros(n + 1); row[r] = 1; row[r - 1] = -E; A.append(row); b.append(0)
    for k in (0, J):
        row = np.zeros(n + 1); row[k] = 1; row[n] = -1; A.append(row); b.append(0)
    c = np.zeros(n + 1); c[n] = 1
    res = linprog(c, A_ub=A, b_ub=b, A_eq=[np.r_[np.ones(n), 0]], b_eq=[1], bounds=[(0, None)] * (n + 1), method="highs")
    return res.fun, res.x[:n]
out["two_sided"] = {}
for J in (3, 4):
    for E in (2, 3, 10):
        s, f = lp_two_sided(J, E); out["two_sided"][f"J{J}_E{E}"] = s
        print(f"two-sided pointwise delta J={J} e^eps={E}: {s:.4f} f={np.round(f,3)}")

# ---------- 2. Efficiency: DiM vs efficient (ML) estimator vs RR at equal one-sided eps ----------
def fisher_pi(f, pi, n0, n1, f_known=False):
    """Asymptotic Var(pi_hat) of the MLE: control arm n0 ~ f, treatment n1 ~ (1-pi) f + pi shift(f).
    Free parameters: pi and f(0..J-1) (f(J)=1-sum). Info from multinomial: sum_r (d p_r)(d p_r)'/p_r."""
    J = len(f) - 1
    k = J  # free f params
    def dp_treat():
        g = np.r_[(1 - pi) * f, 0] + np.r_[0, pi * f]
        D = np.zeros((J + 2, 1 + k))
        D[:, 0] = np.r_[0, f] - np.r_[f, 0]
        for j in range(k):
            e = np.zeros(J + 1); e[j] = 1; e[J] = -1
            D[:, 1 + j] = np.r_[(1 - pi) * e, 0] + np.r_[0, pi * e]
        return g, D
    def dp_ctrl():
        D = np.zeros((J + 1, 1 + k))
        for j in range(k):
            D[j, 1 + j] = 1; D[J, 1 + j] = -1
        return f, D
    I = np.zeros((1 + k, 1 + k))
    for (p, D), n in ((dp_treat(), n1), (dp_ctrl(), n0)):
        ok = p > 1e-15
        I += n * (D[ok].T / p[ok]) @ D[ok]
    if f_known:
        return 1 / I[0, 0]
    return np.linalg.inv(I)[0, 0]

def var_dim(f, pi, N):
    y = np.arange(len(f)); V0 = f @ y**2 - (f @ y)**2
    return 2 * (2 * V0 + pi * (1 - pi)) / N

def var_rr1(E, pi, N):
    a = 1 / E; lam = pi + (1 - pi) * a
    return lam * (1 - lam) / (N * (1 - a) ** 2)

def var_warner(E, pi, N):
    p = E / (1 + E)
    return (pi * (1 - pi) + p * (1 - p) / (2 * p - 1) ** 2) / N

def min_var_dim(J, E, delta, ngrid=400):
    y = np.arange(J + 1.0); A = []; b = []
    for r in range(1, J + 1):
        row = np.zeros(J + 1); row[r - 1] = 1; row[r] = -E; A.append(row); b.append(0)
    row = np.zeros(J + 1); row[J] = 1; A.append(row); b.append(delta)
    best = (np.inf, None)
    for m in np.linspace(0, J, ngrid):
        r = linprog(y**2, A_ub=A, b_ub=b, A_eq=[np.ones(J + 1), y], b_eq=[1, m], bounds=[(0, None)] * (J + 1), method="highs")
        if r.status == 0 and r.fun - m * m < best[0]:
            best = (r.fun - m * m, r.x)
    return best

pi, N = 0.2, 1000
eff = []
for J in (3, 4):
    for E in (2, 3, 5):
        dm = closed(J, E)
        for delta in (dm * 1.0001, 0.05, 0.10):
            if delta < dm: continue
            v, f = min_var_dim(J, E, delta)
            geo = E ** -np.arange(J + 1.0); geo /= geo.sum()
            if f is None: f = geo.copy()
            f = np.clip(f, 0, None); f /= f.sum()
            geo = E ** -np.arange(J + 1.0); geo /= geo.sum()
            row = dict(J=J, E=E, delta=round(delta, 4), f_dimopt=np.round(f, 3).tolist(),
                       n_ratio_dim_vs_rr1=var_dim(f, pi, N) / var_rr1(E, pi, N),
                       n_ratio_dim_vs_warner=var_dim(f, pi, N) / var_warner(E, pi, N))
            # efficient estimator at the DiM-optimal design (cells with f=0 are dropped -> shorter list)
            fs = f[f > 1e-9]
            if len(fs) >= 2:
                row["n_ratio_ML_vs_rr1_dimopt"] = fisher_pi(fs, pi, N / 2, N / 2) / var_rr1(E, pi, N)
            # efficient estimator at the geometric design (delta = delta_min), 50/50 and optimal split, f known
            row["n_ratio_ML_geo_5050"] = fisher_pi(geo, pi, N / 2, N / 2) / var_rr1(E, pi, N)
            bestsplit = minimize_scalar(lambda s: fisher_pi(geo, pi, N * s, N * (1 - s)), bounds=(0.01, 0.99), method="bounded")
            row["n_ratio_ML_geo_bestsplit"] = bestsplit.fun / var_rr1(E, pi, N); row["best_ctrl_share"] = bestsplit.x
            row["n_ratio_ML_geo_fknown"] = fisher_pi(geo, pi, 0, N, f_known=True) / var_rr1(E, pi, N)
            row["n_ratio_DiM_geo"] = var_dim(geo, pi, N) / var_rr1(E, pi, N)
            eff.append(row)
            print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()}))
out["efficiency"] = eff

# ---------- 3. Real lists: KCG97 delta, GLYNN13 LR, and sampling noise on the LR ----------
rng = np.random.default_rng(1)
real = {}
for k in ("KCG97_1", "GLYNN13"):
    n0 = np.array(LISTS[k]["n0"], float); f = n0 / n0.sum(); J = len(f) - 1
    lr = f[:-1] / f[1:]
    boot = []
    for _ in range(4000):
        fb = rng.multinomial(int(n0.sum()), f) / n0.sum()
        with np.errstate(divide="ignore"):
            boot.append(fb[J - 1] / fb[J] if fb[J] > 0 else np.inf)
    boot = np.array(boot)
    real[k] = dict(f=np.round(f, 4).tolist(), delta=f[J], LR=np.round(lr, 2).tolist(),
                   LR_top_interior_boot_q=[float(np.quantile(boot, q)) for q in (0.025, 0.5, 0.975)],
                   share_boot_inf=float(np.mean(np.isinf(boot))))
    print(k, real[k])
# how many real lists have any interior LR estimated from <= 15 control obs in the denominator cell
small = [k for k, d in LISTS.items() if k != "RIS16_yes" and min(d["n0"][1:]) <= 15]
real["lists_with_sparse_cell_le15"] = small
print("lists whose interior LR rests on a control cell with <=15 obs:", len(small), small)
out["real"] = real
json.dump(out, open(os.path.join(HERE, "check_results.json"), "w"), indent=1, default=float)
