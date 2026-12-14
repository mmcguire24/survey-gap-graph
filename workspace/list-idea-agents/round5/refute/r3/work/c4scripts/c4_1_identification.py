"""c4-1 identification: (A) exact check of the bias decomposition of the factorial interaction contrast under
spillover, on random latent-type populations; (B) sharp LP bounds on the joint prevalence p_AB under spillover budgets.

Every model keeps: no liars, no false confessions (a treated list adds the true sensitive answer), no within-list
design effect for a list whose respondent has not been exposed to the other list's sensitive item. Only cross-list
spillover on CONTROL counts is relaxed. No misreporting model is used anywhere.
"""
import itertools, json, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c4common as C
import simplex
from scipy.optimize import linprog as _scipy_linprog   # cross-check of the numpy simplex (HiGHS)
XCHECK = dict(n=0, max_abs_diff=0.0, status_mismatch=0, mismatches=[])
from runstamp import Run

JA, JB = 4, 3
import listdata as _D   # control distributions loaded through listdata (raw coordinate), main wave
cA_dist = np.array(_D.load("ACCG15_3", coordinate="raw")["n0"], float); cA_dist /= cA_dist.sum()   # ACCG list 3 controls
cB_dist = np.array(_D.load("ACCG15_4", coordinate="raw")["n0"], float); cB_dist /= cB_dist.sum()   # ACCG list 4 controls
assert np.allclose(cA_dist * 487, [5, 93, 221, 138, 30]) and np.allclose(cB_dist * 501, [69, 194, 177, 61])


def part_a(rng, reps=2000):
    """Random populations over types (cA, cA1, sA, sB, b00, b10, b11): cA1 = A's control count when B treated (only in
    the two-directional model). Returns the max abs error of each closed form."""
    errs = dict(additive_one_dir=0.0, interaction_formula=0.0, covform_formula=0.0, two_dir_additive_formula=0.0)
    for _ in range(reps):
        m = 400
        cA = rng.integers(0, JA + 1, m); sA = rng.integers(0, 2, m); sB = rng.integers(0, 2, m)
        b00 = rng.integers(0, JB + 1, m); b10 = rng.integers(0, JB + 1, m); b11 = rng.integers(0, JB + 1, m)
        cA1 = rng.integers(0, JA + 1, m)
        w = rng.dirichlet(np.ones(m))
        pAB = (w * sA * sB).sum()

        def IC(f):
            return f(1, 1) - f(1, 0) - f(0, 1) + f(0, 0)
        # one-directional, additive: B's control under z_A=1 is b10 whatever z_B
        def prod_add(za, zb):
            ya = cA + za * sA; yb = (b10 if za else b00) + zb * sB
            return (w * ya * yb).sum()
        errs["additive_one_dir"] = max(errs["additive_one_dir"], abs(IC(prod_add) - pAB))
        # one-directional with interaction: b10 if z_B=0, b11 if z_B=1 (exposed); b00 if unexposed
        def bB(za, zb):
            return (b11 if zb else b10) if za else b00
        def prod_int(za, zb):
            return (w * (cA + za * sA) * (bB(za, zb) + zb * sB)).sum()
        delta = b11 - b10
        f1 = pAB + (w * (cA + sA) * delta).sum()
        errs["interaction_formula"] = max(errs["interaction_formula"], abs(IC(prod_int) - f1))
        mA = (w * (cA + sA)).sum()
        def yb_int(za, zb):
            return (w * (bB(za, zb) + zb * sB)).sum()
        covf = IC(prod_int) - mA * IC(yb_int)
        f2 = pAB + (w * (cA + sA - mA) * delta).sum()
        errs["covform_formula"] = max(errs["covform_formula"], abs(covf - f2))
        # two-directional additive: A's control is cA1 when z_B = 1, B's control b10 when z_A = 1
        def prod_two(za, zb):
            ya = (cA1 if zb else cA) + za * sA; yb = (b10 if za else b00) + zb * sB
            return (w * ya * yb).sum()
        f3 = pAB + (w * (cA1 - cA) * (b10 - b00)).sum()
        errs["two_dir_additive_formula"] = max(errs["two_dir_additive_formula"], abs(IC(prod_two) - f3))
    return errs


