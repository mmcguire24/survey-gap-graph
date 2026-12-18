"""Assumption comparator: does one engine assumption set imply another, with or without data?

The engine already says what bounds an assumption set gives. Two questions it did not answer caused graph
errors (own-miss K8: the profile listed the design-effect test and the ceiling/floor check as testing no
liars; one "bounded design effect" term merged two restrictions that are not nested):
  implies(A, B, J)          every latent type distribution allowed by A is allowed by B (data-free), with a
                            witness distribution when it is not
  implies(A, B, data=d)     the same among distributions that also reproduce list d's counts
  contradicts(A, B, data=d) A and B together leave no distribution that fits d
A statement or profile edge that says "A is a relaxation of B", "A tests B" or "A and B are nested" can cite
a comparator result, and check_all.py re-runs implications.json so the edge stays true.

    python compare.py                       # print the implication table for the menu at J = 3 and 4
    python compare.py --write               # also write implications.json (committed)

How it works: the latent types are the engine's (y0, y1, z, w). Data-free, the only equality is that shares
sum to 1. B's restrictions are zeroed types and <= rows; A implies B iff, over A's feasible set, the largest
share on B's zeroed types is 0 and the largest value of each B row minus its bound is <= 0 (each a linear
programme). Standard library plus numpy and scipy (through the engine).
"""
import argparse, json, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, "bounds"))
import listlp as L  # noqa: E402

TOL = 1e-8


class FreeModel(L.Model):
    """The engine's latent types with no data: only sum of shares = 1."""

    def __init__(self, J):
        self.J = J
        self.data = None
        self.T = np.array([(y0, y1, z, w) for y0 in range(J + 1) for y1 in range(J + 1)
                           for z in (0, 1) for w in (0, 1)])
        self.y0, self.y1, self.z, self.w = self.T.T
        self.obs1 = self.y1 + (self.z ^ self.w)
        self.A_eq, self.b_eq = [np.ones(len(self.T))], [1.0]
        self.A_ub, self.b_ub = [], []
        self.zero = np.zeros(len(self.T), bool)


def _model(assumptions, J=None, data=None):
    m = L.Model(data) if data is not None else FreeModel(J)
    for a in assumptions:
        a.apply(m)
    return m


def _restrictions(B, J):
    """B's restrictions as (zero mask, [(row, rhs)]), read off a fresh model."""
    m = FreeModel(J)
    n0 = len(m.A_ub)
    for b in B:
        b.apply(m)
    return m.zero.copy(), list(zip(m.A_ub[n0:], m.b_ub[n0:]))


def implies(A, B, J=None, data=None):
    """Returns (True, None) if every distribution allowed by A (and fitting data, if given) satisfies B;
    (False, witness) otherwise, witness = dict(violation, shares) with the type shares that break B;
    (None, None) if A itself is infeasible (with the data)."""
    J = data.J if data is not None else J
    m = _model(A, J, data)
    if m.solve(np.zeros(len(m.T)))[0] is None:
        return None, None
    zero, rows = _restrictions(B, J)
    checks = []
    if zero.any():
        checks.append(("share on types B rules out", zero.astype(float), 0.0))
    checks += [(f"B row {i}", r, rhs) for i, (r, rhs) in enumerate(rows)]
    for name, row, rhs in checks:
        v, x = m.solve(row, maximize=True)
        if v is not None and v - rhs > TOL:
            shares = {str(tuple(int(t) for t in m.T[i])): round(float(x[i]), 6) for i in np.flatnonzero(x > 1e-9)}
            return False, dict(violation=name, by=round(float(v - rhs), 6), shares=shares)
    return True, None


def contradicts(A, B, data):
    """True if A and B together leave no distribution that fits the data."""
    return not L.bounds(data, list(A) + list(B)).feasible


def menu(J):
    return {
        "NoDesignEffect": [L.NoDesignEffect()],
        "DesignEffectTV(0.05)": [L.DesignEffectTV(0.05)],
        "DesignEffectMean(0.05)": [L.DesignEffectMean(0.05)],
        "DesignEffectSign(down)": [L.DesignEffectSign("down")],
        "NoLiars": [L.NoLiars()],
        "LiarCap(0.1, global)": [L.LiarCap(0.1)],
        "LiarCap(0.1, stratum)": [L.LiarCap(0.1, "stratum")],
        "LiarsOnlyAt(ceiling)": [L.LiarsOnlyAt([J])],
        "LiarsOnlyAt(floor+ceiling)": [L.LiarsOnlyAt([0, J])],
        "NoFalseConfessions": [L.NoFalseConfessions()],
        "FalseConfessionCap(0.1)": [L.FalseConfessionCap(0.1)],
    }


def table(J):
    M = menu(J)
    out = []
    for a, A in M.items():
        for b, B in M.items():
            if a == b:
                continue
            ok, wit = implies(A, B, J)
            out.append(dict(J=J, A=a, B=b, implies=ok, witness=None if ok else wit))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true", help="re-run and compare with implications.json")
    a = ap.parse_args(argv)
    rows = table(3) + table(4)
    path = os.path.join(HERE, "implications.json")
    if a.check:
        old = json.load(open(path))["rows"]
        key = lambda r: (r["J"], r["A"], r["B"])
        new = {key(r): r["implies"] for r in rows}
        bad = [r for r in old if new.get(key(r)) != r["implies"]]
        for r in bad:
            print(f"CHANGED J={r['J']} {r['A']} => {r['B']}: was {r['implies']}, now {new.get(key(r))}")
        print(f"implications: {len(old)} rows checked, {len(bad)} changed")
        return 1 if bad else 0
    for r in rows:
        if r["implies"]:
            print(f"J={r['J']}  {r['A']:28s} => {r['B']}")
    print(f"{sum(r['implies'] for r in rows)} of {len(rows)} ordered pairs are implications")
    if a.write:
        json.dump(dict(about="Data-free implications between engine assumptions (compare.py). implies=true: every latent "
                       "type distribution allowed by A is allowed by B. witness: type shares (y0, y1, z, w) allowed by A "
                       "that break B, a counterexample. Regenerate with python compare.py --write; check_all.py re-runs it.",
                       rows=rows), open(path, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
