"""Identification and information analysis of the variant Poisson item count technique (VPICT; record
le-W4414208267, Q1).

Design (as in the paper): two random groups both report Y_g = X + Q_g, X a non-sensitive count item, W a
non-sensitive binary item with known P(W=1) = p (birth April-December), Z the sensitive trait, U noncompliance
(holders only; a noncomplier gives Q = 0).
    group 1: Q_1 = [1 - (1-Z)(1-W)](1-U)   -> non-holder answers W, compliant holder 1, noncomplier 0
    group 2: Q_2 = [1 - (1-Z)W](1-U)       -> non-holder answers 1-W
theta = P(U=1 | Z=1), pi = P(Z=1).

Latent masses over the count item value x:  A(x) = P(X=x, Z=0),  B(x) = P(X=x, Z=1, U=0),  C(x) = P(X=x, Z=1, U=1).
    P_1(y) = (1-p) A(y) + p A(y-1) + B(y-1) + C(y)
    P_2(y) = p A(y) + (1-p) A(y-1) + B(y-1) + C(y)
Closed forms (proved in NOTES.md):
  (i)  P_1 - P_2 = (1-2p)(A(y) - A(y-1)), so A and pi = 1 - sum A are identified for p != 1/2 by randomization alone.
  (ii) only D(y) = B(y-1) + C(y) is identified beyond A; a compliant holder at x-1 and a noncomplier at x give the
       same answer, so theta is not identified: sharp set [D(0)/pi, 1 - D(K+1)/pi] for X supported on 0..K
       (upper end 1 when X is unbounded, e.g. Poisson).
  (iii) if the holders' count-item distribution equals the non-holders' (X independent of Z), B and C follow by
       recursion and theta is point identified; Poisson is not needed.
Every number is computed inside runstamp.Run.
"""
import json, os, sys
import numpy as np
from scipy.optimize import linprog
from scipy.stats import poisson, norm

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE)
from runstamp import Run  # noqa: E402


# ------------------------------------------------------------------ population model

def dists(pi, theta, p, f0, f1, fc=None):
    """Observed P_1, P_2 (length K+2) for count-item pmfs f0 (non-holders), f1 (compliant holders),
    fc (noncompliers; default f1)."""
    f0, f1 = np.asarray(f0, float), np.asarray(f1, float)
    fc = f1 if fc is None else np.asarray(fc, float)
    K = len(f0) - 1
    A, B, C = (1 - pi) * f0, pi * (1 - theta) * f1, pi * theta * fc
    sh = lambda v: np.r_[0.0, v]          # v(y-1)
    ex = lambda v: np.r_[v, 0.0]          # v(y)
    P1 = (1 - p) * ex(A) + p * sh(A) + sh(B) + ex(C)
    P2 = p * ex(A) + (1 - p) * sh(A) + sh(B) + ex(C)
    return P1, P2


def closed_form(P1, P2, p):
    """A, pi, D and the sharp theta interval of (ii); theta under X independent of Z (iii)."""
    P1, P2 = np.asarray(P1, float), np.asarray(P2, float)
    A = np.cumsum(P1 - P2)[:-1] / (1 - 2 * p)            # x = 0..K
    pi = 1 - A.sum()
    sh = np.r_[0.0, A]
    D = P1 - (1 - p) * np.r_[A, 0.0] - p * sh            # y = 0..K+1
    lo, hi = D[0] / pi, 1 - D[-1] / pi
    # (iii): holders' X pmf = A/(1-pi); B(y) = B(y-1) + pi f(y) - D(y)
    f = A / (1 - pi)
    B = np.zeros(len(A)); prev = 0.0
    for x in range(len(A)):
        B[x] = prev + pi * f[x] - D[x]; prev = B[x]
    theta_ind = 1 - B.sum() / pi
    return dict(A=A, pi=pi, D=D, theta_lo=lo, theta_hi=hi, theta_indep=theta_ind,
                min_A=float(A.min()), min_B_indep=float(B.min()))


