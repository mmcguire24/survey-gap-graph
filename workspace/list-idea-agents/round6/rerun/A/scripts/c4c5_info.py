"""C4/C5: efficient information for pi in calibrated masking designs, computed directly as the Schur complement of
the per-respondent Fisher information of the two-arm model (treated arm: Y ~ A G with A = (1-pi)K0 + pi K1; calibration
arm: X ~ G), parameters (pi, G_1..G_{m-1}), G_m = 1 - sum. Independent of the duality formula in proof.md.
I_known = sum_y d(y)^2/g(y), d = (K1-K0)G (everyone treated, G known)."""
import json, sys, random
import mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 50

def fisher_parts(K0, K1, G, pi, lam, num):
    """K0,K1: lists of columns (per x) of output probs; returns (I_unk, I_known). num: 'mp' or 'fr'."""
    m, ny = len(G), len(K0[0])
    one = Fr(1) if num == 'fr' else mp.mpf(1)
    A = [[(one - pi) * K0[x][y] + pi * K1[x][y] for x in range(m)] for y in range(ny)]
    g = [sum(A[y][x] * G[x] for x in range(m)) for y in range(ny)]
    d = [sum((K1[x][y] - K0[x][y]) * G[x] for x in range(m)) for y in range(ny)]
    # derivative vectors of the treated law wrt params; pi first, then G_j (j < m-1)
    dT = [d] + [[A[y][j] - A[y][m - 1] for y in range(ny)] for j in range(m - 1)]
    dC = [[0 * one] * m] + [[(one if x == j else 0 * one) - (one if x == m - 1 else 0 * one) for x in range(m)] for j in range(m - 1)]
    p = m
    I = [[0 * one] * p for _ in range(p)]
    for a in range(p):
        for b in range(p):
            sT = sum(dT[a][y] * dT[b][y] / g[y] for y in range(ny) if g[y] != 0)
            sC = sum(dC[a][x] * dC[b][x] / G[x] for x in range(m))
            I[a][b] = lam * sT + (one - lam) * sC
    Ikn = sum(d[y] ** 2 / g[y] for y in range(ny) if g[y] != 0)
    if num == 'fr':
        import sympy as sp
        Mx = sp.Matrix(I); S = Mx[0, 0] - (Mx[0, 1:] * Mx[1:, 1:].inv() * Mx[1:, 0])[0, 0]
        return sp.nsimplify(S), Ikn
    Mx = mp.matrix(I)
    if p == 1: return Mx[0, 0], Ikn
    Ipp = Mx[0, 0]; IpG = Mx[0, 1:p]; IGG = Mx[1:p, 1:p]
    S = Ipp - (IpG * mp.inverse(IGG) * IpG.T)[0, 0]
    return S, Ikn

def dirichlet(k, rng, alpha=1.0):
    v = [rng.gammavariate(alpha, 1) for _ in range(k)]; s = sum(v); return [mp.mpf(x) / s for x in v]

def onehot(i, n): return [mp.mpf(1) if j == i else mp.mpf(0) for j in range(n)]

def random_design(rng):
    kind = rng.choice(['dense', 'deterministic', 'list', 'OR'])
    if kind == 'dense':
        m, ny = rng.randint(2, 5), rng.randint(2, 6)
        K0 = [dirichlet(ny, rng, 0.5) for _ in range(m)]; K1 = [dirichlet(ny, rng, 0.5) for _ in range(m)]
        G = dirichlet(m, rng)
    elif kind == 'deterministic':
        m, ny = rng.randint(2, 5), rng.randint(2, 6)
        K0 = [onehot(rng.randrange(ny), ny) for _ in range(m)]; K1 = [onehot(rng.randrange(ny), ny) for _ in range(m)]
        G = dirichlet(m, rng)
    elif kind == 'list':
        J = rng.randint(1, 8); m, ny = J + 1, J + 2
        K0 = [onehot(x, ny) for x in range(m)]; K1 = [onehot(x + 1, ny) for x in range(m)]
        if rng.random() < 0.5: G = dirichlet(m, rng)
        else:
            r = mp.mpf(rng.uniform(0.05, 0.95)); w = [r ** x for x in range(m)]; s = sum(w); G = [x / s for x in w]
    else:
        th = mp.mpf(rng.uniform(0.01, 0.99)); m = ny = 2
        K0 = [onehot(0, 2), onehot(1, 2)]; K1 = [onehot(1, 2), onehot(1, 2)]; G = [1 - th, th]
    pi = mp.mpf(10) ** mp.mpf(rng.uniform(-7, mp.log10(0.99)))
    lam = mp.mpf(rng.uniform(0.02, 0.98))
    return kind, K0, K1, G, pi, lam

