# Run: python3 -I f5_3_bcm_eq2.py. Printed 2026-12-13: Eq.2 SE 4.09 pts, ratio 13.96, N 27917; population-estimand SE 4.24,
#   ratio 14.99, N 29985; RMSE-indifference bias (N=500/1000/2000): Eq.2 7.89/5.58/3.94, corrected 8.20/5.80/4.10 pts;
#   ratio understatement at V=0.15,cov=0: 1.29x; V=0.10,cov=-0.05: 1.55x; MC fresh samples (20000 reps) SE 4.25
"""F5-3 check: Blair, Coppock and Moor (2020) Eq. 2, Var(list DiM) = [pi*(1-pi*) + 4V(Y0) + 4cov(Y0,D*)]/(N-1), is the
Neyman variance for the N subjects in hand. For the population prevalence under iid sampling and complete
randomization (N/2 per arm) the variance is [2 pi*(1-pi*) + 4V + 4cov]/N (Eq. 2 plus pi*(1-pi*)/N). Direct question
(Eq. 1): pi(1-pi)/(N-1) with pi = pi* + delta. BCM's example: N 2000, pi* 0.5, delta 0.1, V 0.75, cov 0.025."""
import numpy as np

pis, dlt, V, C = 0.5, 0.1, 0.75, 0.025
pd = pis + dlt
def eq2(N, V=V, C=C): return (pis * (1 - pis) + 4 * V + 4 * C) / (N - 1)
def pop(N, V=V, C=C): return (2 * pis * (1 - pis) + 4 * V + 4 * C) / N
def eq1(N): return pd * (1 - pd) / (N - 1)
N = 2000
print(f"Eq.2 SE {100*np.sqrt(eq2(N)):.2f} pts, ratio {eq2(N)/eq1(N):.2f}, N to match {N*eq2(N)/eq1(N):.0f}")
print(f"population SE {100*np.sqrt(pop(N)):.2f} pts, ratio {pop(N)/eq1(N):.2f}, N to match {N*pop(N)/eq1(N):.0f}")
for n in (500, 1000, 2000):   # bias at which direct RMSE = list RMSE (direct variance at pi*+delta fixed at 0.6)
    print(f"N={n}: indifference bias Eq.2 {100*np.sqrt(eq2(n)-eq1(n)):.2f}, corrected {100*np.sqrt(pop(n)-eq1(n)):.2f} pts")
for v, c in ((0.15, 0.0), (0.10, -0.05)):
    print(f"V={v} cov={c}: ratio understated by {pop(N, v, c)/eq2(N, v, c):.2f}x")
# Monte Carlo: superpopulation with V(Y0)=0.75 and cov(Y0,D*)=0.025 exactly: D* ~ Bern(.5); Y0 = 1.5 + a(D*-.5) + e
rng = np.random.default_rng(11); a = C / 0.25; se = np.sqrt(V - a * a * 0.25)
est = []
for _ in range(20000):
    d = rng.random(N) < pis; y0 = 1.5 + a * (d - 0.5) + rng.normal(0, se, N)
    t = np.zeros(N, bool); t[rng.permutation(N)[:N // 2]] = True
    est.append((y0[t] + d[t]).mean() - y0[~t].mean())
print(f"MC fresh-sample SE {100*np.std(est):.2f} pts (corrected formula {100*np.sqrt(pop(N)):.2f})")
