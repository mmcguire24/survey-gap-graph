"""Refuter r3: (a) the claimed observational equivalence 'top merge (no liars) = ceiling liars (no design effect)'
checked with the engine: width under [NoDesignEffect, NoFalseConfessions, LiarsOnlyAt([J])] (liars relaxed alone,
design effect kept at zero) vs the top-merge LP width (nothing relaxed).
(b) placebo null rate (artefact_check) of the cross-list pattern 'cyclic merge cheaper than top merge'."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b31_refute import rows_ctrl, rows_treat, D, L, runstamp, R4  # noqa
from scipy.optimize import linprog
sys.path.insert(0, os.path.join(R4, "sandbox/fields/list_experiments/pipeline"))
import artefact_check as A  # noqa


def width(q0, q1, B):
    J = len(q0) - 1
    Am = np.vstack([rows_ctrl(J), rows_treat(J, B)]); b = np.r_[q0, [sum(q1[v] for v in BB) for BB in B]]
    c = np.r_[np.ones(J + 1), np.zeros(J + 1)]; v = []
    for s in (1, -1):
        r = linprog(s * c, A_eq=Am, b_eq=b, bounds=[(0, None)] * (2 * J + 2), method="highs")
        if r.status != 0: return None
        v.append(s * r.fun)
    return v[1] - v[0]


def top(J): return [[v] for v in range(J)] + [[J, J + 1]]
def cyc(J): return [[0, J + 1]] + [[v] for v in range(1, J + 1)]


with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=0, root=os.path.join(R4, "refute/r3/work/results")) as run:
    eq = []
    for k in D.datasets():
        d = D.load(k, "engine"); J = d.J; q0, q1 = np.asarray(d.q0), np.asarray(d.q1)
        r = L.bounds(d, [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarsOnlyAt([J])])
        wt = width(q0, q1, top(J))
        eq.append(dict(key=k, ceiling_liar_width=(r.upper - r.lower) if r.feasible else None, top_merge_width=wt,
                       ceiling_liar_bounds=(r.lower, r.upper) if r.feasible else None))
    agree = [e for e in eq if e["ceiling_liar_width"] is not None and e["top_merge_width"] is not None]
    n_match = sum(abs(e["ceiling_liar_width"] - e["top_merge_width"]) < 1e-6 for e in agree)
    def stat(d):
        J = d.J; q0, q1 = np.asarray(d.q0), np.asarray(d.q1)
        wc, wt = width(q0, q1, cyc(J)), width(q0, q1, top(J))
        return wc is not None and wt is not None and wc < wt - 1e-6
    real = sum(stat(D.load(k, "engine")) for k in D.datasets())
    rate, n = A.null_rate(stat, D.datasets(), reps=5)
    out = dict(equivalence=dict(both_feasible=len(agree), widths_match=n_match, rows=eq),
               cyclic_cheaper_real=int(real), cyclic_cheaper_placebo_rate=rate, placebo_n=n)
    run.save("extra.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "equivalence"} | {"eq": {k: v for k, v in out["equivalence"].items() if k != "rows"}}, indent=1))
