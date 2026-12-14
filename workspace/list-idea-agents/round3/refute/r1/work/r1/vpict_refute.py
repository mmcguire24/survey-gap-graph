"""r1 independent checks of A1-VPICT. Own LP formulation (shares normalised by pi, holders' support extended),
own Fisher information, semiparametric MLE on Table 3, parametric bootstrap of the misfit."""
import json, os, sys
import numpy as np
from scipy.optimize import linprog, minimize
from scipy.stats import poisson, norm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "sandbox", "fields", "list_experiments", "pipeline"))
sys.path.insert(0, os.path.join(HERE, "..", "a1"))
from runstamp import Run
import vpict_id as V   # only used for min_misfit in the bootstrap (their LP), and for dists()

def my_obs(pi, th, p, f0, g_c, g_n):
    """Own forward model: non-holders X~f0, compliers X~g_c, noncompliers X~g_n."""
    K = max(len(f0), len(g_c), len(g_n))
    P1 = np.zeros(K + 1); P2 = np.zeros(K + 1)
    for x, m in enumerate(f0):
        P1[x] += (1 - pi) * m * (1 - p); P1[x + 1] += (1 - pi) * m * p
        P2[x] += (1 - pi) * m * p;       P2[x + 1] += (1 - pi) * m * (1 - p)
    for x, m in enumerate(g_c):
        P1[x + 1] += pi * (1 - th) * m; P2[x + 1] += pi * (1 - th) * m
    for x, m in enumerate(g_n):
        P1[x] += pi * th * m; P2[x] += pi * th * m
    return P1, P2

def my_lp(P1, P2, p, kappa=None, extra=3):
    """theta range. Variables: A(x) x<=Ka, b(x), c(x) x<=Ka+extra (holder masses /pi), t(x) for TV.
    pi from my own formula pi = 1 - sum_y y (P1-P2)(y) / (2p-1)... use cumulative identity instead."""
    Ky = len(P1) - 1
    Aid = np.cumsum(P1 - P2)[:-1] / (1 - 2 * p)
    pi = 1 - Aid.sum()
    f0 = Aid / (1 - pi)
    Kh = Ky - 1 + extra
    nb = Kh + 1
    nv = 2 * nb + nb  # b, c, t
    Aeq, beq = [], []
    D = (P1 - (1 - p) * np.r_[Aid, 0] - p * np.r_[0, Aid]) / pi
    Ypad = Kh + 2
    Dp = np.r_[D, np.zeros(Ypad - len(D))]
    for y in range(Ypad):
        r = np.zeros(nv)
        if y - 1 >= 0 and y - 1 < nb: r[y - 1] = 1
        if y < nb: r[nb + y] = 1
        Aeq.append(r); beq.append(Dp[y])
    Aub, bub = [], []
    if kappa is not None:
        fpad = np.r_[f0, np.zeros(nb - len(f0))]
        for x in range(nb):
            for s in (1, -1):
                r = np.zeros(nv); r[x] = s; r[nb + x] = s; r[2 * nb + x] = -1
                Aub.append(r); bub.append(s * fpad[x])
        r = np.zeros(nv); r[2 * nb:] = 1; Aub.append(r); bub.append(2 * kappa)
    c = np.zeros(nv); c[nb:2 * nb] = 1
    kw = dict(A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)] * nv, method="highs")
    if Aub: kw.update(A_ub=np.array(Aub), b_ub=np.array(bub))
    lo = linprog(c, **kw); hi = linprog(-c, **kw)
    return pi, (lo.fun if lo.status == 0 else None), (-hi.fun if hi.status == 0 else None)

