"""C3: over all nonempty families F of subsets of [K] (arms; arm A reports Y + sum_{k in A} Z_k):
 (a) level-K rank criterion: e_[K] in rowspace of E_K(F) (rows A in F, cols B with max(0,K-J)<=|B|<=K, [B subset A]);
 (b) direct criterion (independent of the level decomposition): the target functional p -> P(Z = all ones) lies in the
     rowspace of the linear map from laws p on {0..J}x{0,1}^K to the arm count laws (at interior laws this is
     identification of a linear functional);
 vs the Hamming-ball rule U_J = {A : |A| >= K-J} subset of F. Exact integer ranks (flint fmpz_mat)."""
import json, sys, time
from flint import fmpz_mat

def popc(x): return bin(x).count('1')

def run(K, J, direct):
    N = 1 << K
    full = N - 1
    colsK = [B for B in range(N) if popc(B) >= max(0, K - J)]
    tK = [1 if B == full else 0 for B in colsK]
    cells = [(y, z) for y in range(J + 1) for z in range(N)]
    tD = [1 if z == full else 0 for (y, z) in cells]
    blocks = {}
    if direct:
        for A in range(N):
            blocks[A] = [[1 if y + popc(z & A) == t else 0 for (y, z) in cells] for t in range(J + popc(A) + 1)]
    U = [A for A in range(N) if popc(A) >= K - J]
    agree = disagree = 0; agreeD = disagreeD = 0; ex = []
    for fam in range(1, 1 << N):
        F = [A for A in range(N) if fam >> A & 1]
        ball = all(fam >> A & 1 for A in U)
        rows = [[1 if (B & A) == B else 0 for B in colsK] for A in F]
        r1 = fmpz_mat(rows).rank(); r2 = fmpz_mat(rows + [tK]).rank()
        rk = (r1 == r2)
        if rk == ball: agree += 1
        else:
            disagree += 1
            if len(ex) < 5: ex.append({'F': F, 'rank_crit': rk, 'ball': ball})
        if direct:
            R = [row for A in F for row in blocks[A]]
            d = fmpz_mat(R).rank() == fmpz_mat(R + [tD]).rank()
            if d == ball: agreeD += 1
            else:
                disagreeD += 1
                if len(ex) < 10: ex.append({'F': F, 'direct': d, 'ball': ball})
    return {'K': K, 'J': J, 'families': (1 << N) - 1, 'rank_agree': agree, 'rank_disagree': disagree,
            'direct_checked': direct, 'direct_agree': agreeD, 'direct_disagree': disagreeD, 'examples': ex}

out = []
for K in (1, 2, 3, 4):
    for J in range(0, K + 2 if K <= 3 else K + 1):
        t = time.time()
        r = run(K, J, direct=(K <= 3 or (sys.argv[2:] and sys.argv[2] == 'direct4')))
        r['sec'] = round(time.time() - t, 1); out.append(r)
        print({k: v for k, v in r.items() if k != 'examples'}, flush=True)
        json.dump(out, open(sys.argv[1], 'w'), indent=1)
