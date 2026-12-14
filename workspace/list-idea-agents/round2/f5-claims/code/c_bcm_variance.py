"""Check le-W3047349512 R3 (Blair, Coppock and Moor 2020 Eq. 2): Var(list) = [pi(1-pi) + 4V(Y0) + 4cov(Y0,Z)]/(N-1)
for a balanced design. Monte Carlo: (a) fixed finite population of N respondents, re-randomised (sample-average
estimand); (b) fresh iid sample of N from a superpopulation each replication (population-prevalence estimand,
the estimand of the direct-question variance pi(1-pi)/N it is compared with)."""
import numpy as np
rng = np.random.default_rng(7)
N, pi, R = 2000, 0.5, 40000
def draw_pop(n, vy0_case):
    z = rng.random(n) < pi
    if vy0_case == 'BCM':      # V(Y0) ~ 0.75, cov(Y0,Z) ~ 0.025: three items, probs tuned
        y0 = rng.binomial(1, 0.5, (n, 3)).sum(1)
        flip = (z & (rng.random(n) < 0.1)) & (y0 < 3)
        y0 = y0 + flip
    else:                      # designed low-variance control list: count almost constant
        y0 = np.where(rng.random(n) < 0.9, 2, rng.integers(0, 4, n))
    return y0.astype(float), z.astype(float)
for case in ['BCM', 'low-variance']:
    y0, z = draw_pop(10**6, case)
    V, C = y0.var(), np.cov(y0, z)[0, 1]
    eq2 = (pi * (1 - pi) + 4 * V + 4 * C) / (N - 1)
    sup = (2 * pi * (1 - pi) + 4 * V + 4 * C) / N
    # (a) finite population fixed
    y0f, zf = draw_pop(N, case)
    est_a = []
    for _ in range(R // 4):
        t = np.zeros(N, bool); t[rng.permutation(N)[:N // 2]] = True
        est_a.append((y0f[t] + zf[t]).mean() - y0f[~t].mean())
    Vf, Cf, pf = y0f.var(ddof=1), np.cov(y0f, zf)[0, 1], zf.mean()
    eq2_f = (pf * (1 - pf) * N / (N - 1) + 4 * Vf + 4 * Cf) / N   # finite-pop version with S^2 terms
    # (b) superpopulation
    est_b = []
    for _ in range(R // 4):
        yy, zz = draw_pop(N, case)
        t = np.zeros(N, bool); t[rng.permutation(N)[:N // 2]] = True
        est_b.append((yy[t] + zz[t]).mean() - yy[~t].mean())
    print(f'{case}: V(Y0)={V:.3f} cov={C:.3f}')
    print(f'  Eq.2 SE {np.sqrt(eq2)*100:.2f} pts | MC SE fixed population {np.std(est_a)*100:.2f} (Neyman exact {np.sqrt(eq2_f)*100:.2f})'
          f' | MC SE fresh samples {np.std(est_b)*100:.2f} | superpop formula {np.sqrt(sup)*100:.2f}')
    dq = 0.6 * 0.4 / N
    print(f'  variance ratio list/direct(pi=0.6): Eq.2 {eq2/dq:.1f}  superpop {sup/dq:.1f}  -> N to match direct at 2000: {eq2/dq*2000:.0f} vs {sup/dq*2000:.0f}')