def lp_theta(P1, P2, p, kappa=None, slack=1e-9):
    """Sharp bounds on (pi, theta) by LP over A, B, C >= 0 on x = 0..K, with optional TV(holders' X,
    non-holders' X) <= kappa. pi is identified, so it is fixed at its LP value before theta is bounded.
    slack: allowed total L1 misfit of the observed cells (for sample data that violate the model)."""
    P1, P2 = np.asarray(P1, float), np.asarray(P2, float)
    K = len(P1) - 2
    n = K + 1
    # variable layout: A(0..K), B(0..K), C(0..K), e+ e- (2*(K+2) each group), t (abs aux for TV, n)
    nA, nB, nC = 0, n, 2 * n
    ne = 3 * n
    nv = ne + 4 * (K + 2) + n
    rows, rhs = [], []
    for g, (P, pw) in enumerate(((P1, 1 - p), (P2, p))):
        for y in range(K + 2):
            r = np.zeros(nv)
            if y <= K:
                r[nA + y] += pw; r[nC + y] += 1
            if y >= 1:
                r[nA + y - 1] += 1 - pw; r[nB + y - 1] += 1
            base = ne + g * 2 * (K + 2)
            r[base + y] = 1; r[base + (K + 2) + y] = -1     # P = model + e+ - e-
            rows.append(r); rhs.append(P[y])
    Aeq, beq = np.array(rows), np.array(rhs)
    ub_rows, ub_rhs = [], []
    r = np.zeros(nv); r[ne:ne + 4 * (K + 2)] = 1
    ub_rows.append(r); ub_rhs.append(slack)
    bnds = [(0, None)] * nv

    def solve(c, extra_eq=(), extra_ub=()):
        Ae = np.vstack([Aeq] + [e[0][None] for e in extra_eq]) if extra_eq else Aeq
        be = np.r_[beq, [e[1] for e in extra_eq]] if extra_eq else beq
        Au = np.vstack([np.array(ub_rows)] + [e[0][None] for e in extra_ub]) if extra_ub else np.array(ub_rows)
        bu = np.r_[ub_rhs, [e[1] for e in extra_ub]] if extra_ub else np.array(ub_rhs)
        res = linprog(c, A_ub=Au, b_ub=bu, A_eq=Ae, b_eq=be, bounds=bnds, method="highs", options=dict(presolve=False))
        if res.status not in (0, 2):
            raise RuntimeError(f"LP status {res.status}: {res.message}")
        return (res.fun, res.x) if res.status == 0 else (None, None)

    hold = np.zeros(nv); hold[nB:nB + n] = 1; hold[nC:nC + n] = 1
    lo_pi, _ = solve(hold)
    hi_pi, _ = solve(-hold)
    if lo_pi is None or hi_pi is None:
        return None
    hi_pi = -hi_pi
    out = dict(pi_lo=lo_pi, pi_hi=hi_pi)
    pi = (lo_pi + hi_pi) / 2
    extra_ub = [(hold, hi_pi + 1e-12), (-hold, -lo_pi + 1e-12)]
    if kappa is not None:
        # sum_x |pi A(x) - (1-pi)(B+C)(x)| <= 2 kappa pi (1-pi), with t(x) >= +-(...)
        nt = ne + 4 * (K + 2)
        for x in range(n):
            for s in (1, -1):
                r = np.zeros(nv)
                r[nA + x] = s * pi; r[nB + x] = -s * (1 - pi); r[nC + x] = -s * (1 - pi); r[nt + x] = -1
                extra_ub.append((r, 0.0))
        r = np.zeros(nv); r[nt:nt + n] = 1
        extra_ub.append((r, 2 * kappa * pi * (1 - pi) + 1e-9))
    cC = np.zeros(nv); cC[nC:nC + n] = 1
    lo, _ = solve(cC, (), extra_ub)
    hi, _ = solve(-cC, (), extra_ub)
    if lo is None or hi is None:
        return dict(out, theta_lo=None, theta_hi=None)
    # outer interval over the pi range (exact when pi is identified, pi_lo = pi_hi up to solver tolerance)
    return dict(out, theta_lo=(lo / hi_pi if hi_pi > 0 else None),
                theta_hi=(min(1.0, -hi / lo_pi) if lo_pi > 1e-12 else 1.0))


def min_misfit(P1, P2, p):
    """Smallest total L1 change to the two observed pmfs that makes them consistent with the VPICT model."""
    lo, hi = 0.0, 2.0
    if lp_theta(P1, P2, p) is not None:
        return 0.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if lp_theta(P1, P2, p, slack=mid) is None:
            lo = mid
        else:
            hi = mid
    return hi


def kappa_curve(P1, P2, p, kappas=(0.0, 0.01, 0.02, 0.05, 0.1, 0.2, 1.0)):
    """Sharp theta interval when the total-variation distance between holders' and non-holders' count-item
    distributions is at most kappa (kappa = 0: X independent of Z; kappa = 1: no restriction)."""
    return {str(k): lp_theta(P1, P2, p, kappa=max(k, 1e-6)) for k in kappas}


# ------------------------------------------------------------------ information (Poisson truth)

