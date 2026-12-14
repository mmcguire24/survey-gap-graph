"""r3: identification in AMJ's one-draw two-block-order design using ALL arm-by-order means (16 moments), not only the
8 DiMs. Additive one-directional spillover of list j's treatment (z_j=1) on list k's count, same in both orders.
Reading R1 (numbered order within block) and R2 (reverse within block)."""
import os, sys, json
import numpy as np
R5 = "/mnt/project-files/list-idea-agents/round5"
sys.path.insert(0, os.path.join(R5, "sandbox/fields/list_experiments/pipeline"))
from runstamp import Run
W = "/mnt/project-files/list-idea-agents/round5/refute/r3/work"

def system(seq, use_levels=True):
    z = {1: {1: 1, 2: 0, 3: 0, 4: 1}, 2: {1: 0, 2: 1, 3: 1, 4: 0}}  # group -> list -> treated
    unk = [f"mu{k}" for k in range(1, 5)] + ["p1", "p2", "p3"] + [f"s{j}{k}" for j in range(1, 5) for k in range(1, 5) if j != k]
    rows, labs = [], []
    for k in range(1, 5):
        for o in (1, 2):
            for g in (1, 2):
                r = np.zeros(len(unk)); r[unk.index(f"mu{k}")] = 1
                if k <= 3 and z[g][k]: r[unk.index(f"p{k}")] = 1
                for j in seq[o][:seq[o].index(k)]:
                    if z[g][j]: r[unk.index(f"s{j}{k}")] = 1
                rows.append(r); labs.append((k, o, g))
    A = np.array(rows)
    if not use_levels:  # only DiMs: E[Y_k|treated arm of k] - E[Y_k|control arm of k] per order
        B = []
        for k in range(1, 5):
            for o in (1, 2):
                i1 = [i for i, l in enumerate(labs) if l[0] == k and l[1] == o and z[l[2]][k] == 1][0]
                i0 = [i for i, l in enumerate(labs) if l[0] == k and l[1] == o and z[l[2]][k] == 0][0]
                B.append(A[i1] - A[i0])
        A = np.array(B)
    ident = {}
    for u in unk:
        e = np.zeros(len(unk)); e[unk.index(u)] = 1
        x, *_ = np.linalg.lstsq(A.T, e, rcond=None)
        ident[u] = bool(np.allclose(A.T @ x, e, atol=1e-9))
    # only spillovers that appear
    used = [u for i, u in enumerate(unk) if np.abs(A[:, i]).sum() > 0]
    return dict(rank=int(np.linalg.matrix_rank(A)), n_moments=len(A), n_params_used=len(used),
                identified=[u for u in used if ident[u]], not_identified=[u for u in used if not ident[u]])

with Run(__file__, data=[], seed=0, root=os.path.join(W, "r3/results")) as run:
    out = {}
    for name, seq in (("R1", {1: [1, 2, 3, 4], 2: [3, 4, 1, 2]}), ("R2", {1: [2, 1, 4, 3], 2: [4, 3, 2, 1]})):
        out[name] = dict(dims_only=system(seq, False), all_means=system(seq, True))
    run.save("amj_ident_full.json", out)
    print(json.dumps(out, indent=1)); print("stamp", run.stamp)

# appended: identifying combination for p1 and p3 with all means under R1 (unique if rank = number of moments)
def combo(seq, target):
    z = {1: {1: 1, 2: 0, 3: 0, 4: 1}, 2: {1: 0, 2: 1, 3: 1, 4: 0}}
    unk = [f"mu{k}" for k in range(1, 5)] + ["p1", "p2", "p3"] + [f"s{j}{k}" for j in range(1, 5) for k in range(1, 5) if j != k]
    rows, labs = [], []
    for k in range(1, 5):
        for o in (1, 2):
            for g in (1, 2):
                r = np.zeros(len(unk)); r[unk.index(f"mu{k}")] = 1
                if k <= 3 and z[g][k]: r[unk.index(f"p{k}")] = 1
                for j in seq[o][:seq[o].index(k)]:
                    if z[g][j]: r[unk.index(f"s{j}{k}")] = 1
                rows.append(r); labs.append(f"E[Y{k}|o{o},g{g}]")
    A = np.array(rows); e = np.zeros(len(unk)); e[unk.index(target)] = 1
    x, *_ = np.linalg.lstsq(A.T, e, rcond=None)
    return {l: round(float(v), 6) for l, v in zip(labs, x) if abs(v) > 1e-9}
print("p1 combo R1:", combo({1: [1, 2, 3, 4], 2: [3, 4, 1, 2]}, "p1"))
print("p3 combo R1:", combo({1: [1, 2, 3, 4], 2: [3, 4, 1, 2]}, "p3"))
print("s34 combo R1:", combo({1: [1, 2, 3, 4], 2: [3, 4, 1, 2]}, "s34"))
