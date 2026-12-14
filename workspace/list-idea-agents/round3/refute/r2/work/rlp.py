"""Reduced LPs in the control-count CDF R of y1 (J free numbers R(0..J-1); R(J)=1).

Under NoLiars + NoFalseConfessions the treated count is T = y1 + z, so q1 is reachable from r iff
    F1(y) <= R(y) <= F1(y+1),  y = 0..J-1                       (band)
and then pi = E[T] - E[y1] = mu1 - sum_{y<J} (1 - R(y)).  The design-effect share is TV(q0, r) by the coupling
P(y1 != y0) >= TV with equality at the maximal coupling.  Liars and false confessions relabel z XOR w, so eps_min
(no prevalence constraint) is the same with or without them.

Everything here is written with the CDFs as inputs so that the same code serves the plug-in (F-hat) and the
projection confidence sets (F in a box)."""
import numpy as np
from scipy.optimize import linprog


def _tv_rows(J, q0=None):
    pass


def solve(F0, F1, objective, eps=None, c=None, box=None):
    """Generic LP. Variables: R(0..J-1), t(0..J) >= 0 with t >= r - q0 (TV = sum t), and when box is given also
    F0(0..J-1), F1(0..J) free inside box = (lo0, hi0, lo1, hi1) (CDF boxes, monotone enforced).
    objective: 'tv' (minimise TV), 'meanr_max', 'meanr_min' (max/min E y1 -> lower/upper pi), 'pi_min'.
    eps: TV <= eps constraint; c: pi <= c constraint. Returns value or None (infeasible)."""
    J = len(F0) - 1 if F0 is not None else len(box[0])
    nR, nt = J, J + 1
    nF0 = J if box is not None else 0          # F0(J) = 1
    nF1 = J + 1 if box is not None else 0      # F1(0..J), F1(J+1) = 1
    n = nR + nt + nF0 + nF1
    iR, it, iF0, iF1 = 0, nR, nR + nt, nR + nt + nF0
    A, b = [], []

    def row():
        return np.zeros(n)

    def Rcoef(rw, y, s):   # add s * R(y), R(J) = 1 constant
        if y < 0:
            return 0.0
        if y >= J:
            return s
        rw[iR + y] += s
        return 0.0

    def F0coef(rw, y, s):
        if y < 0:
            return 0.0
        if y >= J:
            return s
        if box is None:
            return s * F0[y]
        rw[iF0 + y] += s
        return 0.0

    def F1coef(rw, y, s):
        if y < 0:
            return 0.0
        if y >= J + 1:
            return s
        if box is None:
            return s * F1[y]
        rw[iF1 + y] += s
        return 0.0

    # r(y) - q0(y) - t(y) <= 0  with r(y) = R(y) - R(y-1), q0(y) = F0(y) - F0(y-1)
    for y in range(J + 1):
        rw = row(); k = 0.0
        k += Rcoef(rw, y, 1); k += Rcoef(rw, y - 1, -1)
        k += F0coef(rw, y, -1); k += F0coef(rw, y - 1, 1)
        rw[it + y] -= 1
        A.append(rw); b.append(-k)
    # r >= 0 : R(y-1) - R(y) <= 0
    for y in range(J + 1):
        rw = row(); k = Rcoef(rw, y - 1, 1) + Rcoef(rw, y, -1)
        A.append(rw); b.append(-k)
    # band: F1(y) - R(y) <= 0 ; R(y) - F1(y+1) <= 0
    for y in range(J):
        rw = row(); k = F1coef(rw, y, 1) + Rcoef(rw, y, -1); A.append(rw); b.append(-k)
        rw = row(); k = Rcoef(rw, y, 1) + F1coef(rw, y + 1, -1); A.append(rw); b.append(-k)
    # pi = mu1 - meanr = sum_{y<=J} (1 - F1(y)) - sum_{y<J} (1 - R(y)) = 1 - sum_{y<=J} F1(y) + sum_{y<J} R(y)
    pirow = row(); pik = 1.0
    for y in range(J + 1):
        pik += F1coef(pirow, y, -1)
    for y in range(J):
        pik += Rcoef(pirow, y, 1)
    tvrow = row(); tvrow[it:it + nt] = 1
    if eps is not None:
        A.append(tvrow.copy()); b.append(eps)
    if c is not None:
        A.append(pirow.copy()); b.append(c - pik)
    bnds = [(0, 1)] * nR + [(0, None)] * nt
    if box is not None:
        lo0, hi0, lo1, hi1 = box
        bnds += [(max(0, lo0[y]), min(1, hi0[y])) for y in range(J)]
        bnds += [(max(0, lo1[y]), min(1, hi1[y])) for y in range(J + 1)]
        for y in range(J - 1):           # F0 monotone
            rw = row(); rw[iF0 + y] = 1; rw[iF0 + y + 1] = -1; A.append(rw); b.append(0)
        for y in range(J):
            rw = row(); rw[iF1 + y] = 1; rw[iF1 + y + 1] = -1; A.append(rw); b.append(0)
    if objective == "tv":
        cvec, const, sign = tvrow, 0.0, 1
    elif objective == "pi_min":
        cvec, const, sign = pirow, pik, 1
    elif objective == "pi_max":
        cvec, const, sign = -pirow, -pik, -1
    else:
        raise ValueError(objective)
    r = linprog(cvec, A_ub=np.array(A), b_ub=np.array(b), bounds=bnds, method="highs")
    if r.status == 2:
        return None
    if r.status != 0:
        raise RuntimeError(r.message)
    return sign * (r.fun + const)


def cdf(q):
    return np.cumsum(q)


def epsmin(q0, q1):
    return solve(cdf(q0), cdf(q1), "tv")


def bounds(q0, q1, eps):
    lo = solve(cdf(q0), cdf(q1), "pi_min", eps=eps)
    if lo is None:
        return None
    return lo, solve(cdf(q0), cdf(q1), "pi_max", eps=eps)


def breakdown(q0, q1, c):
    """smallest TV at which some model has pi <= c (claim pi > c fails); None if impossible."""
    return solve(cdf(q0), cdf(q1), "tv", c=c)
