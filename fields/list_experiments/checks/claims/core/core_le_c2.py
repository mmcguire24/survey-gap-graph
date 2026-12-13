# Run: python3 core_le_c2.py (from fields/list_experiments/checks/claims/core/; needs numpy, scipy; ~3 s). Result 2026-12-13: exact LP (Charnes-Cooper, p a variable) vs closed form on 400 consistent populations (J=3,4): max gap 8.3e-16, truth inside every set; 54 perturbed populations violating a Blair-Imai inequality: LP infeasible in all 54; real YES-coded lists: 12 consistent entries agree with the formula, 11 entries (incl. AMJ14_1, AMJ14_2, RIS16_yes) refuted although the formula prints numbers.
"""LE-C2: sharp prevalence set under ceiling/floor liars (Blair-Imai 2012) plus top-biased error with share p <= p_bar,
error independent of every respondent's type, no design effect, no false confessions.
Closed form on the card: [(DiM - m)/(1 - m), U_BI], m = min(p_bar, P0(J), P1(J+1)),
U_BI = P0(0) + sum_{y=1}^{J-1} (F0(y) - F1(y)) + P0(J).
Exact LP: clean masses scaled by s = 1/(1-p) (Charnes-Cooper), so p is a variable, not a grid."""
import json, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
BOUNDS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "bounds"))
if not os.path.isdir(BOUNDS):
    BOUNDS = sys.argv[1] if len(sys.argv) > 1 else BOUNDS
LISTS = {d["key"]: d for d in json.load(open(os.path.join(BOUNDS, "data", "lists.json")))["lists"]}


def lp_set(P0, P1, J, pbar):
    """Variables: u[y,z] (2(J+1)), a, b, s. Constraints (times s): control u0+u1 + (s-1)[y=J] = s P0(y);
    treated arm with ceiling liars a (J+1 -> J) and floor liars b (1 -> 0) + (s-1)[y=J+1] = s P1(y);
    a <= u[J,1], b <= u[0,1]; sum u = 1 (clean population is a distribution); 1 <= s <= 1/(1-pbar).
    Objective: prevalence = sum u[.,1]. Returns (lo, hi) or None if infeasible."""
    n = 2 * (J + 1) + 3
    ia, ib, isv = n - 3, n - 2, n - 1
    idx = lambda y, z: 2 * y + z
    Aeq, beq = [], []
    for y in range(J + 1):
        r = np.zeros(n); r[idx(y, 0)] = 1; r[idx(y, 1)] = 1
        r[isv] = (1.0 if y == J else 0.0) - P0[y]
        Aeq.append(r); beq.append(1.0 if y == J else 0.0)
    for y in range(J + 2):
        r = np.zeros(n)
        if y <= J: r[idx(y, 0)] += 1
        if y >= 1: r[idx(y - 1, 1)] += 1
        if y == J + 1: r[ia] -= 1
        if y == J: r[ia] += 1
        if y == 1: r[ib] -= 1
        if y == 0: r[ib] += 1
        r[isv] = (1.0 if y == J + 1 else 0.0) - P1[y]
        Aeq.append(r); beq.append(1.0 if y == J + 1 else 0.0)
    r = np.zeros(n); r[:2 * (J + 1)] = 1; Aeq.append(r); beq.append(1.0)
    Aub, bub = [], []
    r = np.zeros(n); r[ia] = 1; r[idx(J, 1)] = -1; Aub.append(r); bub.append(0)
    r = np.zeros(n); r[ib] = 1; r[idx(0, 1)] = -1; Aub.append(r); bub.append(0)
    bnds = [(0, None)] * (n - 1) + [(1.0, 1.0 / (1.0 - min(pbar, 0.999999)))]
    c = np.zeros(n); c[[idx(y, 1) for y in range(J + 1)]] = 1
    out = []
    for sg in (1, -1):
        res = linprog(sg * c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bnds, method="highs")
        if res.status == 2:
            return None
        if res.status != 0:
            raise RuntimeError(res.message)
        out.append(sg * res.fun)
    return tuple(out)


