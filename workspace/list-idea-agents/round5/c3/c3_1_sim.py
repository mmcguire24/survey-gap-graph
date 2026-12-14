"""Idea c3-1 simulation (ADEMP in ideas.json): size and power of design-effect checks under five kinds of
verification, DGP calibrated to Mississippi (RIS16 control law, pi = 0.653, n = 1319 split 660/659).
Every DGP holds NoLiars and NoFalseConfessions (the sensitive answer is always truthful); the design effect is
the tested assumption. Records r of the control items may disagree with the reported control count
(rate rho, +-1), which the control arm reveals.
Tests (alpha = 0.05):
  BI  : Blair-Imai-type sandwich on raw counts, Bonferroni over 2(J+1) one-sided cells   (no verification)
  A   : z-test of DiM - pi*                                         (aggregate truth only)
  B   : z-test of mean_T(Y - z) - mean_C(Y)                         (individual sensitive truth only)
  C   : sandwich on residuals Y - r, Bonferroni over 2(2J+2) cells  (verified controls only)
  D   : z-test of mean_T(Y - r) - mean_C(Y - r) - pi*               (verified controls + aggregate truth)
  E   : two-proportion z-test of P(Y - r - z != 0) treated vs P(Y - r != 0) control (verified controls + individual truth)
"""
import numpy as np
from statistics import NormalDist
from common import D, runstamp, RESULTS, LISTS

N01 = NormalDist()


def sandwich(t, c, grid, alpha):
    m = 2 * len(grid)
    crit = N01.inv_cdf(1 - alpha / m)
    nt, nc = len(t), len(c)
    for g in grid:
        Ft, Fc, Fc1 = (t <= g).mean(), (c <= g).mean(), (c <= g - 1).mean()
        for diff, se in ((Ft - Fc, np.sqrt(Ft * (1 - Ft) / nt + Fc * (1 - Fc) / nc)),
                         (Fc1 - Ft, np.sqrt(Ft * (1 - Ft) / nt + Fc1 * (1 - Fc1) / nc))):
            if se == 0:
                if diff > 1e-12:
                    return True
            elif diff / se > crit:
                return True
    return False


def ztest(x, y, null=0.0, alpha=0.05):
    se = np.sqrt(x.var(ddof=1) / len(x) + y.var(ddof=1) / len(y))
    diff = x.mean() - y.mean() - null
    if se == 0:
        return abs(diff) > 1e-12
    return abs(diff / se) > N01.inv_cdf(1 - alpha / 2)


def simulate(q0, pi, n, pattern, eps, rho, reps, rng, alpha=0.05):
    J = len(q0) - 1
    rej = {k: 0 for k in ("BI", "A", "B", "C", "D", "E")}
    for _ in range(reps):
        y0 = rng.choice(J + 1, size=n, p=q0)
        z = (rng.random(n) < pi).astype(int)
        e = np.where(rng.random(n) < rho, rng.choice([-1, 1], size=n), 0)
        r = y0 - e
        bad = (r < 0) | (r > J)
        r[bad] = y0[bad]
        y1 = y0.copy()
        if pattern != "none":
            if pattern == "holders_down":
                elig, step = (z == 1) & (y0 >= 1), -1
            elif pattern == "nonholders_up":
                elig, step = (z == 0) & (y0 <= J - 1), 1
            elif pattern == "nonholders_down":
                elig, step = (z == 0) & (y0 >= 1), -1
            elif pattern == "holders_up":
                elig, step = (z == 1) & (y0 <= J - 1), 1
            elif pattern == "random_pm1":
                elig, step = (y0 >= 1) & (y0 <= J - 1), None
            p = min(1.0, eps * n / max(elig.sum(), 1))
            mv = elig & (rng.random(n) < p)
            if step is None:
                y1[mv] = y0[mv] + rng.choice([-1, 1], size=mv.sum())
            else:
                y1[mv] = y0[mv] + step
        T = rng.permutation(n) < n // 2
        Y = np.where(T, y1 + z, y0)
        Yt, Yc, rt, rc, zt = Y[T], Y[~T], r[T], r[~T], z[T]
        rej["BI"] += sandwich(Yt, Yc, range(0, J + 1), alpha)
        rej["A"] += ztest(Yt, Yc, pi, alpha)
        rej["B"] += ztest(Yt - zt, Yc, 0.0, alpha)
        rej["C"] += sandwich(Yt - rt, Yc - rc, range(-J, J + 2), alpha)
        rej["D"] += ztest(Yt - rt, Yc - rc, pi, alpha)
        rej["E"] += ztest((Yt - rt - zt != 0).astype(float), (Yc - rc != 0).astype(float), 0.0, alpha)
    return {k: v / reps for k, v in rej.items()}


with runstamp.Run(__file__, data=[LISTS], seed=2, root=RESULTS) as run:
    rng = np.random.default_rng(2)
    d = D.load("RIS16", coordinate="engine")
    q0 = np.asarray(d.q0)
    n, pi, reps, eps = 1319, 0.653, 2000, 0.06
    res = []
    for rho in (0.0, 0.03):
        for pattern in ("none", "holders_down", "nonholders_up", "nonholders_down", "holders_up", "random_pm1"):
            r = simulate(q0, pi, n, pattern, eps if pattern != "none" else 0.0, rho, reps, rng)
            res.append(dict(rho=rho, pattern=pattern, eps=eps if pattern != "none" else 0.0, **r))
            print(rho, pattern, r, flush=True)
    run.save("c3_1_sim.json", dict(n=n, pi=pi, reps=reps, eps=eps, mc_se_max=0.5 / np.sqrt(reps), rows=res))
    print(run.stamp)