def types_one_dir():
    T = list(itertools.product(range(JA + 1), (0, 1), (0, 1), range(JB + 1), range(JB + 1), range(JB + 1)))
    return np.array(T)  # cA, sA, sB, b00, b10, b11


def population(pA, pB, pAB, spill=None):
    """True population over one-directional types: controls independent of traits, cA ~ ACCG list 3 controls,
    b00 ~ ACCG list 4 controls; spill(cA, sA, sB, b00) -> (b10, b11) or None for no spillover."""
    T = types_one_dir(); w = np.zeros(len(T))
    ps = {(1, 1): pAB, (1, 0): pA - pAB, (0, 1): pB - pAB, (0, 0): 1 - pA - pB + pAB}
    idx = {tuple(t): i for i, t in enumerate(T)}
    for ca in range(JA + 1):
        for (sa, sb), q in ps.items():
            for b in range(JB + 1):
                b10, b11 = (b, b) if spill is None else spill(ca, sa, sb, b)
                w[idx[(ca, sa, sb, b, b10, b11)]] += cA_dist[ca] * q * cB_dist[b]
    return T, w


def observed(T, w):
    """P(Y_A, Y_B | z_A, z_B) for the four cells, flattened."""
    out = []
    A = []
    for za in (0, 1):
        for zb in (0, 1):
            ya = T[:, 0] + za * T[:, 1]
            cb = T[:, 3] if za == 0 else (T[:, 5] if zb else T[:, 4])
            yb = cb + zb * T[:, 2]
            M = np.zeros(((JA + 2) * (JB + 2), len(T)))
            M[ya * (JB + 2) + yb, np.arange(len(T))] = 1.0
            A.append(M)
    A = np.vstack(A)
    return A, A @ w


def sharp(T, A, b, eps, model):
    """min and max p_AB over type distributions matching the observed cells, under a spillover model:
    'general': share with (b10,b11) != (b00,b00) <= eps; 'interaction': share with b11 != b10 <= eps (main free);
    'additive': b11 == b10 forced, share with b10 != b00 <= eps; 'none': b10 == b11 == b00."""
    n = len(T)
    moved_g = (T[:, 4] != T[:, 3]) | (T[:, 5] != T[:, 3])
    inter = T[:, 5] != T[:, 4]
    free = np.ones(n, bool)
    A_ub, b_ub = [], []
    if model == "general":
        A_ub.append(moved_g.astype(float)); b_ub.append(eps)
    elif model == "interaction":
        A_ub.append(inter.astype(float)); b_ub.append(eps)
    elif model == "general1":
        free = (np.abs(T[:, 4] - T[:, 3]) <= 1) & (np.abs(T[:, 5] - T[:, 3]) <= 1)
        A_ub.append(moved_g.astype(float)); b_ub.append(eps)
    elif model == "interaction1":
        free = np.abs(T[:, 5] - T[:, 4]) <= 1
        A_ub.append(inter.astype(float)); b_ub.append(eps)
    elif model == "additive":
        free = ~inter
        A_ub.append(moved_g.astype(float)); b_ub.append(eps)
    elif model == "none":
        free = ~moved_g
    Aeq = np.vstack([A, np.ones(n)])[:, free]; beq = np.append(b, 1.0)
    c = (T[:, 1] * T[:, 2]).astype(float)[free]
    Aub = np.array(A_ub)[:, free] if A_ub else None
    res = []
    for sgn in (1, -1):
        r = simplex.linprog(sgn * c, A_eq=Aeq, b_eq=beq, A_ub=Aub, b_ub=b_ub if A_ub else None)
        v = sgn * r["fun"] if r["status"] == "optimal" else np.nan
        rs = _scipy_linprog(sgn * c, A_eq=Aeq, b_eq=beq, A_ub=Aub, b_ub=b_ub if A_ub else None, bounds=(0, None), method="highs")
        vs = sgn * rs.fun if rs.status == 0 else np.nan
        XCHECK["n"] += 1
        if np.isnan(v) != np.isnan(vs):
            XCHECK["status_mismatch"] += 1
            XCHECK["mismatches"].append(dict(model=model, eps=eps, sense="min" if sgn == 1 else "max",
                                             numpy_simplex=None if np.isnan(v) else v, scipy_highs=None if np.isnan(vs) else vs))
        elif not np.isnan(v):
            XCHECK["max_abs_diff"] = max(XCHECK["max_abs_diff"], abs(v - vs))
        res.append(v)
    return res


