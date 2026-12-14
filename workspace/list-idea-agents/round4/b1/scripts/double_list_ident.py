"""Idea B1-DBL: what a double list identifies under the standard assumptions (no design effect, no liars, no false
confessions in both lists).

Design: lists A (JA control items) and B (JB); group 1 sees the sensitive item in A, group 2 in B; each respondent
answers both lists. Latent joint law p(z, a, b) of (trait, control count A, control count B).
Group 1 observes (T_A, C_B) = (C_A + Z, C_B); group 2 observes (C_A, T_B) = (C_A, C_B + Z).

Checks, for (JA, JB) in a grid:
 1. rank of the linear map p -> (group-1 table, group-2 table) equals the number of unknowns (point identification);
 2. the left null space (testable restrictions, beyond each table summing to 1) is exactly the statement that the
    total count T_A + C_B (group 1) and C_A + T_B (group 2) have the same distribution: JA + JB + 1 restrictions;
 3. the constructive anti-diagonal recursion of NOTES.md recovers p exactly from random p;
 4. the same map under a single-list-per-respondent design (each group answers only its treated list) has rank
    deficiency, so the within-person pairing is what identifies the joint.
"""
import os, sys, json
import numpy as np
from scipy.linalg import null_space

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "..", "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE)
from runstamp import Run  # noqa

ROOT = os.path.abspath(os.path.join(HERE, "..", "results"))


def design(JA, JB):
    nu = (JA + 1) * (JB + 1)
    idx = lambda z, a, b: z * nu + a * (JB + 1) + b
    R1, R2 = [], []
    for t in range(JA + 2):
        for b in range(JB + 1):
            r = np.zeros(2 * nu)
            if t <= JA: r[idx(0, t, b)] = 1
            if t >= 1: r[idx(1, t - 1, b)] = 1
            R1.append(r)
    for a in range(JA + 1):
        for t in range(JB + 2):
            r = np.zeros(2 * nu)
            if t <= JB: r[idx(0, a, t)] = 1
            if t >= 1: r[idx(1, a, t - 1)] = 1
            R2.append(r)
    return np.array(R1), np.array(R2), idx


def recover(M1, M2, JA, JB):
    """Anti-diagonal recursion: u(a,JB) = M2(a,JB+1); u(a,t-1) = u(a-1,t) + M2(a,t) - M1(a,t); v = M1 - shifted u."""
    u = np.zeros((JA + 1, JB + 1)); v = np.zeros((JA + 1, JB + 1))
    for a in range(JA + 1):
        u[a, JB] = M2[a, JB + 1]
        for t in range(1, JB + 1):
            u[a, t - 1] = (u[a - 1, t] if a >= 1 else 0.0) + M2[a, t] - M1[a, t]
    for t in range(JA + 1):
        for b in range(JB + 1):
            v[t, b] = M1[t, b] - (u[t - 1, b] if t >= 1 else 0.0)
    return u, v


def main():
    with Run(__file__, data=[], seed=11, root=ROOT) as run:
        rng = np.random.default_rng(11)
        out = []
        for JA in range(1, 7):
            for JB in range(1, 7):
                R1, R2, idx = design(JA, JB)
                M = np.vstack([R1, R2]); nunk = M.shape[1]
                rank = np.linalg.matrix_rank(M)
                # restrictions: left null space of M, minus the 'tables sum to the same total' direction
                L = null_space(M.T)                        # rows c with c @ M = 0
                # sum-distribution contrasts: for s, P1(T_A + C_B = s) - P2(C_A + T_B = s)
                S = []
                for s in range(JA + JB + 2):
                    c = np.zeros(M.shape[0]); k = 0
                    for t in range(JA + 2):
                        for b in range(JB + 1):
                            if t + b == s: c[k] = 1
                            k += 1
                    for a in range(JA + 1):
                        for t in range(JB + 2):
                            if a + t == s: c[k] = -1
                            k += 1
                    S.append(c)
                S = np.array(S)
                same_space = (np.linalg.matrix_rank(np.vstack([L.T, S])) == np.linalg.matrix_rank(S) == L.shape[1])
                # recursion check
                err = 0.0
                for rep in range(20):
                    p = rng.dirichlet(np.ones(nunk))
                    obs1 = (R1 @ p).reshape(JA + 2, JB + 1); obs2 = (R2 @ p).reshape(JA + 1, JB + 2)
                    u, v = recover(obs1, obs2, JA, JB)
                    pr = np.r_[v.ravel(), u.ravel()]
                    err = max(err, float(np.abs(pr - p).max()))
                # single-list-per-respondent comparison: each group answers only its treated list + the
                # other list's control (same as double list) vs. only the treated list (standard design twice)
                Rs = []
                for t in range(JA + 2):
                    r = np.zeros(nunk)
                    for b in range(JB + 1):
                        if t <= JA: r[idx(0, t, b)] = 1
                        if t >= 1: r[idx(1, t - 1, b)] = 1
                    Rs.append(r)
                rank_single = np.linalg.matrix_rank(np.array(Rs))
                out.append(dict(JA=JA, JB=JB, unknowns=nunk, rank=int(rank), identified=bool(rank == nunk),
                                left_null_dim=int(L.shape[1]), sum_contrasts_dim=int(np.linalg.matrix_rank(S)),
                                restrictions_are_sum_law=bool(same_space),
                                testable_restrictions=int(L.shape[1]) - 1, recursion_max_err=err,
                                rank_treated_list_only=int(rank_single)))
        run.save("double_list_identification.json", out)
        summ = dict(cases=len(out), all_identified=all(o["identified"] for o in out),
                    all_restrictions_sum_law=all(o["restrictions_are_sum_law"] for o in out),
                    restrictions_equal_JA_plus_JB_plus_1=all(o["testable_restrictions"] == o["JA"] + o["JB"] + 1 for o in out),
                    max_recursion_err=max(o["recursion_max_err"] for o in out))
        run.save("summary.json", summ)
        print(json.dumps(summ, indent=1)); print(run.stamp)


if __name__ == "__main__":
    main()
