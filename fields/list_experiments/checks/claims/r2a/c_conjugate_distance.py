# Run: python3 c_conjugate_distance.py. 2026-12-13 printed: posterior-mean bias +0.0607/+0.0826/+0.1022 at b=0.2/0.3/0.45, coverage 0.821/0.739/0.748 (list alone 0.95); b=2 bias +0.0459.
"""Check le-W7124448000 R3/R4: conjugate-distance prior N(delta_D, max((delta_D - delta_S)^2, sigma_D^2)) built from a
biased direct-item estimate; claimed to stay unbiased as direct-item misreporting rises. Normal approximation:
list estimate S ~ N(theta, s^2), direct estimate D ~ N(theta + b, sD^2); posterior mean and 95% interval."""
import numpy as np
rng = np.random.default_rng(11)
theta, s, sD, R = 1.0, 0.30, 0.10, 200000
print('bias b of direct item | posterior-mean bias | coverage of 95% interval | list-only coverage')
for b in [0.0, 0.1, 0.2, 0.3, 0.45, 0.6, 1.0, 2.0]:
    S = theta + s * rng.standard_normal(R)
    D = theta + b + sD * rng.standard_normal(R)
    v = np.maximum((D - S) ** 2, sD ** 2)
    prec = 1 / s ** 2 + 1 / v
    mean = (S / s ** 2 + D / v) / prec
    sd = np.sqrt(1 / prec)
    cov = np.mean(np.abs(mean - theta) <= 1.96 * sd)
    print(f'{b:5.2f} | {mean.mean() - theta:+.4f} | {cov:.3f} | {np.mean(np.abs(S - theta) <= 1.96 * s):.3f}')
