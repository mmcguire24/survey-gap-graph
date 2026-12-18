"""(a) IC audit of fielded lists: D+ (largest truthful-posterior step) vs the 1/(J+1) floor, at pi = DiM.
(b) Equilibrium lying with heterogeneous lie aversion theta ~ U(0, tmax): binomial vs geometric at equal Var(C).
Control answers are truthful and identical in both arms throughout (no design effect)."""
import sys, os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D3 = os.path.dirname(HERE)
PIPE = os.path.join(os.path.dirname(D3), "sandbox/fields/list_experiments/pipeline")
sys.path.insert(0, PIPE); sys.path.insert(0, HERE)
from runstamp import Run
import listdata as L
from math import comb

def post_eq(q, pi, a):
    """posterior given holder lie probs a(c); returns array on r=0..K with nan where no mass"""
    K = len(q); q = np.asarray(q, float); P1 = np.zeros(K + 1)
    P1[1:] += q * (1 - a); P1[:-1] += q * a
    P0 = np.r_[q, 0]; tot = pi * P1 + (1 - pi) * P0
    return np.where(tot > 0, pi * P1 / np.where(tot > 0, tot, 1), np.nan)

def equilibrium(q, pi, tmax, start, iters=20000, eta=0.05):
    a = np.array(start, float); q = np.asarray(q, float)
    for _ in range(iters):
        m = post_eq(q, pi, a); gain = np.nan_to_num(m[1:] - m[:-1])
        new = np.clip(gain / tmax, 0, 1)  # F = U(0,tmax) cdf
        if np.max(np.abs(new - a)) < 1e-12: break
        a = (1 - eta) * a + eta * new
    m = post_eq(q, pi, a); gain = np.nan_to_num(m[1:] - m[:-1])
    resid = float(np.max(np.abs(np.clip(gain / tmax, 0, 1) - a) * (q > 0)))
    return a, resid

meta = L.meta()
with Run(__file__, data=[L.LISTS_PATH], seed=1, root=os.path.join(D3, "results")) as run:
    keys = L.datasets(); rows = []
    for k in keys:
        d = L.load(k, coordinate="engine"); J = d.J; q = np.asarray(d.q0, float)
        dim = float((np.arange(J + 2) * d.q1).sum() - (np.arange(J + 1) * q).sum())
        pi = min(max(dim, 0.01), 0.99)
        m = post_eq(q, pi, np.zeros(J + 1)); steps = [(m[c + 1] - m[c], c) for c in range(J + 1) if q[c] > 0]
        dp, cstar = max(steps)
        rows.append(dict(key=k, J=J, dim=dim, pi_used=pi, Dplus=float(dp), argmax_c=int(cstar), at_ceiling=cstar == J,
                         floor=1 / (J + 1), ratio=float(dp * (J + 1)), varC=float(((np.arange(J+1) - (np.arange(J+1)*q).sum())**2*q).sum()),
                         frontier_Dplus_at_varC=None))
        v = rows[-1]["varC"]; rows[-1]["frontier_Dplus_at_varC"] = pi * (1 - pi) / (v + pi * (1 - pi))
    r = np.array([x["ratio"] for x in rows])
    summ = dict(n_datasets=len(rows), n_at_ceiling=int(sum(x["at_ceiling"] for x in rows)),
                median_Dplus=float(np.median([x["Dplus"] for x in rows])), median_ratio_to_floor=float(np.median(r)),
                min_ratio=float(r.min()), max_ratio=float(r.max()),
                n_Dplus_ge_half=int(sum(x["Dplus"] >= 0.5 for x in rows)),
                n_clipped_pi=int(sum(x["dim"] <= 0.01 or x["dim"] >= 0.99 for x in rows)))
    run.save("audit.json", dict(summary=summ, rows=rows))
    print(json.dumps(summ, indent=0))
    # (b) equilibrium lying, J=3 binomial(3,pi) vs geometric with same Var(C) (support 0..399)
    eq = []
    for pi in [0.1, 0.2, 0.4]:
        for J in [3, 6]:
            qb = np.array([comb(J, k) * pi ** k * (1 - pi) ** (J - k) for k in range(J + 1)])
            V = J * pi * (1 - pi); s = ((2 * V + 1) - np.sqrt(4 * V + 1)) / (2 * V)
            qg = (1 - s) * s ** np.arange(400); qg /= qg.sum()
            for tmax in [0.25, 0.5, 1.0]:
                out = dict(pi=pi, J=J, varC=V, tmax=tmax)
                for name, q in [("binomial", qb), ("geometric", qg)]:
                    sols = []
                    for st in [np.zeros(len(q)), np.ones(len(q)), np.full(len(q), 0.5)]:
                        a, res = equilibrium(q, pi, tmax, st); sols.append((float((q * a).sum()), res))
                    out[name + "_lie_share_holders"] = [round(x[0], 6) for x in sols]
                    out[name + "_max_resid"] = max(x[1] for x in sols)
                eq.append(out)
    run.save("equilibrium.json", eq)
    for e in eq: print(e)
    print("stamp", run.stamp)
