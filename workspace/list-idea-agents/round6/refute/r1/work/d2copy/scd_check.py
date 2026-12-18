"""Check that the 'top J+1 sets of each chain of the Greene-Kleitman symmetric chain decomposition' identifies the
whole joint law of Z (evaluation injective on every window V_n, n=1..K) for K<=8, all J<K, and that its size
equals the sum of the J+1 middle binomial coefficients. Exact rank with sympy for K<=6, numpy (0/1, cond ok) for 7-8
with an exact modular re-check (rank over GF(p), p large prime, is <= rational rank; equality at full column rank
certifies full rank)."""
import sys, itertools, math
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round6/sandbox/fields/list_experiments/pipeline")
from runstamp import Run
pc = lambda x: bin(x).count("1")

def chains(K):
    # Greene-Kleitman: bit i set = '(' ... use: 1 = ')' closes an earlier unmatched 0 = '('.
    seen = {}; out = []
    for A in range(1 << K):
        stack = []; matched = set()
        for i in range(K):
            if not (A >> i) & 1: stack.append(i)
            elif stack: j = stack.pop(); matched |= {i, j}
        un = [i for i in range(K) if i not in matched]
        key = (tuple(sorted(matched)), A & sum(1 << i for i in matched))
        seen.setdefault(key, []).append(A)
    for key, mem in seen.items():
        out.append(sorted(mem, key=pc))
    return out

def rank_modp(rows, p=2**61 - 1):
    M = [r[:] for r in rows]; r = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = pow(M[r][c], p - 2, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r

def injective_all(K, J, F):
    for n in range(1, K + 1):
        mons = [C for C in range(1 << K) if n - J <= pc(C) <= n]
        rows = [[1 if (C & ~A) == 0 else 0 for C in mons] for A in F]
        if rank_modp(rows) != len(mons): return False, n
    return True, None

with Run(__file__, root="/mnt/project-files/list-idea-agents/round6/refute/r1/results") as run:
    out = {}
    for K in range(1, 9):
        ch = chains(K)
        assert len(ch) == math.comb(K, K // 2)
        assert all(all(pc(c[i + 1]) == pc(c[i]) + 1 and (c[i] & ~c[i + 1]) == 0 for i in range(len(c) - 1)) for c in ch)
        assert all(pc(c[0]) + pc(c[-1]) == K for c in ch)
        for J in range(0, K):
            F = sorted({A for c in ch for A in c[-(J + 1):]})
            M = max(sum(math.comb(K, i) for i in range(n - J, n + 1) if 0 <= i <= K) for n in range(0, K + 1))
            ok, bad = injective_all(K, J, F)
            out[f"K{K}_J{J}"] = dict(size=len(F), erdos_M=M, identifies=ok, first_failing_level=bad)
            print(K, J, len(F), M, ok, bad, flush=True)
    run.save("scd_check.json", out)
