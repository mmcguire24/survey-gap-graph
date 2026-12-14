"""C4: expected sample / fixed n for one-sided alpha = 0.05 group sequential designs, K = 5 equal looks,
efficacy stopping only, Brownian approximation, by numerical integration (no simulation).
Pocock: constant c; O'Brien-Fleming: c_k = C sqrt(K/k). Fixed n at the same power: drift z_a + z_b."""
import sys, os, json
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

K = 5
GRID = np.linspace(-9, 9, 3601); DX = GRID[1] - GRID[0]
KERN = norm.pdf(GRID[:, None] - GRID[None, :], 0.0, np.sqrt(1.0 / K)) * DX   # driftless increment kernel


def crossing(bounds, mu):
    """bounds on Z scale at t_k = k/K; drift mu on the Brownian B(1). Returns P(stop at k) for k = 1..K.
    Works with X(t) = B(t) - mu t (driftless), so the boundary on X is b sqrt(t) - mu t."""
    dt = 1.0 / K
    t = np.arange(1, K + 1) * dt
    dens = norm.pdf(GRID, 0.0, np.sqrt(dt))
    out = []
    for k in range(K):
        b = bounds[k] * np.sqrt(t[k]) - mu * t[k]
        # fraction of each grid cell [x - DX/2, x + DX/2] lying below the boundary (no step artefact)
        frac = np.clip((b - (GRID - DX / 2)) / DX, 0.0, 1.0)
        out.append(float(np.sum(dens * (1 - frac)) * DX))
        dens = dens * frac
        if k < K - 1:
            dens = KERN @ dens
    return np.array(out)


def bounds_of(kind, Cc):
    k = np.arange(1, K + 1)
    return np.full(K, Cc) if kind == "pocock" else Cc * np.sqrt(K / k)


def design(kind, power, alpha=0.05):
    Cc = brentq(lambda c: crossing(bounds_of(kind, c), 0.0).sum() - alpha, 1.0, 5.0, xtol=1e-9)
    b = bounds_of(kind, Cc)
    mu = brentq(lambda m: crossing(b, m).sum() - power, 0.5, 10.0, xtol=1e-7)
    p = crossing(b, mu)
    t = np.arange(1, K + 1) / K
    en_over_nmax = float((p * t).sum() + (1 - p.sum()) * 1.0)
    mu_fix = norm.ppf(1 - alpha) + norm.ppf(power)
    infl = (mu / mu_fix) ** 2
    return dict(C=float(Cc), drift=float(mu), nmax_over_nfixed=float(infl), EN_over_nmax=en_over_nmax,
                EN_over_nfixed=float(en_over_nmax * infl), alpha_check=float(crossing(b, 0).sum()),
                power_check=float(p.sum()))


with C.Run(__file__, seed=None, root=C.RESULTS) as run:
    out = {f"{kind}_{pw}": design(kind, pw) for kind in ("pocock", "obf") for pw in (0.995, 0.80)}
    run.save("c4.json", out)
    print(json.dumps(out, indent=1))
