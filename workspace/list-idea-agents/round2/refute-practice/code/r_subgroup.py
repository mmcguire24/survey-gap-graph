"""Independent check of F2T-A (no shared code with f2-transfer or engine).
Per cell g: types (y0, y1, z) with y0,y1 in 0..J, z in {0,1}; no liars, no false confessions.
Observed: control P(y0), treated P(y1+z). Design effect share m_g = P(y1 != y0 | g).
Global: sum_g s_g m_g <= eps. Claim: range of pi_g under global = single-cell range at
eps_g = (eps - sum_{h!=g} s_h m_min_h)/s_g (capped at 1)."""
import itertools, numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(3)
J = 3
T = np.array(list(itertools.product(range(J+1), range(J+1), (0, 1))))
y0, y1, z = T.T; nT = len(T); moved = (y0 != y1).astype(float)

def cell_rows(q0, q1):
    A = [(y0 == c).astype(float) for c in range(J+1)] + [((y1 + z) == c).astype(float) for c in range(J+2)]
    return np.array(A), np.concatenate([q0, q1])

def solve(cells, s, eps, obj_cell, sense, scope='global', mcap=None):
    G = len(cells); n = G*nT
    Aeq = np.zeros((0, n)); beq = []
    for g, (q0, q1) in enumerate(cells):
        A, b = cell_rows(q0, q1); blk = np.zeros((A.shape[0], n)); blk[:, g*nT:(g+1)*nT] = A
        Aeq = np.vstack([Aeq, blk]); beq += list(b)
    Aub, bub = [], []
    if scope == 'global':
        r = np.zeros(n)
        for g in range(G): r[g*nT:(g+1)*nT] = s[g]*moved
        Aub.append(r); bub.append(eps)
    else:
        for g in range(G):
            r = np.zeros(n); r[g*nT:(g+1)*nT] = moved; Aub.append(r); bub.append(mcap[g])
    c = np.zeros(n)
    if obj_cell == 'moved':
        for g in range(G): c[g*nT:(g+1)*nT] = s[g]*moved
    else:
        c[obj_cell*nT:(obj_cell+1)*nT] = z
    res = linprog(sense*c, A_ub=np.array(Aub) if Aub else None, b_ub=bub if bub else None,
                  A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
    return None if res.status != 0 else sense*res.fun

def dgp(pi, defl, infl, p):
    """Control items independent with probs p; a share defl of holders drop one control item (deflation),
    a share infl of everyone adds one (inflation) in treatment."""
    base = np.zeros(J+1)
    for bits in itertools.product((0, 1), repeat=J):
        base[sum(bits)] += np.prod([pk if b else 1-pk for pk, b in zip(p, bits)])
    q1 = np.zeros(J+2)
    for y, py in enumerate(base):
        for zz, pz in ((1, pi), (0, 1-pi)):
            for kind, pk in (('d', defl*zz), ('i', infl), ('n', 1 - defl*zz - infl)):
                yy = max(y-1, 0) if kind == 'd' else (min(y+1, J) if kind == 'i' else y)
                q1[yy+zz] += py*pz*pk
    return base, q1

worst = 0; n_cases = 0
for trial in range(40):
    G = rng.integers(2, 4)
    s = rng.dirichlet(np.ones(G)*2)
    cells = [dgp(rng.uniform(.05, .6), rng.uniform(0, .4)*(rng.random() < .6), rng.uniform(0, .1)*(rng.random() < .4),
                 rng.uniform(.2, .8, J)) for _ in range(G)]
    mmin = [solve([c], [1.0], 1.0, 'moved', 1) for c in cells]
    emin_glob = sum(si*mi for si, mi in zip(s, mmin))
    for eps in (emin_glob + 0.005, emin_glob + 0.02, emin_glob + 0.06):
        for g in range(G):
            eg = min(1.0, (eps - sum(s[h]*mmin[h] for h in range(G) if h != g))/s[g])
            for sense in (1, -1):
                a = solve(cells, s, eps, g, sense)
                b = solve([cells[g]], [1.0], eg, 0, sense)
                worst = max(worst, abs(a-b)); n_cases += 1
print(f'formula check: {n_cases} bound comparisons, max |global - single(eps_g)| = {worst:.2e}')

# How big is the "1/s" effect when other cells need ~0? Example: s=0.1 cell, pooled eps 0.03
cells = [dgp(.3, .25, 0, [.3, .5, .6]), dgp(.15, 0, 0, [.3, .5, .6])]
s = [0.1, 0.9]
mmin = [solve([c], [1.0], 1.0, 'moved', 1) for c in cells]
print('cell eps_min', np.round(mmin, 4), 'pooled eps_min (global)', round(s[0]*mmin[0] + s[1]*mmin[1], 4))
for eps in (0.03,):
    lo = solve(cells, s, eps, 0, 1); hi = solve(cells, s, eps, 0, -1)
    lo_l = solve([cells[0]], [1.0], eps, 0, 1); hi_l = solve([cells[0]], [1.0], eps, 0, -1)
    print(f'eps {eps}: small-cell global [{lo:.3f},{hi:.3f}]  local(eps) {None if lo_l is None else (round(lo_l,3), round(hi_l,3))}  truth 0.30')
