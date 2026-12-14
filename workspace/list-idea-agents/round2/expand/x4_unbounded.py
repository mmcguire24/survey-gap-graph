"""X4: what a bounded control list buys that Poisson / unbounded control designs (Poisson ICT, item sum) give up.
In a bounded list the top treated cell J+1 can only come from holders, so a design effect alone can never erase an
existence claim (DX1). With an unbounded control variable there is no such cell: a design effect of total
variation TV(q0, q1) erases any claim. Population identification, independence of trait and control count (the
comparison does not depend on it), engine LP. Unbounded support is represented by J = M + 1 with zero control mass
at J, so no treated cell is reserved for holders.
Writes x4_results.json."""
import json, os, sys
import numpy as np
from scipy.stats import poisson, binom

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
import listlp as L  # noqa: E402


def make(q0_support, pi):
    q0 = np.asarray(q0_support, float); q0 = q0 / q0.sum()
    q1 = np.zeros(len(q0) + 1)
    q1[:-1] += (1 - pi) * q0
    q1[1:] += pi * q0
    return q0, q1


def designs(mean=2.0):
    M = 14
    pois = poisson.pmf(np.arange(M + 1), mean); pois[-1] += 1 - pois.sum()
    pois_unb = np.concatenate([pois, [0.0]])                 # J = M+1, no control mass at J: no reserved cell
    return {"binom_J4_p.5": binom.pmf(np.arange(5), 4, mean / 4),
            "binom_J8_p.25": binom.pmf(np.arange(9), 8, mean / 8),
            "poisson_unbounded": pois_unb}


def frag(q0, q1, c, allow_fc):
    """smallest TV design-effect share such that pi <= c is feasible (no liars; no false confessions unless
    allow_fc, in which case the smallest share of movers plus false confessors, as DX1's union)."""
    J = len(q0) - 1
    d = L.ListData(J=J, n0=list(q0), n1=list(q1))
    m = L.Model(d)
    L.NoLiars().apply(m)
    L.PrevalenceAtMost(c).apply(m)
    if not allow_fc:
        L.NoFalseConfessions().apply(m)
        f = m.moved
    else:
        f = np.maximum(m.moved, m.confessor)
    v, _ = m.solve(f)
    return np.inf if v is None else v


out = []
for name, q in designs().items():
    for pi in (0.05, 0.1, 0.2, 0.4):
        q0, q1 = make(q, pi)
        dim = float(np.arange(len(q1)) @ q1 - np.arange(len(q0)) @ q0)
        row = {"design": name, "pi": pi, "dim": round(dim, 4),
               "holders_fully_exposed": round(float(q0[-1]) if name != "poisson_unbounded" else 0.0, 4),
               "exist_DE_only": frag(q0, q1, 0.0, False),
               "exist_union": frag(q0, q1, 0.0, True),
               "half_DE_only": frag(q0, q1, pi / 2, False),
               "half_union": frag(q0, q1, pi / 2, True),
               "tv_q0_q1": round(0.5 * float(np.abs(np.concatenate([q0, [0]]) - q1).sum()), 4)}
        row = {k: (round(v, 4) if isinstance(v, float) and np.isfinite(v) else (str(v) if isinstance(v, float) else v))
               for k, v in row.items()}
        out.append(row)
        print(row)
json.dump(out, open(os.path.join(HERE, "x4_results.json"), "w"), indent=1)
