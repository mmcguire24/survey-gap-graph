"""Exhaustive check of conjecture C1 (identification of mu_B = P(Z_B = 1) from counts over subsets).
For K<=4, every design family F of subsets of [K], every J (controls) and every B={0..b-1}:
 identified  <=> e_B in rowspace of the evaluation matrix of window-[b-J,b] multilinear monomials on F
 C1 predicate <=> exists D disjoint from B with {D|A': A' subset B, |B\A'| <= J+|D|} subset F.
Exact rank via integer fraction-free elimination is slow; we use numpy rank (0/1 matrices, <=16x15) and
re-check every mismatch with sympy exact rank."""
import sys, itertools, json
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round6/sandbox/fields/list_experiments/pipeline")
import numpy as np, sympy
from runstamp import Run

def popc(x): return bin(x).count("1")

def identified(K, J, Bm, Fpts, exact=False):
    b = popc(Bm)
    mons = [C for C in range(1 << K) if b - J <= popc(C) <= b]
    E = np.array([[1 if (C & ~A) == 0 else 0 for C in mons] for A in Fpts], dtype=float).reshape(len(Fpts), len(mons))
    e = np.array([[1.0 if C == Bm else 0.0 for C in mons]])
    if exact:
        r1 = sympy.Matrix(E.astype(int)).rank() if len(Fpts) else 0
        r2 = sympy.Matrix(np.vstack([E, e]).astype(int)).rank()
    else:
        r1 = np.linalg.matrix_rank(E) if len(Fpts) else 0
        r2 = np.linalg.matrix_rank(np.vstack([E, e]))
    return r1 == r2

def c1(K, J, Bm, Fset):
    rest = ((1 << K) - 1) & ~Bm
    subsB = [A for A in range(1 << K) if (A & ~Bm) == 0]
    D = rest
    while True:
        need = [D | A for A in subsB if popc(Bm & ~A) <= J + popc(D)]
        if all(p in Fset for p in need):
            return True
        if D == 0: break
        D = (D - 1) & rest
    return False

with Run(__file__, root="/mnt/project-files/list-idea-agents/round6/d2/results") as run:
    out = {}
    for K in range(1, 5):
        N = 1 << K
        for J in range(0, K + 1):
            for b in range(1, K + 1):
                Bm = (1 << b) - 1
                tot = agree = 0; mism = []
                for fm in range(1 << N):
                    Fpts = [A for A in range(N) if fm >> A & 1]
                    Fset = set(Fpts)
                    i1 = identified(K, J, Bm, Fpts); i2 = c1(K, J, Bm, Fset)
                    if i1 != i2:
                        i1 = identified(K, J, Bm, Fpts, exact=True)
                    tot += 1; agree += (i1 == i2)
                    if i1 != i2 and len(mism) < 5: mism.append(Fpts)
                out[f"K{K}_J{J}_b{b}"] = dict(families=tot, agree=agree, mismatches=mism)
                print(K, J, b, tot, agree, mism[:2], flush=True)
    run.save("enum_c1.json", out)
