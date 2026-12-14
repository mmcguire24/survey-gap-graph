"""Shared DGP for c2 simulations (reading A unless stated). See NOTES.md ADEMP plan."""
import numpy as np


def expit(x):
    return 1.0 / (1.0 + np.exp(-x))


def brentq(f, lo, hi, tol=1e-12):  # bisection (scipy is not installed in this sandbox)
    flo = f(lo)
    for _ in range(200):
        mid = 0.5 * (lo + hi); fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)

J = 4
A = np.array([-1.5, -0.5, 0.3, 1.0])
GH_X, GH_W = np.polynomial.hermite_e.hermegauss(60)
GH_W = GH_W / GH_W.sum()


def prevalence(b0, b1):
    return float(np.sum(GH_W * expit(b0 + b1 * GH_X)))


def b0_for(pi, b1):
    if pi == 0:
        return -np.inf
    return brentq(lambda b: prevalence(b, b1) - pi, -30, 30)


def draw(rng, n, b0, b1):
    u = rng.standard_normal(n)
    X = (rng.random((n, J)) < expit(A[None, :] + u[:, None])).sum(1)
    Z = (rng.random(n) < (expit(b0 + b1 * u) if np.isfinite(b0) else 0.0)).astype(int)
    return X, Z


def apply_de(rng, X, W, dgm, arm):
    """Design effect on the control count (reading A: the added item is counted iff true)."""
    X = X.copy()
    if dgm in (1, 2, 3):
        up = (X < J) & (rng.random(len(X)) < 0.08)
        X = X + up
    if dgm == 2:
        down = (W == 1) & (X > 0) & (rng.random(len(X)) < 0.25)
        X = X - down
    if dgm == 3 and arm == "S":
        down = (W == 0) & (X > 0) & (rng.random(len(X)) < 0.10)
        X = X - down
    return X


def arm_counts(rng, n, b0, b1, dgm, arm, k=None):
    X, Z = draw(rng, n, b0, b1)
    if arm == "P":
        W = np.zeros(n, int)
    elif arm == "K":
        W = np.ones(n, int) if k in (None, 1) else (rng.random(n) < k).astype(int)
    elif arm == "S":
        W = Z
    elif arm == "C":  # J-item control, no added item, no DE by definition
        return X
    Xd = apply_de(rng, X, W, dgm, arm)
    R = Xd + W
    if dgm == 4 and arm == "P":  # false confession on the impossible item, no DE (only for support-check power)
        R = R + ((X == J) & (rng.random(n) < 0.8))
    return R
