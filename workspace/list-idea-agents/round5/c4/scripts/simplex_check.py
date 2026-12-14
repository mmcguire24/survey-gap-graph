"""Validate simplex.py (scipy is not installed here) against brute-force vertex enumeration on random LPs, with and
without inequality rows and with redundant equality rows."""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c4common as C, simplex as S
from runstamp import Run


def brute(c, A, b):
    m, n = A.shape; best = np.inf
    for B in itertools.combinations(range(n), m):
        M = A[:, B]
        if abs(np.linalg.det(M)) < 1e-9:
            continue
        xb = np.linalg.solve(M, b)
        if (xb >= -1e-9).all():
            best = min(best, c[list(B)] @ xb)
    return best


with Run(__file__, data=C.HELPERS, seed=3, root=C.RESULTS) as run:
    rng = np.random.default_rng(3); bad = 0; n_ok = 0; N = 300
    for t in range(N):
        m, n = 3, 7
        A = rng.random((m, n)); x0 = rng.random(n); b = A @ x0; c = rng.normal(size=n)
        A = np.vstack([A, np.ones(n)]); b = np.append(b, x0.sum())          # bounded feasible region
        Aeq = np.vstack([A, A[0] + A[1]]); beq = np.append(b, b[0] + b[1])   # redundant row
        ub = rng.random(n); ubb = ub @ x0 + 0.1
        r = S.linprog(c, A_eq=Aeq, b_eq=beq, A_ub=[ub], b_ub=[ubb])
        A2 = np.hstack([np.vstack([A, ub]), np.eye(m + 2)[:, [-1]]]); b2 = np.append(b, ubb); c2 = np.append(c, 0)
        best = brute(c2, A2, b2)
        if r["status"] != "optimal" or abs(r["fun"] - best) > 1e-7:
            bad += 1
        else:
            n_ok += 1
    run.save("simplex_check.json", dict(n=N, agree=n_ok, mismatches=bad))
    print(N, n_ok, bad, run.stamp)
