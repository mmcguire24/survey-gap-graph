"""bi_test_rejects copied verbatim from s3_coverage.py."""
import numpy as np
from scipy.stats import norm


def bi_test_rejects(q0, q1, n0, n1, alpha=0.05):
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    z = norm.ppf(1 - alpha / (2 * J + 2))
    for y in range(J + 1):
        a = F0[y] - F1[y]; va = F0[y] * (1 - F0[y]) / n0 + F1[y] * (1 - F1[y]) / n1
        b = F1[y] - (F0[y - 1] if y else 0.0)
        vb = F1[y] * (1 - F1[y]) / n1 + ((F0[y - 1] * (1 - F0[y - 1]) / n0) if y else 0.0)
        if a + z * np.sqrt(va) < 0 or b + z * np.sqrt(vb) < 0:
            return True
    return False


