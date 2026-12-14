"""r4 refuter helpers: paths and an independent coupling LP for W1 budgets (does not use listlp or otlib).
Every model here has no liars and no false confessions: the treated count is T = Y1 + Z exactly."""
import os, sys
import numpy as np
from scipy.optimize import linprog

WORK = os.path.dirname(os.path.abspath(__file__))
R4 = os.path.dirname(os.path.dirname(os.path.dirname(WORK)))      # .../round4
PIPE = os.path.join(R4, "sandbox", "fields", "list_experiments", "pipeline")
BOUNDS = os.path.join(R4, "sandbox", "bounds")
LISTS = os.path.join(BOUNDS, "data", "lists.json")
RESULTS = os.path.join(WORK, "results")
sys.path.insert(0, PIPE); sys.path.insert(0, BOUNDS)


def coupling_lp(q0, q1, cost="w1", budget=None, maxdisp=None, objective="pi"):
    """Variables x[y0, y1, z] >= 0 (y0, y1 in 0..J, z in {0,1}); NoLiars + NoFalseConfessions are built in:
    treated report = y1 + z. Marginals: sum x over (y1,z) at y0 = q0(y0); sum x over types with y1+z = t is q1(t).
    cost: 'w1' |y1-y0|, 'tv' 1{y1!=y0}, ('pow', p) |y1-y0|^p, 'mean' (two rows +-(y1-y0)).
    objective 'pi' -> (min, max) of P(z=1); 'mincost' -> min of the cost. Returns None if infeasible."""
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    J = len(q0) - 1
    T = [(a, b, z) for a in range(J + 1) for b in range(J + 1) for z in (0, 1)]
    n = len(T)
    A_eq, b_eq = [], []
    for y in range(J + 1):
        A_eq.append([1.0 if t[0] == y else 0.0 for t in T]); b_eq.append(q0[y])
    for y in range(J + 2):
        A_eq.append([1.0 if t[1] + t[2] == y else 0.0 for t in T]); b_eq.append(q1[y])
    k = np.array([abs(t[1] - t[0]) for t in T], float)
    d = np.array([t[1] - t[0] for t in T], float)
    if cost == "w1":
        c = k
    elif cost == "tv":
        c = (k > 0).astype(float)
    elif isinstance(cost, tuple) and cost[0] == "pow":
        c = k ** cost[1]
    elif cost == "mean":
        c = None
    A_ub, b_ub = [], []
    if budget is not None:
        if cost == "mean":
            A_ub += [d, -d]; b_ub += [budget, budget]
        else:
            A_ub.append(c); b_ub.append(budget)
    bnds = [(0, 0) if (maxdisp is not None and kk > maxdisp) else (0, None) for kk in k]
    kw = dict(A_eq=np.array(A_eq), b_eq=b_eq, bounds=bnds, method="highs")
    if A_ub:
        kw.update(A_ub=np.array(A_ub), b_ub=b_ub)
    zvec = np.array([t[2] for t in T], float)
    if objective == "mincost":
        r = linprog(c, **kw)
        return r.fun if r.status == 0 else None
    lo = linprog(zvec, **kw)
    if lo.status == 2:
        return None
    if lo.status != 0:
        raise RuntimeError(lo.message)
    hi = linprog(-zvec, **kw)
    return (lo.fun, -hi.fun)


def claimed_closed_form(q0, q1, w):
    """The b4-OT1 headline formula typed from ideas.json (not imported from otlib):
    [max(q1(J+1), W1(q0,q1) - w), min(1 - q1(0), 1 - W1(q0+1,q1) + w)], empty iff w < W1min."""
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    J = len(q0) - 1
    def w1(p, q):
        m = max(len(p), len(q)); P = np.cumsum(np.pad(p, (0, m - len(p)))); Q = np.cumsum(np.pad(q, (0, m - len(q))))
        return float(np.abs(P - Q).sum())
    a = w1(q0, q1); b = w1(np.concatenate([[0.0], q0]), q1)
    w1min = (a + b - 1) / 2
    if w < w1min - 1e-12:
        return None, w1min
    return (max(q1[J + 1], a - w), min(1 - q1[0], 1 - b + w)), w1min


def bi_shares(q0, q1):
    """Blair-Imai shares typed by hand: pi(y,1) = F0(y) - F1(y), pi(y,0) = F1(y) - F0(y-1)."""
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    J = len(q0) - 1
    return ([F0[y] - F1[y] for y in range(J + 1)], [F1[y] - (F0[y - 1] if y else 0.0) for y in range(J + 1)])