def formula(P0, P1, J, pbar):
    F0, F1 = np.cumsum(P0), np.cumsum(P1)
    dim = np.arange(J + 2) @ P1 - np.arange(J + 1) @ P0
    U = P0[0] + sum(F0[y] - F1[y] for y in range(1, J)) + P0[J]
    m = min(pbar, P0[J], P1[J + 1])
    return max(0.0, (dim - m) / (1 - m)), min(1.0, U), m, dim


def observed(pi, J, qbar, q, p):
    a, b = qbar * pi[J, 1], q * pi[0, 1]
    P0 = pi[:, 0] + pi[:, 1]
    P1 = np.zeros(J + 2)
    P1[:J + 1] += pi[:, 0]; P1[1:] += pi[:, 1]
    P1[J + 1] -= a; P1[J] += a; P1[1] -= b; P1[0] += b
    P0 = (1 - p) * P0; P0[J] += p
    P1 = (1 - p) * P1; P1[J + 1] += p
    return P0, P1


def main():
    rng = np.random.default_rng(13)
    print("RESULTS")
    worst, cover = 0.0, True
    for J in (3, 4):
        for _ in range(200):
            pi = rng.dirichlet(np.ones(2 * (J + 1))).reshape(J + 1, 2)
            qbar, q = rng.uniform(size=2); p = rng.uniform(0, .15); pbar = p + rng.uniform(0, .15)
            P0, P1 = observed(pi, J, qbar, q, p)
            lp = lp_set(P0, P1, J, pbar)
            lo, hi, m, _ = formula(P0, P1, J, pbar)
            worst = max(worst, abs(lp[0] - lo), abs(lp[1] - hi))
            tau = pi[:, 1].sum()
            cover &= lp[0] - 1e-9 <= tau <= lp[1] + 1e-9
    print(f"consistent populations: 400 (J=3,4); max |LP - closed form| {worst:.1e}; truth inside every set: {cover}")
    infeas = 0
    for _ in range(100):
        J = 3
        pi = rng.dirichlet(np.ones(2 * (J + 1))).reshape(J + 1, 2)
        P0, P1 = observed(pi, J, rng.uniform(), rng.uniform(), rng.uniform(0, .1))
        # move control mass from y=1 to y=0 so that F1(1) > F0(1) after the shift is impossible to fix... perturb
        k = rng.integers(1, J)
        d = 0.5 * P0[k]
        P0 = P0.copy(); P0[k] -= d; P0[k + 1 if k + 1 <= J else k - 1] += d
        lp = lp_set(P0, P1, J, 0.2)
        bi_ok = all(np.cumsum(P0)[y] - np.cumsum(P1)[y] >= -1e-12 for y in range(J)) and \
            all(np.cumsum(P1)[y] - np.cumsum(P0)[y - 1] >= -1e-12 for y in range(1, J + 1))
        if not bi_ok:
            infeas += lp is None
            assert lp is None
        else:
            lo, hi, _, _ = formula(P0, P1, J, 0.2)
            assert abs(lp[0] - lo) < 1e-7 and abs(lp[1] - hi) < 1e-7
    print(f"perturbed populations violating a Blair-Imai inequality: {infeas}, LP infeasible in all of them "
          "(top-biased error and ceiling/floor liars rescue no violation)")
    print("real lists (raw coding; top-biased error is defined on the raw count, so only YES-coded lists), p_bar = 1:")
    for k, d in LISTS.items():
        if not d["affirmative"]:
            continue
        J = d["J"]
        P0 = np.asarray(d["n0"], float); P0 /= P0.sum()
        P1 = np.asarray(d["n1"], float); P1 /= P1.sum()
        lp = lp_set(P0, P1, J, 1.0)
        lo, hi, m, dim = formula(P0, P1, J, 1.0)
        if lp is None:
            print(f"  {k:12s} J={J} P1(J+1)={P1[J+1]:.4f} P0(J)={P0[J]:.4f} DiM={dim:.4f}: LP infeasible (model refuted; "
                  f"formula would print [{lo:.4f}, {hi:.4f}])")
        else:
            print(f"  {k:12s} J={J} m={m:.4f} DiM={dim:.4f}  set [{lp[0]:.4f}, {lp[1]:.4f}]  formula [{lo:.4f}, {hi:.4f}]  "
                  f"no-error CF set [{dim:.4f}, {hi:.4f}]")


if __name__ == "__main__":
    main()
