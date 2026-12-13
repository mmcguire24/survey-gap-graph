"""Exact and two-gap forms of eps_min (smallest share of respondents whose control answer must move; no liars,
no false confessions), checked against the engine LP (bounds/listlp.py min_design_effect).

With F0, F1 the control and treated CDFs in engine coordinates, l_y = F1(y) - F0(y), u_y = F1(y+1) - F0(y)
(y = 0..J-1): eps_min = (1/2) min sum_y |D(y) - D(y-1)| over paths with l_y <= D(y) <= u_y, D(-1) = D(J) = 0
(exact; solved here by dynamic programming over the band endpoints). The two-gap form
max_y (l_y)_+ + max_y (-u_y)_+ = max(0, a, b, a+b) is a lower bound, exact for J <= 3.

    python checks/epsmin_forms.py [--reps 600]    # writes checks/results/<stamp>/epsmin_forms.json
"""
import argparse, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.dirname(HERE)
sys.path.insert(0, PIPE)
import listdata as D  # noqa: E402
from runstamp import Run  # noqa: E402
sys.path.insert(0, os.path.join(D.ROOT, "bounds"))
import listlp as L  # noqa: E402

HONEST = [L.NoLiars(), L.NoFalseConfessions()]


def band(q0, q1):
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    J = len(q0) - 1
    return np.array([F1[y] - F0[y] for y in range(J)]), np.array([F1[y + 1] - F0[y] for y in range(J)])


def exact(q0, q1):
    l, u = band(q0, q1)
    pts = np.unique(np.concatenate([l, u, [0.0]]))
    cost = {0.0: 0.0}
    for lo, hi in zip(l, u):
        cost = {p: min(c + abs(p - d) for d, c in cost.items()) for p in pts if lo - 1e-12 <= p <= hi + 1e-12}
    return min(c + abs(d) for d, c in cost.items()) / 2


def two_gap(q0, q1):
    l, u = band(q0, q1)
    return max(0.0, l.max()) + max(0.0, (-u).max())


def lp(q0, q1):
    J = len(q0) - 1
    return L.min_design_effect(L.ListData(J, list(q0), list(q1)), HONEST)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=600)
    a = ap.parse_args(argv)
    seed = 20261213
    with Run(__file__, data=[D.LISTS_PATH], seed=seed) as run:
        rng = np.random.default_rng(seed)
        out = {"counterexample_J4": {}, "random": {}, "datasets": {}}
        q0 = np.array([0.414, 0.0648, 0.1533, 0.2222, 0.1457]); q1 = np.array([0.161, 0.0413, 0.2435, 0.0044, 0.0059, 0.5439])
        q0, q1 = q0 / q0.sum(), q1 / q1.sum()
        out["counterexample_J4"] = dict(lp=lp(q0, q1), exact=exact(q0, q1), two_gap=two_gap(q0, q1))
        for J in range(1, 6):
            n_exact = n_two = 0
            for _ in range(a.reps):
                q0 = rng.dirichlet(np.ones(J + 1)); q1 = rng.dirichlet(np.ones(J + 2))
                v = lp(q0, q1)
                n_exact += abs(exact(q0, q1) - v) > 1e-7
                n_two += two_gap(q0, q1) < v - 1e-7
                assert two_gap(q0, q1) <= v + 1e-7, "two-gap form above the LP"
            out["random"][str(J)] = dict(reps=a.reps, exact_mismatch=int(n_exact), two_gap_below=int(n_two))
        for key in D.datasets():
            d = D.load(key, "engine")
            v = L.min_design_effect(d, HONEST)
            out["datasets"][key] = dict(lp=v, exact=exact(d.q0, d.q1), two_gap=two_gap(d.q0, d.q1))
        out["datasets_agree"] = sum(abs(r["exact"] - r["lp"]) < 1e-7 and abs(r["two_gap"] - r["lp"]) < 1e-7 for r in out["datasets"].values())
        run.save("epsmin_forms.json", out)
        print({k: out[k] for k in ("counterexample_J4", "random", "datasets_agree")})


if __name__ == "__main__":
    main()
