"""Artefact and null checks for cross-list findings (own-miss kinds K3 'noise read as signal', 5 cases, and
K5 'true by construction', 7 cases).

1. placebo_split(key, seed): split a list's control arm at random into a pseudo-control and a pseudo-treated arm
   (treated cells padded with a zero top cell). Nothing sensitive was asked, so any design effect, prevalence or
   'violation' an analysis reports on it is noise or an artefact of the method.
2. null_rate(stat, keys, reps): run a statistic on placebo splits of many lists and report how often it fires,
   so a finding like 'k of n lists show X' comes with the rate at which X shows on placebo data.
3. trivial_fit(rows, y, claimed, trivial): does a trivial list feature (J, sample size, control mean) explain
   the cross-list pattern as well as the claimed explanatory variable? Prints R^2 of each, and a permutation
   p-value for the claimed one.

    import artefact_check as A
    A.null_rate(lambda d: L.min_design_effect(d) > 0.02, A.D.datasets(), reps=20)
"""
import os, sys, zlib

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import listdata as D  # noqa: E402

ROOT = D.ROOT
sys.path.insert(0, os.path.join(ROOT, "bounds"))
import listlp as L  # noqa: E402


def placebo_split(key, seed=0):
    raw = D.load(key, "raw")
    n0 = np.asarray(raw["n0"], int)
    people = np.repeat(np.arange(len(n0)), n0)
    # seed the stream with the list key too: one seed shared by all lists gave splits that leaned the same way
    # across lists (round 4 refuter r4), so null rates over many lists were not over independent splits
    rng = np.random.default_rng([seed, zlib.crc32(key.encode())])
    rng.shuffle(people)
    half = len(people) // 2
    a = np.bincount(people[:half], minlength=len(n0))
    b = np.bincount(people[half:], minlength=len(n0))
    return L.ListData(raw["J"], a.tolist(), b.tolist() + [0], True, f"{key}/placebo{seed}")


def null_rate(stat, keys, reps=10, seed=0):
    """Share of placebo splits on which stat(ListData) is truthy, over keys x reps; returns (rate, n)."""
    hits = n = 0
    for k in keys:
        for r in range(reps):
            n += 1
            hits += bool(stat(placebo_split(k, seed + r)))
    return hits / n, n


def _r2(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    X = np.column_stack([np.ones_like(x), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    tot = ((y - y.mean()) ** 2).sum()
    return 1 - (res ** 2).sum() / tot if tot > 0 else 0.0


def trivial_features(keys):
    out = {}
    for k in keys:
        raw = D.load(k, "raw")
        n0 = np.asarray(raw["n0"], float)
        out[k] = dict(J=raw["J"], log_n=float(np.log(n0.sum() + sum(raw["n1"]))),
                      control_mean=float(np.arange(len(n0)) @ n0 / n0.sum()))
    return out


def trivial_fit(rows, y, claimed, trivial=("J", "log_n", "control_mean"), perms=2000, seed=0):
    """rows: list of dicts with a 'key' and the fields y and claimed. Adds trivial features from the list data.
    Returns dict with R^2 of the claimed variable and of each trivial feature, and a permutation p-value."""
    feats = trivial_features([r["key"] for r in rows])
    yv = [r[y] for r in rows]
    out = {"claimed": (claimed, _r2([r[claimed] for r in rows], yv))}
    for t in trivial:
        out[t] = _r2([feats[r["key"]][t] for r in rows], yv)
    rng = np.random.default_rng(seed)
    x = np.asarray([r[claimed] for r in rows], float)
    obs = abs(np.corrcoef(x, yv)[0, 1])
    perm = [abs(np.corrcoef(rng.permutation(x), yv)[0, 1]) for _ in range(perms)]
    out["perm_p"] = (1 + sum(p >= obs for p in perm)) / (1 + perms)
    out["trivial_wins"] = [t for t in trivial if out[t] >= out["claimed"][1]]
    return out


if __name__ == "__main__":
    keys = D.datasets()
    rate, n = null_rate(lambda d: L.min_design_effect(d) > 0.02, keys, reps=5)
    print(f"placebo splits with eps_min > 0.02: {rate:.3f} of {n}")
