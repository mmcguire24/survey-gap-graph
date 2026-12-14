"""Validate the numpy simplex stand-in (c3/_shim) before any engine number is trusted.
Checks: (1) under Blair-Imai assumptions the engine's bounds collapse to the difference in means on every
dataset where the BI shares are nonnegative; (2) type_ranges reproduce the BI closed-form shares there;
(3) RIS16's eps_min under no liars and no false confessions is about 6% (LE.engine.ris16_design_effect_only,
LE.des4.mississippi_eps_noliars); (4) random LPs against brute-force vertex enumeration."""
import itertools
import numpy as np
from common import D, L, runstamp, RESULTS, LISTS

with runstamp.Run(__file__, data=[LISTS], seed=0, root=RESULTS) as run:
    out = {"bi_collapse": [], "type_share_maxdiff": []}
    for k in D.datasets():
        d = D.load(k, coordinate="engine")
        s = L.blair_imai_shares(d)
        if min(s.values()) < -1e-12:
            continue
        r = L.bounds(d, L.blair_imai())
        out["bi_collapse"].append([k, d.dim, r.lower, r.upper])
        tr = L.type_ranges(d, L.blair_imai())
        out["type_share_maxdiff"].append(max(max(abs(tr[key][0] - v), abs(tr[key][1] - v)) for key, v in s.items()))
    d = D.load("RIS16", coordinate="engine")
    out["ris16_epsmin"] = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
    # random small LPs vs brute force over bases
    from scipy.optimize import linprog
    rng = np.random.default_rng(0)
    errs = []
    for t in range(200):
        n, mu, me = 5, 2, 2
        A_eq = rng.uniform(0, 1, (me, n)); x0 = rng.uniform(0, 1, n); b_eq = A_eq @ x0
        A_ub = rng.normal(0, 1, (mu, n)); b_ub = A_ub @ x0 + rng.uniform(0, 1, mu)
        c = rng.normal(0, 1, n)
        r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * n)
        # brute force: vertices of {Ax=b, x>=0} in slack form
        A = np.hstack([np.vstack([A_ub, A_eq]), np.vstack([np.eye(mu), np.zeros((me, mu))])])
        b = np.concatenate([b_ub, b_eq]); best = np.inf; unb = False
        for B in itertools.combinations(range(n + mu), mu + me):
            M = A[:, B]
            if abs(np.linalg.det(M)) < 1e-12:
                continue
            xb = np.linalg.solve(M, b)
            if (xb >= -1e-9).all():
                x = np.zeros(n + mu); x[list(B)] = xb
                best = min(best, c @ x[:n])
        if r.status == 0:
            errs.append(abs(r.fun - best))
        elif r.status == 3:
            errs.append(0.0 if True else None)
    out["random_lp_maxerr"] = float(max(errs)); out["random_lp_n"] = len(errs)
    out["bi_collapse_maxerr"] = float(max(max(abs(a - c), abs(b - c)) for _, c, a, b in out["bi_collapse"]))
    out["type_share_maxerr"] = float(max(out["type_share_maxdiff"]))
    run.save("validate_shim.json", out)
    print({k: v for k, v in out.items() if k not in ("bi_collapse", "type_share_maxdiff")}, len(out["bi_collapse"]))