def main():
    with Run(__file__, data=C.HELPERS, seed=11, root=C.RESULTS) as run:
        rng = np.random.default_rng(11)
        errs = part_a(rng)
        out = dict(part_a_max_abs_error=errs)
        pA, pB = 0.10, 0.12
        grid = [0, 0.0025, 0.005, 0.0075, 0.01, 0.015, 0.02, 0.03, 0.04, 0.05, 0.075, 0.10]
        scen = {}
        for label, pAB in (("positive", 0.06), ("negative", 0.0), ("mild_positive", 0.025)):
            for sp_label, spill in (("no_spill", None),
                                    ("additive_spill", lambda ca, sa, sb, b: (max(b - 1, 0),) * 2 if sa == 1 or ca >= 3 else (b, b))):
                T, w = population(pA, pB, pAB, spill)
                A, b = observed(T, w)
                rows = []
                for eps in grid:
                    row = dict(eps=eps)
                    for model in ("general", "interaction", "general1", "interaction1", "additive"):
                        lo, hi = sharp(T, A, b, eps, model)
                        row[model] = [lo, hi]
                    rows.append(row)
                # sign breakdown: smallest eps on the grid at which [lo, hi] contains pA*pB (association sign lost)
                def brk(model):
                    for r in rows:
                        lo, hi = r[model]
                        if lo - 1e-9 <= pA * pB <= hi + 1e-9:
                            return r["eps"]
                    return f"> {grid[-1]}"
                # finer bisection for the general and interaction models
                def bisect(model):
                    """returns (eps_feasible, eps_breakdown): smallest budget at which the model fits the population
                    data, and smallest budget at which the sharp set for p_AB contains pA*pB."""
                    def contains(e):
                        lo, hi = sharp(T, A, b, e, model)
                        if np.isnan(lo):
                            return None
                        return lo - 1e-9 <= pA * pB <= hi + 1e-9
                    if contains(0.0) is None:
                        a_, b_ = 0.0, 1.0
                        for _ in range(22):
                            mid = (a_ + b_) / 2
                            if contains(mid) is None:
                                a_ = mid
                            else:
                                b_ = mid
                        feas = b_
                    else:
                        feas = 0.0
                    if contains(feas + 1e-6):
                        return dict(eps_feasible=feas, eps_breakdown=feas)
                    lo_e, hi_e = feas, 1.0
                    for _ in range(22):
                        mid = (lo_e + hi_e) / 2
                        if contains(mid):
                            hi_e = mid
                        else:
                            lo_e = mid
                    return dict(eps_feasible=feas, eps_breakdown=hi_e)
                scen[f"{label}/{sp_label}"] = dict(pA=pA, pB=pB, pAB=pAB, product=pA * pB, rows=rows,
                                                   breakdown_grid={m: brk(m) for m in ("general", "interaction", "general1", "interaction1", "additive")},
                                                   breakdown_bisect={m: bisect(m) for m in ("general", "interaction", "general1", "interaction1", "additive")})
                print(label, sp_label, scen[f"{label}/{sp_label}"]["breakdown_bisect"], rows[4])
        out["lp"] = scen
        out["scipy_highs_crosscheck"] = dict(XCHECK)
        print("scipy cross-check", XCHECK)
        print(json.dumps(errs))
        run.save("c4_1_identification.json", out)
        print("stamp", run.stamp)


if __name__ == "__main__":
    main()
