"""r1 B1-DBL (own design matrix, own solver; does not use b1's recursion):
1. rank / identification and left-null-space = equal-law-of-total contrasts, J_A, J_B in 1..6;
2. recovery by least squares (not the recursion) on random joints;
3. 'only testable implication' claim: observed table pairs that meet every equal-total equality and are valid
   probability tables, yet no nonnegative joint law produces them (inequality restrictions, the double-list
   analogue of the Blair-Imai nonnegative-shares test). Standard assumptions (NoDesignEffect, NoLiars,
   NoFalseConfessions in both lists) are the model; nothing is relaxed."""
import os, sys, json
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, R4 + "/sandbox/fields/list_experiments/pipeline")
from runstamp import Run
HERE = os.path.dirname(os.path.abspath(__file__))

def design(JA, JB):
    X = [(z, a, b) for z in (0, 1) for a in range(JA + 1) for b in range(JB + 1)]
    O1 = [(t, b) for t in range(JA + 2) for b in range(JB + 1)]
    O2 = [(a, t) for a in range(JA + 1) for t in range(JB + 2)]
    i1 = {o: i for i, o in enumerate(O1)}; i2 = {o: i for i, o in enumerate(O2)}
    M = np.zeros((len(O1) + len(O2), len(X)))
    for j, (z, a, b) in enumerate(X):
        M[i1[(a + z, b)], j] = 1; M[len(O1) + i2[(a, b + z)], j] = 1
    return M, X, O1, O2

def totals(JA, JB, O1, O2, m):
    S = []
    for s in range(JA + JB + 2):
        c = np.zeros(len(O1) + len(O2))
        for i, (t, b) in enumerate(O1):
            if t + b == s: c[i] = 1
        for i, (a, t) in enumerate(O2):
            if a + t == s: c[len(O1) + i] = -1
        S.append(c)
    return np.array(S)

out = {}
with Run(__file__, seed=17, root=HERE + "/results") as run:
    rng = np.random.default_rng(17)
    rk = {}; maxerr = 0.0
    for JA in range(1, 7):
        for JB in range(1, 7):
            M, X, O1, O2 = design(JA, JB)
            r = int(np.linalg.matrix_rank(M)); L = null_space(M.T); S = totals(JA, JB, O1, O2, M)
            # probability-scale restrictions: left null dim minus the one 'both tables have the same mass' contrast
            same = int(np.linalg.matrix_rank(np.c_[L, S.T])) == L.shape[1] == int(np.linalg.matrix_rank(S))
            for _ in range(10):
                x = rng.dirichlet(np.ones(len(X))); xr = np.linalg.lstsq(M, M @ x, rcond=None)[0]
                maxerr = max(maxerr, float(np.abs(xr - x).max()))
            rk[f"{JA},{JB}"] = dict(rank=r, unknowns=len(X), identified=r == len(X), restrictions=L.shape[1] - 1,
                                    expected=JA + JB + 1, left_null_is_total_contrasts=bool(same))
    out["rank"] = rk
    out["n_identified"] = sum(v["identified"] for v in rk.values())
    out["n_restr_ok"] = sum(v["restrictions"] == v["expected"] and v["left_null_is_total_contrasts"] for v in rk.values())
    out["max_lstsq_recovery_err"] = maxerr
    # 3. explicit counterexample J_A = J_B = 1
    JA = JB = 1; M, X, O1, O2 = design(JA, JB)
    xs = np.full(len(X), 1 / 8); xs[X.index((1, 0, 0))] = -0.05; xs[X.index((0, 0, 0))] += 0.175  # keeps total mass 1
    obs = M @ xs; S = totals(JA, JB, O1, O2, M)
    lp = linprog(np.zeros(len(X)), A_eq=M, b_eq=obs, bounds=[(0, None)] * len(X), method="highs")
    out["counterexample_J1_J1"] = dict(signed_joint={str(k): round(float(v), 4) for k, v in zip(X, xs)},
        group1_P_TA_CB={str(k): round(float(v), 4) for k, v in zip(O1, obs[:len(O1)])},
        group2_P_CA_TB={str(k): round(float(v), 4) for k, v in zip(O2, obs[len(O1):])},
        tables_valid=bool(obs.min() >= 0 and abs(obs[:len(O1)].sum() - 1) < 1e-12 and abs(obs[len(O1):].sum() - 1) < 1e-12),
        equal_total_max_abs=float(np.abs(S @ obs).max()), nonneg_joint_exists=bool(lp.status == 0), lp_status=int(lp.status))
    # random: J_A = J_B = 3, joints near the boundary perturbed to one negative cell
    JA = JB = 3; M, X, O1, O2 = design(JA, JB); S = totals(JA, JB, O1, O2, M)
    cnt = dict(tried=0, tables_valid=0, equal_totals=0, no_nonneg_joint=0)
    for _ in range(2000):
        x = rng.dirichlet(np.full(len(X), 0.7)); j = rng.integers(len(X)); x[j] -= rng.uniform(0.005, 0.03); x = x / x.sum()
        o = M @ x; cnt["tried"] += 1
        if o.min() < 0: continue
        cnt["tables_valid"] += 1
        if np.abs(S @ o).max() < 1e-12: cnt["equal_totals"] += 1
        if linprog(np.zeros(len(X)), A_eq=M, b_eq=o, bounds=[(0, None)] * len(X), method="highs").status != 0: cnt["no_nonneg_joint"] += 1
    out["random_J3_J3"] = cnt
    run.save("dbl_check2.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "rank"}, indent=1))