def c4(n, seed):
    rng = random.Random(seed)
    worst1, worst2, rows = None, None, []
    for i in range(n):
        kind, K0, K1, G, pi, lam = random_design(rng)
        Ih, Ik = fisher_parts(K0, K1, G, pi, mp.mpf(0.5), 'mp')
        Il, _ = fisher_parts(K0, K1, G, pi, lam, 'mp')
        if Ik <= mp.mpf(10) ** -40: continue  # uninformative design (d = 0)
        r1 = Ih / Ik; r2 = Il / (lam * Ik)
        rows.append((kind, float(pi), float(r1), float(r2)))
        if worst1 is None or r1 < worst1[0]: worst1 = (r1, kind, float(pi))
        if worst2 is None or r2 > worst2[0]: worst2 = (r2, kind, float(pi), float(lam))
    bykind = {}
    for k, p, a, b in rows:
        e = bykind.setdefault(k, {'n': 0, 'min_r1': 9, 'max_r2': 0}); e['n'] += 1
        e['min_r1'] = min(e['min_r1'], a); e['max_r2'] = max(e['max_r2'], b)
    return {'n_designs_used': len(rows), 'min_I_unk_half_over_I_known': mp.nstr(worst1[0], 15), 'argmin': worst1[1:],
            'max_I_unk_lam_over_lam_I_known': mp.nstr(worst2[0], 15), 'argmax': worst2[1:], 'by_kind': bykind,
            'below_quarter': sum(1 for r in rows if r[2] < 0.25 - 1e-12), 'above_one': sum(1 for r in rows if r[3] > 1 + 1e-12)}

def c5():
    J = 4; w = [Fr(1, 2) ** x for x in range(J + 1)]; s = sum(w); f = [x / s for x in w]
    pi, lam = Fr(1, 5), Fr(1, 2)
    g = [(1 - pi) * (f[y] if y <= J else 0) + pi * (f[y - 1] if y >= 1 else 0) for y in range(J + 2)]
    mean = lambda p: sum(i * q for i, q in enumerate(p)); var = lambda p: sum(i * i * q for i, q in enumerate(p)) - mean(p) ** 2
    nvar_dim = var(g) / lam + var(f) / (1 - lam)
    K0 = [[Fr(1) if y == x else Fr(0) for y in range(J + 2)] for x in range(J + 1)]
    K1 = [[Fr(1) if y == x + 1 else Fr(0) for y in range(J + 2)] for x in range(J + 1)]
    Iu, Ik = fisher_parts(K0, K1, f, pi, lam, 'fr')
    return {'f': [str(x) for x in f], 'nVar_DiM': str(nvar_dim), 'nVar_DiM_float': float(nvar_dim),
            'I_unk': str(Iu), 'inv_I_unk': str(1 / Iu), 'inv_I_unk_float': float(1 / Iu), 'I_known': str(Ik), 'inv_I_known': float(1 / Ik),
            'check_mean_diff_equals_pi': str(mean(g) - mean(f))}

if __name__ == '__main__':
    out = {'C5': c5()}; print(json.dumps(out['C5'], indent=1), flush=True)
    out['C4'] = c4(int(sys.argv[2]), 20261218); print(json.dumps(out['C4'], indent=1))
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
