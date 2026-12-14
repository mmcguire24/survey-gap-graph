"""C4: expected sample size / fixed n for one-sided alpha = 0.05 group-sequential designs with K = 5 equal looks
(Pocock and O'Brien-Fleming efficacy boundaries, no futility), Brownian approximation, at 99.5% and 80% power.
Numerical integration of the Brownian motion on a fine grid (own code); fixed n at the same power and alpha:
n_fix/n_max = ((z_0.95 + z_power)/delta)^2, delta = drift on the max-information scale. Cross-check by Monte Carlo."""
import os, sys, json
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rr

K = 5
t = np.arange(1, K + 1) / K
GRID = np.linspace(-12, 12, 6001); DX = GRID[1] - GRID[0]


def stop_probs(bnd, delta):
    """bnd: z-boundaries per look; returns P(reject at look k) for S(t) = delta t + B(t)."""
    out = []
    dens = None; prev_t = 0.0
    for k in range(K):
        dt = t[k] - prev_t
        b = bnd[k] * np.sqrt(t[k])
        if dens is None:
            out.append(norm.sf(b, delta * t[k], np.sqrt(t[k])))
            x = GRID * np.sqrt(t[k]) + delta * t[k]
            # represent density on a fixed absolute grid instead
            xs = np.linspace(-12, 12, 6001) * 1.0
            dens = norm.pdf(xs, delta * t[k], np.sqrt(t[k])) * (xs < b)
            X = xs
        else:
            # P(reject at k) = int dens(x) P(x + incr >= b)
            out.append(float(np.sum(dens * norm.sf(b - X - delta * dt, scale=np.sqrt(dt))) * (X[1] - X[0])))
            kern = norm.pdf(X[:, None] - X[None, :] - delta * dt, scale=np.sqrt(dt))  # new x (rows), old x (cols)
            dens = (kern @ dens) * (X[1] - X[0]) * (X < b)
        prev_t = t[k]
    return np.array(out)


def design(kind, alpha=0.05):
    shape = np.ones(K) if kind == "pocock" else np.sqrt(K / np.arange(1, K + 1))   # OBF: c sqrt(K/k)
    c = brentq(lambda c: stop_probs(c * shape, 0.0).sum() - alpha, 1.0, 5.0, xtol=1e-8)
    return c * shape


def ratio(bnd, power, alpha=0.05):
    d = brentq(lambda d: stop_probs(bnd, d).sum() - power, 0.1, 10, xtol=1e-8)
    p = stop_probs(bnd, d)
    EN = float(np.sum(t * p) + (1 - p.sum()) * 1.0)
    nfix = ((norm.ppf(1 - alpha) + norm.ppf(power)) / d) ** 2
    return dict(delta=d, n_max_over_n_fix=1 / nfix, EN_over_n_max=EN, EN_over_n_fix=EN / nfix)


def mc_check(bnd, delta, reps=400000, seed=1):
    rng = np.random.default_rng(seed)
    S = np.cumsum(rng.normal(delta / K, np.sqrt(1 / K), size=(reps, K)), 1)
    hit = S >= bnd * np.sqrt(t)
    first = np.where(hit.any(1), hit.argmax(1), K - 1)
    EN = t[first].mean()
    return dict(power=float(hit.any(1).mean()), EN_over_n_max=float(EN),
                EN_mcse=float(t[first].std() / np.sqrt(reps)))


if __name__ == "__main__":
    with rr.Run(__file__, seed=1, root=rr.RESULTS) as run:
        out = {}
        for kind in ("pocock", "obf"):
            b = design(kind)
            out[kind] = dict(boundaries=b.tolist(), null_size=float(stop_probs(b, 0).sum()))
            for pw in (0.995, 0.8):
                r = ratio(b, pw)
                r["mc"] = mc_check(b, r["delta"])
                r["mc"]["EN_over_n_fix"] = r["mc"]["EN_over_n_max"] * r["n_max_over_n_fix"]
                out[kind][str(pw)] = r
        run.save("c4.json", out)
        print(json.dumps(out, indent=1))
