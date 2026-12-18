"""C2: Greene-Kleitman symmetric chain decomposition (SCD) of 2^[K] built by bracket matching
(element i in A <-> ')' , not in A <-> '('; each ')' is matched to the nearest unmatched '(' on its left).
Unmatched positions read ')..)(..(' ; a chain = all sets with the same matched pairs, ordered by how many
unmatched positions are ')'. F_J = top J+1 sets of every chain. Check |F_J| = M(K,J) (sum of J+1 largest
binomials) and that E_n(F_J) (rows A in F, cols B with max(0,n-J)<=|B|<=min(n,K), entry [B subset A]) has
full column rank mod p = 2^31-1 for n=1..K (full rank mod p implies full rank over Q)."""
import itertools, json, sys, time
from math import comb
from flint import nmod_mat
P = 2**31 - 1

def chains(K):
    seen, out = set(), []
    for mask in range(1 << K):
        if mask in seen: continue
        stack, unmatched = [], []
        for i in range(K):
            if mask >> i & 1:  # ')'
                if stack: stack.pop()
                else: unmatched.append(i)
            else: stack.append(i)
        unm = sorted(unmatched + stack)  # unmatched ')' positions all precede unmatched '(' positions
        base = mask & ~sum(1 << i for i in unm)
        ch = [base | sum(1 << i for i in unm[:k]) for k in range(len(unm) + 1)]
        for s in ch: assert s not in seen; seen.add(s)
        out.append(ch)
    assert len(seen) == 1 << K
    for ch in out:  # symmetric: sizes i..K-i consecutive, nested
        sz = [bin(s).count('1') for s in ch]
        assert sz == list(range(sz[0], sz[0] + len(ch))) and sz[0] + sz[-1] == K
        assert all(ch[t] & ch[t + 1] == ch[t] for t in range(len(ch) - 1))
    return out

def M(K, J):
    return sum(sorted((comb(K, i) for i in range(K + 1)), reverse=True)[:J + 1])

def full_rank_all_levels(F, K, J):
    for n in range(1, K + 1):
        cols = [B for B in range(1 << K) if max(0, n - J) <= bin(B).count('1') <= min(n, K)]
        if len(cols) > len(F): return False, n
        m = nmod_mat(len(F), len(cols), [1 if (B & A) == B else 0 for A in F for B in cols], P)
        if m.rank() != len(cols): return False, n
    return True, None

res = []
for K in range(1, int(sys.argv[2]) + 1):
    ch = chains(K)
    for J in range(0, K):
        t = time.time()
        F = sorted({s for c in ch for s in c[-(J + 1):]})
        ok, bad = full_rank_all_levels(F, K, J)
        res.append({'K': K, 'J': J, 'size': len(F), 'M': M(K, J), 'size_eq_M': len(F) == M(K, J), 'full_rank_all_n': ok, 'first_fail_n': bad, 'sec': round(time.time() - t, 2)})
        print(res[-1], flush=True)
json.dump(res, open(sys.argv[1], 'w'), indent=1)
