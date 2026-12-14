"""Population DGMs for the a4 simulations (J = 3). Types (y0, y1, z) with no liars and no false confessions;
returns control and treated count distributions q0 (J+1), q1 (J+2) and the true prevalence."""
import numpy as np
from scipy.stats import binom

J = 3


def _q(shares):
    q0 = np.zeros(J + 1); q1 = np.zeros(J + 2); pi = 0.0
    for (y0, y1, z), s in shares.items():
        q0[y0] += s; q1[y1 + z] += s; pi += s * z
    assert abs(q0.sum() - 1) < 1e-12
    return q0, q1, pi


def interior(pi=0.3, p=0.4):
    g = binom.pmf(np.arange(J + 1), J, p)
    return _q({**{(y, y, 1): pi * g[y] for y in range(J + 1)}, **{(y, y, 0): (1 - pi) * g[y] for y in range(J + 1)}})


def boundary(pi=0.08, deflate=0.0):
    """Holders only at y0 in {0, 1} (type shares zero at y0 = 2, 3); `deflate` of all respondents are
    non-holders with y0 = 3 whose treated-condition count is 2 (a design effect of TV size `deflate`)."""
    g = binom.pmf(np.arange(J + 1), J, 0.5)
    sh = {(0, 0, 1): pi * 0.25, (1, 1, 1): pi * 0.75}
    non = g.copy(); non[0] -= pi * 0.25; non[1] -= pi * 0.75
    for y in range(J + 1):
        sh[(y, y, 0)] = non[y]
    sh[(3, 3, 0)] -= deflate; sh[(3, 2, 0)] = deflate
    assert min(sh.values()) >= 0
    return _q(sh)


DGMS = {
    "N-int": lambda: interior(),
    "N-bnd": lambda: boundary(),
    "A2": lambda: boundary(deflate=0.02),
    "A4": lambda: boundary(deflate=0.04),
}


def sample(q0, q1, n0, n1, rng):
    return rng.multinomial(n0, q0).astype(float), rng.multinomial(n1, q1).astype(float)
