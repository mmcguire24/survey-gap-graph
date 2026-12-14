"""eps_min under no liars + no false confessions: own LP, closed forms.
Reduction: treatment-arm control count y1 has CDF R with F1(y) <= R(y) <= F1(y+1) (y=0..J-1), R(J)=1
(coupling Y = y1 + z, z in {0,1}); eps_min = min_R TV(q0, r). With D(y) = R(y) - F0(y):
  D(y) in [l_y, u_y] = [F1(y) - F0(y), F1(y+1) - F0(y)] = [-pi_{y1}, pi_{y+1,0}],  D(-1) = D(J) = 0,
  eps_min = (1/2) min sum_{y=0}^{J} |D(y) - D(y-1)|."""
import numpy as np
from scipy.optimize import linprog


def own_lp(q0, q1):
    """Direct LP over joint mass x[y0, y1, z] (no liars/false confessions): min P(y0 != y1)."""
    J = len(q0) - 1
    idx = [(a, b, z) for a in range(J + 1) for b in range(J + 1) for z in (0, 1)]
    c = np.array([1.0 if a != b else 0.0 for a, b, z in idx])
    A, bb = [], []
    for y in range(J + 1):
        A.append([1.0 if a == y else 0.0 for a, b, z in idx]); bb.append(q0[y])
    for y in range(J + 2):
        A.append([1.0 if b + z == y else 0.0 for a, b, z in idx]); bb.append(q1[y])
    r = linprog(c, A_eq=np.array(A), b_eq=bb, bounds=(0, None), method="highs")
    assert r.status == 0, r.message
    return r.fun


def intervals(q0, q1):
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    J = len(q0) - 1
    l = np.array([F1[y] - F0[y] for y in range(J)])
    u = np.array([F1[y + 1] - F0[y] for y in range(J)])
    return l, u


def cf_ab(q0, q1):
    """max(0, a, b, a+b): a = largest violation of family pi_{y1} >= 0, b of family pi_{y0} >= 0."""
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    J = len(q0) - 1
    a = max(F1[y] - F0[y] for y in range(J + 1))                       # -min pi_{y1}
    b = max(F0[y - 1] - F1[y] if y else -F1[0] for y in range(J + 1))  # -min pi_{y0}
    return max(0.0, a, b, a + b), a, b


def cf_taut(q0, q1):
    """Exact closed form: lazy (taut-string) path from 0 through [l_y, u_y] back to 0; eps = half its variation."""
    l, u = intervals(q0, q1)
    d, tv = 0.0, 0.0
    for lo, hi in zip(l, u):
        nd = min(max(d, lo), hi)
        tv += abs(nd - d); d = nd
    tv += abs(d)
    return tv / 2


def cf_dp(q0, q1, grid=None):
    """Exact DP on breakpoints (all interval endpoints and 0): cost-to-go is piecewise linear with kinks there."""
    l, u = intervals(q0, q1)
    pts = np.unique(np.concatenate([l, u, [0.0]]))
    g = np.abs(pts)                          # cost to return to 0 from D(J-1)
    for k in range(len(l) - 1, -1, -1):
        # g_k(d) for d in [l_k,u_k] = g(d); and transitions from previous: min_{d'} |d'-d| + g_k(d') with d' in I_k
        pass
    # simple exact alternative: Dijkstra-like DP over breakpoints (optimal path uses breakpoint values)
    INF = 1e9
    cost = {0.0: 0.0}
    for lo, hi in zip(l, u):
        cand = [p for p in pts if lo - 1e-15 <= p <= hi + 1e-15]
        new = {}
        for p in cand:
            new[p] = min(c + abs(p - d) for d, c in cost.items())
        cost = new
    return min(c + abs(d) for d, c in cost.items()) / 2


def cf_alt(q0, q1):
    """eps_min = max(0, max over alternating index sequences s_1 < ... < s_m in {0..J-1} of
    sum_{up} l_s + sum_{down} (-u_s)), l_s = F1(s) - F0(s) = -pi_{s,1}, -u_s = F0(s) - F1(s+1) = -pi_{s+1,0}.
    (Equivalently: split 0..J-1 into consecutive blocks with alternating type and add each block's largest gap.)"""
    l, u = intervals(q0, q1)
    bu, bd, best = [], [], 0.0
    for k in range(len(l)):
        pu = max([0.0] + bd); pd = max([0.0] + bu)
        bu.append(l[k] + pu); bd.append(-u[k] + pd)
    return max([0.0] + bu + bd)
