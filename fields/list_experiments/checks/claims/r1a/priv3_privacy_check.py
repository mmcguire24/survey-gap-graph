# Run: python3 priv3_privacy_check.py   (needs numpy, scipy; reads ../../../../../bounds/data/lists.json or $LISTLP_DIR/data/lists.json)
# Printed on 2026-12-13: delta_min LP = closed form on all 20 (J,E) cells (max abs diff < 1e-9); ML-vs-RR1 n-ratio at the
# geometric design pi=0.2: 2.30-3.05 (50/50, J=3-5), 2.21-2.96 best split, DiM 3.93-6.25 (3.93-5.2 at J=3,4); f known 0.75-1.00; audit: median f(J) 0.110, 17/31 > 0.10,
# KCG97 0.385, GLYNN13 LR 27.6; rival raises mean holder posterior on 31/31 (mirrored; 29/31 raw), median VarY0 saving 0.46, mean posterior 0.380 -> 0.469.
"""Independent check of PRIV3 (list designs as one-sided privacy mechanisms for holders).

1. delta_min: min f(J) s.t. f(r-1) <= E f(r) (r=1..J), sum f = 1, by LP, against (E-1)/(E^(J+1)-1).
2. Efficiency at equal one-sided eps: asymptotic Var of the ML estimator of pi (control pmf f unknown, learned from a
   control arm) at the geometric design, against one-sided RR (non-holders say yes w.p. 1/E) and Warner RR (p=E/(1+E)).
   Also difference in means (DiM) and ML with f known.
3. Audit of the 31 real control distributions, in the engine's coordinates (lists whose sensitive answer is 'no' are
   mirrored, so holders are always the ones who add 1): ceiling exposure f(J), largest interior LR.
4. The 'variance-dominated at the same (eps_int, delta)' claim: for each list, the design with the same max interior LR
   and the same f(J) that minimises Var(Y0); does it raise the holders' mean posterior (prior 0.2)?
"""
import json, os
import numpy as np
from scipy.optimize import linprog, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
ENG = os.environ.get("LISTLP_DIR", os.path.join(HERE, "..", "..", "..", "..", "..", "bounds"))
LISTS = {d["key"]: d for d in json.load(open(os.path.join(ENG, "data", "lists.json")))["lists"]}
MAIN = [k for k in LISTS if k != "RIS16_yes"]


def closed(J, E):
    return (E - 1) / (E ** (J + 1) - 1)


def lp_min_fJ(J, E):
    A = []
    for r in range(1, J + 1):
        row = np.zeros(J + 1); row[r - 1] = 1; row[r] = -E; A.append(row)
    c = np.zeros(J + 1); c[J] = 1
    res = linprog(c, A_ub=A, b_ub=np.zeros(J), A_eq=[np.ones(J + 1)], b_eq=[1], bounds=[(0, None)] * (J + 1), method="highs")
    return res.fun, res.x


def geo(J, E):
    g = E ** -np.arange(J + 1.0)
    return g / g.sum()


def info_matrix(f, pi, n0, n1):
    """Fisher information for (pi, f_0..f_{J-1}); f_J = 1 - sum."""
    J = len(f) - 1
    g = (1 - pi) * np.r_[f, 0] + pi * np.r_[0, f]
    Dt = np.zeros((J + 2, J + 1)); Dt[:, 0] = np.r_[0, f] - np.r_[f, 0]
    Dc = np.zeros((J + 1, J + 1))
    for j in range(J):
        e = np.zeros(J + 1); e[j] = 1; e[J] = -1
        Dt[:, 1 + j] = (1 - pi) * np.r_[e, 0] + pi * np.r_[0, e]
        Dc[:, 1 + j] = e
    I = np.zeros((J + 1, J + 1))
    for p, D, n in ((g, Dt, n1), (f, Dc, n0)):
        ok = p > 1e-15
        I += n * (D[ok].T / p[ok]) @ D[ok]
    return I


def var_ml(f, pi, n0, n1):
    return np.linalg.inv(info_matrix(f, pi, n0, n1))[0, 0]


def var_ml_fknown(f, pi, n1):
    return 1 / info_matrix(f, pi, 0, n1)[0, 0]


def var_dim(f, pi, N):
    y = np.arange(len(f)); V0 = f @ y ** 2 - (f @ y) ** 2
    return 2 * (2 * V0 + pi * (1 - pi)) / N


def var_rr1(E, pi, N):
    a = 1 / E; lam = pi + (1 - pi) * a
    return lam * (1 - lam) / (N * (1 - a) ** 2)


def var_warner(E, pi, N):
    p = E / (1 + E)
    return (pi * (1 - pi) + p * (1 - p) / (2 * p - 1) ** 2) / N


def min_var(J, E, delta, ngrid=300):
    y = np.arange(J + 1.0); A = []; b = []
    for r in range(1, J + 1):
        row = np.zeros(J + 1); row[r - 1] = 1; row[r] = -E; A.append(row); b.append(0)
    row = np.zeros(J + 1); row[J] = 1; A.append(row); b.append(delta)
    best = (np.inf, None)
    for m in np.linspace(0, J, ngrid):
        r = linprog(y ** 2, A_ub=A, b_ub=b, A_eq=[np.ones(J + 1), y], b_eq=[1, m], bounds=[(0, None)] * (J + 1), method="highs")
        if r.status == 0 and r.fun - m * m < best[0]:
            best = (r.fun - m * m, np.clip(r.x, 0, None) / np.clip(r.x, 0, None).sum())
    return best


