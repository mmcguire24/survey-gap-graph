"""numpy/math replacements for the few scipy.stats functions used (scipy is not installed in this container)."""
import math
import numpy as np


def _gammq(a, x):
    """Regularized upper incomplete gamma Q(a, x) (Numerical Recipes gser / gcf)."""
    if x <= 0:
        return 1.0
    gln = math.lgamma(a)
    if x < a + 1:
        ap, s, d = a, 1.0 / a, 1.0 / a
        for _ in range(10000):
            ap += 1; d *= x / ap; s += d
            if abs(d) < abs(s) * 1e-15:
                break
        return max(0.0, 1.0 - s * math.exp(-x + a * math.log(x) - gln))
    b = x + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 10000):
        an = -i * (i - a); b += 2
        d = an * d + b; d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c; c = 1e-300 if abs(c) < 1e-300 else c
        d = 1 / d; de = d * c; h *= de
        if abs(de - 1) < 1e-15:
            break
    return math.exp(-x + a * math.log(x) - gln) * h


def chi2_sf(x, df):
    return _gammq(df / 2.0, x / 2.0) if df > 0 else 1.0


def norm_sf(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


def binom_pmf(J, theta):
    return np.array([math.comb(J, k) * theta ** k * (1 - theta) ** (J - k) for k in range(J + 1)])


if __name__ == "__main__":
    for x, df, want in [(3.841459, 1, 0.05), (5.991465, 2, 0.05), (11.0705, 5, 0.05), (0.5, 3, 0.918725),
                        (30.0, 10, 0.000857)]:
        print(x, df, chi2_sf(x, df), want)
    print(norm_sf(1.959964), 0.025)
