"""For K<=4 and J=0..K: which design families F identify the whole joint law of Z (all mu_B), the minimum
|F|, how many minimum families, and whether every identifying F contains U_J={A: |A|>=K-J}.
Identification of mu_B: e_B in rowspace of window-[|B|-J,|B|] evaluation matrix on F (see NOTES)."""
import sys
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round6/sandbox/fields/list_experiments/pipeline")
import numpy as np
from runstamp import Run
pc = lambda x: bin(x).count("1")

def level_ok(K, J, n, Fpts):
    mons = [C for C in range(1 << K) if n - J <= pc(C) <= n]
    top = [i for i, C in enumerate(mons) if pc(C) == n]
    E = np.array([[1.0 if (C & ~A) == 0 else 0.0 for C in mons] for A in Fpts]).reshape(len(Fpts), len(mons))
    r = np.linalg.matrix_rank(E) if len(Fpts) else 0
    # all top coefficients identified <=> rank(E) == rank([E; I_top])  - (#top)
    I = np.zeros((len(top), len(mons)))
    for j, i in enumerate(top): I[j, i] = 1
    return np.linalg.matrix_rank(np.vstack([E, I])) == r + 0 if False else np.linalg.matrix_rank(np.vstack([E, I])) == r

def full_joint(K, J, Fpts):
    return all(level_ok(K, J, n, Fpts) for n in range(1, K + 1))

with Run(__file__, root="/mnt/project-files/list-idea-agents/round6/d2/results") as run:
    out = {}
    for K in range(1, 5):
        N = 1 << K
        for J in range(0, K + 1):
            UJ = [A for A in range(N) if pc(A) >= K - J]
            ok = []
            for fm in range(1 << N):
                Fpts = [A for A in range(N) if fm >> A & 1]
                if full_joint(K, J, Fpts): ok.append(fm)
            sizes = [pc(f) for f in ok]; m = min(sizes)
            mins = [[A for A in range(N) if f >> A & 1] for f in ok if pc(f) == m]
            contain = all(all(f >> A & 1 for A in UJ) for f in ok)
            rec = dict(n_identifying=len(ok), min_size=m, n_min=len(mins), example_min=mins[:3],
                       all_contain_UJ=contain, UJ_size=len(UJ), UJ_alone_ok=full_joint(K, J, UJ))
            out[f"K{K}_J{J}"] = rec; print(K, J, rec, flush=True)
    run.save("min_full_joint.json", out)