def probs(par, p, ymax, f=None):
    pi, th = par[0], par[1]
    if f is None:
        lam = par[2]
        y = np.arange(ymax + 1)
        f0 = poisson.pmf(y, lam)
    else:
        f0 = f
    a1 = (1 - pi) * (1 - p) + pi * th
    a2 = (1 - pi) * p + pi * th
    P1 = a1 * np.r_[f0, 0] + (1 - a1) * np.r_[0, f0]
    P2 = a2 * np.r_[f0, 0] + (1 - a2) * np.r_[0, f0]
    return np.r_[P1, P2]


def info_param(pi, th, lam, p, ymax=60, h=1e-6):
    par = np.array([pi, th, lam])
    P = probs(par, p, ymax)
    J = np.zeros((len(P), 3))
    for k in range(3):
        e = np.zeros(3); e[k] = h
        J[:, k] = (probs(par + e, p, ymax) - probs(par - e, p, ymax)) / (2 * h)
    m = P > 1e-300
    return 0.5 * (J[m].T / P[m]) @ J[m]          # per respondent, half in each group


def info_semipar(pi, th, lam, p, K=12):
    """X independent of Z and of noncompliance, with a free pmf on 0..K (true pmf Poisson(lam) truncated at K
    and renormalised). Analytic Jacobian: P_g(y) = a_g f(y) + (1-a_g) f(y-1)."""
    y = np.arange(K + 2)
    f = poisson.pmf(np.arange(K + 1), lam); f /= f.sum()
    fe, fs = np.r_[f, 0.0], np.r_[0.0, f]
    a = [(1 - pi) * (1 - p) + pi * th, (1 - pi) * p + pi * th]
    da = [np.array([-(1 - p) + th, pi]), np.array([-p + th, pi])]
    rows, P = [], []
    for g in range(2):
        Pg = a[g] * fe + (1 - a[g]) * fs
        Jg = np.zeros((K + 2, 2 + K))
        Jg[:, :2] = np.outer(fe - fs, da[g])
        for k in range(K):                       # free f(0..K-1); f(K) = 1 - sum
            d = np.zeros(K + 2)
            d[k] += a[g]; d[K] -= a[g]
            d[k + 1] += 1 - a[g]; d[K + 1] -= 1 - a[g]
            Jg[:, 2 + k] = d
        rows.append(Jg); P.append(Pg)
    J, P = np.vstack(rows), np.r_[P[0], P[1]]
    m = P > 0
    return 0.5 * (J[m].T / P[m]) @ J[m]


def n_for_power(sd1, effect, alpha=0.05, power=0.8):
    return ((norm.ppf(1 - alpha) + norm.ppf(power)) * sd1 / effect) ** 2


# ------------------------------------------------------------------ main

