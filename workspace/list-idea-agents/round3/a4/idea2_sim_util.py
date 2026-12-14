import numpy as np


def dim_se(c0, c1):
    """Difference in means and its unpooled standard error."""
    out = []
    for c in (c0, c1):
        y = np.arange(len(c)); n = c.sum(); mu = y @ c / n
        out.append(((y - mu) ** 2 @ c / (n - 1)) / n)
    d = np.arange(len(c1)) @ c1 / c1.sum() - np.arange(len(c0)) @ c0 / c0.sum()
    return float(d), float(np.sqrt(sum(out)))