def holder_profile(f, pi=0.2):
    p1 = np.r_[0, f]; p0 = np.r_[f, 0]; den = pi * p1 + (1 - pi) * p0
    post = np.where(den > 0, pi * p1 / np.where(den > 0, den, 1), 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        lr = np.where(p0 > 0, p1 / np.where(p0 > 0, p0, 1), np.inf)
    J = len(f) - 1
    return dict(mean_post=float(p1 @ post), p_post80=float(p1[post >= 0.8].sum()), max_int_lr=float(np.max(lr[1:J + 1])))


def mirrored_f(d):
    f = np.array(d["n0"], float)
    if not d["affirmative"]:
        f = f[::-1]
    return f / f.sum()


out = {}
# 1
rows = []
for J in (2, 3, 4, 5, 6):
    for E in (2, 3, 5, 10):
        v, x = lp_min_fJ(J, E)
        rows.append(dict(J=J, E=E, lp=v, closed=closed(J, E), diff=abs(v - closed(J, E)),
                         argmin_is_geometric=bool(np.allclose(x, geo(J, E), atol=1e-7))))
out["delta_min"] = rows
print("delta_min max |LP - closed| =", max(r["diff"] for r in rows), "; argmin geometric in all:",
      all(r["argmin_is_geometric"] for r in rows), "; J=4,E=3:", closed(4, 3))

# 2
eff = []
for pi in (0.1, 0.2, 0.3):
    for J in (3, 4, 5):
        for E in (2, 3, 5):
            g = geo(J, E); N = 1.0
            best = minimize_scalar(lambda s: var_ml(g, pi, s, 1 - s), bounds=(0.02, 0.98), method="bounded")
            eff.append(dict(pi=pi, J=J, E=E,
                            ml_5050=var_ml(g, pi, 0.5, 0.5) / var_rr1(E, pi, N),
                            ml_best=best.fun / var_rr1(E, pi, N), best_ctrl_share=best.x,
                            dim=var_dim(g, pi, N) / var_rr1(E, pi, N),
                            f_known=var_ml_fknown(g, pi, 1.0) / var_rr1(E, pi, N),
                            ml_vs_warner=var_ml(g, pi, 0.5, 0.5) / var_warner(E, pi, N)))
out["efficiency"] = eff
for pi in (0.1, 0.2, 0.3):
    e = [r for r in eff if r["pi"] == pi]
    rng = lambda k: (round(min(r[k] for r in e), 2), round(max(r[k] for r in e), 2))
    print(f"pi={pi}: n-ratio vs one-sided RR  ML 50/50 {rng('ml_5050')}, ML best split {rng('ml_best')}, "
          f"DiM {rng('dim')}, f known {rng('f_known')}; ML vs Warner {rng('ml_vs_warner')}")
e = [r for r in eff if r["pi"] == 0.2 and r["J"] in (3, 4)]
print("pi=0.2, J=3,4 only: ML 50/50", (round(min(r['ml_5050'] for r in e), 2), round(max(r['ml_5050'] for r in e), 2)),
      "DiM", (round(min(r['dim'] for r in e), 2), round(max(r['dim'] for r in e), 2)))

# 3, 4
aud = []
for k in MAIN:
    d = LISTS[k]; f = mirrored_f(d); J = d["J"]
    pr = holder_profile(f)
    v, g = min_var(J, pr["max_int_lr"], f[J] + 1e-9)
    y = np.arange(J + 1.0); V0 = f @ y ** 2 - (f @ y) ** 2
    rival = holder_profile(g)
    # same check in raw (unmirrored) coordinates, as the refuter's script used
    fr = np.array(d["n0"], float); fr /= fr.sum(); prr = holder_profile(fr)
    vr, gr = min_var(J, prr["max_int_lr"], fr[J] + 1e-9)
    aud.append(dict(key=k, J=J, affirmative=d["affirmative"], fJ=float(f[J]), max_int_lr=pr["max_int_lr"],
                    VarY0=V0, rival_VarY0=v, saving=1 - v / V0, mean_post=pr["mean_post"], rival_mean_post=rival["mean_post"],
                    raw_rival_raises=bool(holder_profile(gr)["mean_post"] > prr["mean_post"] + 1e-9)))
out["audit"] = aud
fJ = np.array([a["fJ"] for a in aud])
print(f"audit: median f(J) {np.median(fJ):.3f}; lists f(J)>0.10: {int((fJ > 0.10).sum())}/31; "
      f"KCG97_1 {[a['fJ'] for a in aud if a['key']=='KCG97_1'][0]:.3f}; "
      f"GLYNN13 max interior LR {[a['max_int_lr'] for a in aud if a['key']=='GLYNN13'][0]:.1f}")
print(f"rival: median VarY0 saving {np.median([a['saving'] for a in aud]):.2f}; rival raises mean posterior on "
      f"{sum(a['rival_mean_post'] > a['mean_post'] + 1e-9 for a in aud)}/31 (mirrored), "
      f"{sum(a['raw_rival_raises'] for a in aud)}/31 (raw coordinates); median mean posterior "
      f"{np.median([a['mean_post'] for a in aud]):.3f} -> {np.median([a['rival_mean_post'] for a in aud]):.3f}")
json.dump(out, open(os.path.join(HERE, "priv3_privacy_check_results.json"), "w"), indent=1, default=float)
