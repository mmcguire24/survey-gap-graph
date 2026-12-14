"""r1 checks of B1-DBL: own design matrix, rank, restriction count; counterexample to 'only testable implication'
(observed tables that meet every equal-total restriction but no nonnegative joint law produces)."""
import os, sys, json, itertools
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, R4 + "/sandbox/fields/list_experiments/pipeline")
from runstamp import Run

def design(JA, JB):
    # unknowns x[(z,a,b)]; observed: group1 cells (tA, b), group2 cells (a, tB)
    X = [(z, a, b) for z in (0, 1) for a in range(JA + 1) for b in range(JB + 1)]
    O1 = [(t, b) for t in range(JA + 2) for b in range(JB + 1)]
    O2 = [(a, t) for a in range(JA + 1) for t in range(JB + 2)]
    M = np.zeros((len(O1) + len(O2), len(X)))
    for j, (z, a, b) in enumerate(X):
        M[O1.index((a + z, b)), j] = 1
        M[len(O1) + O2.index((a, b + z)), j] = 1
    return M, X, O1, O2

out = {}
with Run(__file__, seed=3, root=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")) as run:
    rng = np.random.default_rng(3)
    rk = {}
    for JA in range(1, 7):
        for JB in range(1, 7):
            M, X, O1, O2 = design(JA, JB)
            r = np.linalg.matrix_rank(M)
            # restrictions on observable distributions = (#cells - 2 normalisations) - (#unknowns - 1)
            nres = (M.shape[0] - 2) - (r - 1)
            # total-law contrasts
            S = []
            for s in range(JA + JB + 2):
                c = np.zeros(M.shape[0])
                for i, (t, b) in enumerate(O1):
                    if t + b == s: c[i] = 1
                for i, (a, t) in enumerate(O2):
                    if a + t == s: c[len(O1) + i] = -1
                S.append(c)
            S = np.array(S)
            L = null_space(M.T)                    # left null space
            same = np.linalg.matrix_rank(np.c_[L, S.T]) == L.shape[1] == np.linalg.matrix_rank(S)
            rk[f"{JA},{JB}"] = dict(rank=int(r), unknowns=M.shape[1], full=bool(r == M.shape[1]), restrictions=int(nres),
                                   expected=JA + JB + 1, left_null_eq_total_contrasts=bool(same))
    out["rank"] = rk
    out["all_identified"] = all(v["full"] for v in rk.values())
    out["all_restr_ok"] = all(v["restrictions"] == v["expected"] and v["left_null_eq_total_contrasts"] for v in rk.values())
    # counterexample J_A = J_B = 1: find observed tables (two valid distributions, equal total law) not produced
    # by any nonnegative joint law: perturb a valid joint along a signed direction in the unknown space.
    JA = JB = 1
    M, X, O1, O2 = design(JA, JB)
    x0 = np.full(len(X), 1 / len(X))
    # signed 'joint' with one negative cell
    xs = x0.copy(); i_neg = X.index((1, 0, 0)); xs[i_neg] = -0.05; xs[X.index((0, 0, 0))] += 0.175
    xs = xs / xs.sum()
    obs = M @ xs
    feas = linprog(np.zeros(len(X)), A_eq=M, b_eq=obs, bounds=[(0, None)] * len(X), method="highs")
    tot1 = [sum(obs[i] for i, (t, b) in enumerate(O1) if t + b == s) for s in range(JA + JB + 2)]
    tot2 = [sum(obs[len(O1) + i] for i, (a, t) in enumerate(O2) if a + t == s) for s in range(JA + JB + 2)]
    out["counterexample"] = dict(JA=JA, JB=JB, signed_joint=dict(zip(map(str, X), xs.round(4).tolist())),
        group1_table=dict(zip(map(str, O1), obs[:len(O1)].round(4).tolist())),
        group2_table=dict(zip(map(str, O2), obs[len(O1):].round(4).tolist())),
        observed_all_nonneg=bool(obs.min() >= 0), group_sums=[float(obs[:len(O1)].sum()), float(obs[len(O1):].sum())],
        total_law_g1=np.round(tot1, 6).tolist(), total_law_g2=np.round(tot2, 6).tolist(),
        nonneg_joint_exists=bool(feas.status == 0))
    run.save("dbl_check.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "rank"}, indent=1)); print(out["all_identified"], out["all_restr_ok"])