def main():
    out = {}
    # 1. closed form vs LP on a grid of population DGPs (Poisson and non-Poisson count items, X dependent on Z)
    grid = []
    K = 12
    x = np.arange(K + 1)
    rng = np.random.default_rng(20261213)
    shapes = {
        "poisson2": poisson.pmf(x, 2.0),
        "poisson1": poisson.pmf(x, 1.0),
        "geometric": 0.4 * 0.6 ** x,
        "uniform0_4": (x <= 4) / 5.0,
        "dirichlet_a": rng.dirichlet(np.ones(K + 1)),
        "dirichlet_b": rng.dirichlet(np.ones(K + 1)),
    }
    for s in shapes:
        shapes[s] = shapes[s] / shapes[s].sum()
    agree, n_cases = 0, 0
    for p in (0.2, 0.75):
        for pi in (0.05, 0.2, 0.4):
            for th in (0.0, 0.3, 0.6):
                for s0 in shapes:
                    for s1 in shapes:
                        P1, P2 = dists(pi, th, p, shapes[s0], shapes[s1])
                        cf = closed_form(P1, P2, p)
                        lp = lp_theta(P1, P2, p)
                        n_cases += 1
                        ok = (abs(cf["pi"] - pi) < 1e-7 and abs(lp["pi_lo"] - lp["pi_hi"]) < 5e-5
                              and abs(cf["theta_lo"] - lp["theta_lo"]) < 5e-5
                              and abs(cf["theta_hi"] - lp["theta_hi"]) < 5e-5)
                        if s0 == s1:
                            ok = ok and abs(cf["theta_indep"] - th) < 1e-7
                        agree += ok
                        grid.append(dict(p=p, pi=pi, theta=th, f0=s0, f1=s1, ok=bool(ok),
                                         theta_lo=lp["theta_lo"], theta_hi=lp["theta_hi"],
                                         theta_indep_formula=cf["theta_indep"]))
    out["grid_check"] = dict(agree=agree, n=n_cases)
    # widths of the identified set without independence
    w = np.array([g["theta_hi"] - g["theta_lo"] for g in grid if g["pi"] > 0])
    out["grid_width"] = dict(min=float(w.min()), median=float(np.median(w)), max=float(w.max()))

    # 2. the paper's simulation design, Poisson count item: theta set without independence, kappa breakdown
    sim = []
    xx = np.arange(16)
    for pi in (0.05, 0.1, 0.2, 0.4):
        for th in (0.3, 0.4):
            f = poisson.pmf(xx, 2.0); f /= f.sum()
            P1, P2 = dists(pi, th, 0.2, f, f)
            cf = closed_form(P1, P2, 0.2)
            kb = kappa_curve(P1, P2, 0.2)
            I = info_param(pi, th, 2.0, 0.2)
            V = np.linalg.inv(I)
            Is = info_semipar(pi, th, 2.0, 0.2)
            Vs = np.linalg.inv(Is)
            sd_p, sd_s = np.sqrt(V[1, 1]), np.sqrt(Vs[1, 1])
            sim.append(dict(pi=pi, theta=th, theta_set_no_indep=[cf["theta_lo"], cf["theta_hi"]],
                            theta_by_kappa=kb, theta_times_f0=th * f[0],
                            sd1_theta_poisson=sd_p, sd1_theta_semipar=sd_s,
                            poisson_info_share=1 - V[1, 1] / Vs[1, 1],
                            sd1_pi_poisson=float(np.sqrt(V[0, 0])), sd1_pi_semipar=float(np.sqrt(Vs[0, 0])),
                            n_power80_poisson=n_for_power(sd_p, th), n_power80_semipar=n_for_power(sd_s, th)))
    out["paper_design"] = sim

    # 3. real data (Table 3 of the paper; p = 0.75 = 9/12, birth April-December; reproduces the printed MLE)
    n1 = np.array([7, 32, 52, 48, 24, 19, 10, 2, 0, 1.])
    n2 = np.array([15, 37, 55, 43, 26, 7, 4, 0, 0, 0.])
    P1, P2 = n1 / n1.sum(), n2 / n2.sum()
    real = {}
    for p in (0.75, 0.74, 0.76):
        cf = closed_form(P1, P2, p)
        mm = min_misfit(P1, P2, p)
        lp = lp_theta(P1, P2, p, slack=mm * 1.001 + 1e-7)
        real[str(p)] = dict(pi_moment=cf["pi"], min_A=cf["min_A"], min_misfit_L1=mm,
                            lp_at_min_misfit=lp, theta_set_plugin=[cf["theta_lo"], cf["theta_hi"]],
                            theta_indep_plugin=cf["theta_indep"])
    # Poisson MLE, to confirm p
    from scipy.optimize import minimize
    y = np.arange(10)

    def nll(par, p):
        pi, th, lam = par
        a1 = (1 - pi) * (1 - p) + pi * th; a2 = (1 - pi) * p + pi * th
        q1 = a1 * poisson.pmf(y, lam) + (1 - a1) * poisson.pmf(y - 1, lam)
        q2 = a2 * poisson.pmf(y, lam) + (1 - a2) * poisson.pmf(y - 1, lam)
        return -(n1 @ np.log(q1) + n2 @ np.log(q2))
    best = min((minimize(nll, s, args=(0.75,), bounds=[(1e-6, 1 - 1e-6), (0, 1), (0.01, 10)])
                for s in [(0.2, 0.4, 2), (0.05, 0.1, 2), (0.5, 0.5, 2), (0.9, 0.9, 2)]), key=lambda r: r.fun)
    real["poisson_mle_p075"] = dict(pi=best.x[0], theta=best.x[1], lam=best.x[2],
                                    printed=dict(pi=0.193, theta=0.404, lam=2.077))
    # nonparametric bootstrap of the moment prevalence (randomization-only estimator)
    rng = np.random.default_rng(7)
    bs = []
    for _ in range(4000):
        b1 = rng.multinomial(int(n1.sum()), P1); b2 = rng.multinomial(int(n2.sum()), P2)
        m1, m2 = b1 @ y / b1.sum(), b2 @ y / b2.sum()
        bs.append(1 - (m1 - m2) / (2 * 0.75 - 1))
    real["pi_moment_bootstrap_95"] = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    out["real"] = real
    return out


if __name__ == "__main__":
    with Run(__file__, seed=20261213, root=os.path.join(HERE, "results")) as run:
        res = main()
        run.save("vpict_results.json", res)
        print(json.dumps(res, indent=1, default=float)[:6000])
        print("stamp", run.stamp)