def main():
    out = {}
    rng = np.random.default_rng(1)
    # 1. random DGPs, closed form [D0/pi, 1 - D(K+1)/pi] with holders' support = observed support vs my LP
    bad = 0; n = 0; maxerr = 0
    for _ in range(400):
        K = rng.integers(2, 9); p = rng.choice([0.1, 0.2, 0.3, 0.7, 0.75, 0.9]); pi = rng.uniform(0.02, 0.6); th = rng.uniform(0, 1)
        f0 = rng.dirichlet(np.ones(K + 1)); gc = rng.dirichlet(np.ones(K + 1) * 0.5); gn = rng.dirichlet(np.ones(K + 1) * 0.5)
        P1, P2 = my_obs(pi, th, p, f0, gc, gn)
        pih, lo, hi = my_lp(P1, P2, p, extra=0)
        D0 = pi * th * gn[0]; DK1 = pi * (1 - th) * gc[K]
        cf = (D0 / pi, 1 - DK1 / pi)
        e = max(abs(lo - cf[0]), abs(hi - cf[1]), abs(pih - pi)); maxerr = max(maxerr, e)
        n += 1; bad += e > 1e-7
        # theta in set
        assert lo - 1e-9 <= th <= hi + 1e-9
    out["random_closed_form_vs_myLP"] = dict(n=n, disagree=bad, max_err=maxerr)
    # 2. (iii): X indep Z but U dependent on X -> recursion recovers theta (their closed_form)
    bad = 0; maxerr = 0
    for _ in range(300):
        K = rng.integers(2, 9); p = rng.choice([0.2, 0.75]); pi = rng.uniform(0.05, 0.6)
        f = rng.dirichlet(np.ones(K + 1)); u = rng.uniform(0, 1, K + 1)   # P(U=1|X=x,Z=1)
        th = float(f @ u); gn = f * u / th; gc = f * (1 - u) / (1 - th)
        P1, P2 = my_obs(pi, th, p, f, gc, gn)
        cf = V.closed_form(P1, P2, p)
        e = abs(cf["theta_indep"] - th); maxerr = max(maxerr, e); bad += e > 1e-7
    out["indep_recursion_U_dep_X"] = dict(n=300, fail=bad, max_err=maxerr)
    # 3. kappa curve, own LP, holders' support extended by 0 and by 10 cells (Poisson(2) truncated at 15)
    xx = np.arange(16); f = poisson.pmf(xx, 2.0); f /= f.sum()
    kc = {}
    for th in (0.3, 0.4):
        P1, P2 = my_obs(0.2, th, 0.2, f, f, f)
        for ext in (0, 10):
            kc[f"theta{th}_ext{ext}"] = {str(k): my_lp(P1, P2, 0.2, kappa=k, extra=ext)[1:] for k in (0.0, 0.01, 0.02, 0.05, 0.1, 0.2)}
    out["kappa_myLP"] = kc
    # 4. information: K sensitivity of the free-pmf model, and power with null variance
    info = []
    for pi in (0.05, 0.2, 0.4):
        for th in (0.3, 0.4):
            Vp = np.linalg.inv(V.info_param(pi, th, 2.0, 0.2))[1, 1]
            row = dict(pi=pi, theta=th, var_param=Vp)
            for K in (8, 10, 12, 14, 16, 18):
                try:
                    Vs = np.linalg.inv(V.info_semipar(pi, th, 2.0, 0.2, K=K))[1, 1]
                except np.linalg.LinAlgError:
                    row[f"share_K{K}"] = "singular"; continue
                row[f"share_K{K}"] = 1 - Vp / Vs; row[f"ratio_K{K}"] = Vs / Vp
            V0 = np.linalg.inv(V.info_param(pi, 1e-4, 2.0, 0.2))[1, 1]
            z = norm.ppf(0.95) * np.sqrt(V0) + norm.ppf(0.8) * np.sqrt(Vp)
            row["n80_param_altvar"] = (2.486 * np.sqrt(Vp) / th) ** 2
            row["n80_param_nullalt"] = (z / th) ** 2
            info.append(row)
    out["info"] = info
    # 5. Table 3: means, moment pi, semiparametric MLE (X indep of (Z,U), free pmf), Poisson MLE
    n1 = np.array([7, 32, 52, 48, 24, 19, 10, 2, 0, 1.]); n2 = np.array([15, 37, 55, 43, 26, 7, 4, 0, 0, 0.])
    y = np.arange(10); p = 0.75
    m1, m2 = n1 @ y / n1.sum(), n2 @ y / n2.sum()
    out["table3"] = dict(N1=n1.sum(), N2=n2.sum(), mean1=m1, mean2=m2, pi_moment=1 - (m1 - m2) / (2 * p - 1))
    def nll_c(v):
        pi, th = v[0], v[1]; w = np.r_[v[2:], 0.0]; ff = np.exp(w - w.max()); ff /= ff.sum()
        a1 = (1 - pi) * (1 - p) + pi * th; a2 = (1 - pi) * p + pi * th
        q1 = a1 * np.r_[ff, 0] + (1 - a1) * np.r_[0, ff]; q2 = a2 * np.r_[ff, 0] + (1 - a2) * np.r_[0, ff]
        return -(n1 @ np.log(q1 + 1e-300) + n2 @ np.log(q2 + 1e-300))
    best = None
    bnds = [(1e-6, 1 - 1e-6), (0, 1)] + [(-30, 30)] * 8
    for s0 in range(80):
        v0 = np.r_[rng.uniform(0.01, 0.9), rng.uniform(0, 1), rng.normal(0, 2, 8)]
        r = minimize(nll_c, v0, method="L-BFGS-B", bounds=bnds)
        if best is None or r.fun < best.fun: best = r
    pi_s, th_s = best.x[0], best.x[1]
    w = np.r_[best.x[2:], 0.0]; ff = np.exp(w - w.max()); ff /= ff.sum()
    # profile: semipar nll at fixed theta in a grid, to see whether theta is pinned
    prof = {}
    for thf in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
        bb = None
        for s0 in range(30):
            v0 = np.r_[rng.uniform(0.01, 0.9), rng.normal(0, 2, 8)]
            r = minimize(lambda u: nll_c(np.r_[u[0], thf, u[1:]]), v0, method="L-BFGS-B", bounds=[bnds[0]] + bnds[2:])
            if bb is None or r.fun < bb.fun: bb = r
        prof[str(thf)] = dict(nll=bb.fun, pi=bb.x[0])
    def nllp(par):
        pi, th, lam = par
        A1 = (1 - pi) * (1 - p) + pi * th; A2 = (1 - pi) * p + pi * th
        q1 = A1 * poisson.pmf(y, lam) + (1 - A1) * poisson.pmf(y - 1, lam); q2 = A2 * poisson.pmf(y, lam) + (1 - A2) * poisson.pmf(y - 1, lam)
        return -(n1 @ np.log(q1) + n2 @ np.log(q2))
    bp = min((minimize(nllp, s0, bounds=[(1e-6, 1 - 1e-6), (0, 1), (0.01, 10)]) for s0 in [(0.2, 0.4, 2), (0.5, 0.5, 2), (0.05, 0.1, 2)]), key=lambda r: r.fun)
    out["table3"].update(semipar_mle=dict(pi=pi_s, theta=th_s, nll=best.fun, f=ff.tolist(), profile_theta=prof),
                         poisson_mle=dict(pi=bp.x[0], theta=bp.x[1], lam=bp.x[2], nll=bp.fun),
                         LR_poisson_vs_free=2 * (bp.fun - best.fun))
    # unconstrained-a semipar: a in [0,1] implies pi and theta in range? report raw a's
    # 6. parametric bootstrap of min L1 misfit under the fitted Poisson VPICT model (their LP)
    pi, th, lam = bp.x
    A1 = (1 - pi) * (1 - p) + pi * th; A2 = (1 - pi) * p + pi * th
    yy = np.arange(25)
    q1 = A1 * poisson.pmf(yy, lam) + (1 - A1) * poisson.pmf(yy - 1, lam); q2 = A2 * poisson.pmf(yy, lam) + (1 - A2) * poisson.pmf(yy - 1, lam)
    q1 /= q1.sum(); q2 /= q2.sum()
    mis = []
    for b in range(200):
        b1 = rng.multinomial(195, q1).astype(float); b2 = rng.multinomial(187, q2).astype(float)
        top = max(np.nonzero(b1)[0].max(), np.nonzero(b2)[0].max()) + 1
        P1b, P2b = b1[:top + 1] / 195, b2[:top + 1] / 187
        mis.append(V.min_misfit(P1b, P2b, p))
    mis = np.array(mis)
    out["misfit_parametric_bootstrap"] = dict(B=len(mis), median=float(np.median(mis)), q95=float(np.percentile(mis, 95)),
                                              share_ge_0083=float((mis >= 0.0831).mean()))
    return out

if __name__ == "__main__":
    with Run(__file__, seed=1, root=os.path.join(HERE, "results")) as run:
        res = main(); run.save("vpict_refute.json", res)
        print(json.dumps(res, indent=1, default=float)); print("stamp", run.stamp)
