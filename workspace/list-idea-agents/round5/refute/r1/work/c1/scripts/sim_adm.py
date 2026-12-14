"""c1-ADM simulation (ADEMP plan in NOTES.md). Size and power of tests of no design effect when the direct
question is asked first, holding no liars, no false confessions, no false direct admission, randomization."""
import math, json, sys
import numpy as np
from common import *
from runstamp import Run
from c1lib import aronow_test1, shift_perm_test, ineq_test, full_content_test

J = 4
P_TYPE = {'adm': 0.55, 'wh': 0.45, 'non': 0.35}


def draw(n, pD, de, delta, rng):
    D = (rng.random(n) < pD).astype(int)
    X = np.where(D == 1, 1, (rng.random(n) < 0.20).astype(int))
    p = np.where(D == 1, P_TYPE['adm'], np.where(X == 1, P_TYPE['wh'], P_TYPE['non']))
    W = rng.binomial(J, p)
    T = (rng.random(n) < 0.5).astype(int)
    W1 = W.copy()
    u = rng.random(n)
    if de == 'defl_D0':
        m = (D == 0) & (W >= 1) & (u < delta); W1[m] -= 1
    elif de == 'infl':
        m = (W < J) & (u < delta); W1[m] += 1
    elif de == 'spread_D1':
        up = (D == 1) & (u < delta / 2) & (W < J); dn = (D == 1) & (u >= delta / 2) & (u < delta) & (W > 0)
        W1[up] += 1; W1[dn] -= 1
    elif de == 'defl_all':
        m = (W >= 1) & (u < delta); W1[m] -= 1
    V = np.where(T == 1, W1 + X, W)   # no liars, no false confessions: treated report = W(1) + X
    return V, T, D


def tv_admitters(pD, de, delta):
    """Exact min share of admitters whose control count moved = TV(law W(1) | D=1, law W(0) | D=1)."""
    from math import comb
    p = P_TYPE['adm']
    f0 = np.array([comb(J, w) * p ** w * (1 - p) ** (J - w) for w in range(J + 1)])
    f1 = f0.copy()
    if de == 'infl':
        mv = f0[:J] * delta; f1[:J] -= mv; f1[1:] += mv
    elif de == 'spread_D1':
        up = f0[:J] * delta / 2; dn = f0[1:] * delta / 2
        f1[:J] -= up; f1[1:] += up; f1[1:] -= dn; f1[:J] += dn
    elif de == 'defl_all':
        mv = f0[1:] * delta; f1[1:] -= mv; f1[:J] += mv
    return 0.5 * float(np.abs(f1 - f0).sum())


def one(n, pD, de, delta, rng, B=999):
    V, T, D = draw(n, pD, de, delta, rng)
    a1, a0 = V[(T == 1) & (D == 1)], V[(T == 0) & (D == 1)]
    r = {}
    r['M1_aronow_mean'] = aronow_test1(a1, a0)[2] if len(a1) > 1 and len(a0) > 1 else 1.0
    r['M2_shift_perm'] = shift_perm_test(a1, a0, J, B=B, rng=rng)[0]
    r['M3_pooled_ineq'] = ineq_test(V[T == 1], V[T == 0], J)[0]
    r['M6_mean_or_shift_bonf'] = min(1.0, 2 * min(r['M1_aronow_mean'], r['M2_shift_perm']))  # added after first run
    p4, comps = full_content_test(V, T, D, J, B=B, rng=rng)
    r['M4_full_content'] = p4
    r['M5_denier_ineq'] = comps['ineq_deniers']
    return r


if __name__ == '__main__':
    seed = 20261213
    rng = np.random.default_rng(seed)
    cells = []
    for n in (500, 1000):
        for pD in (0.10, 0.50):
            cells.append((n, pD, 'none', 0.0, 2000))
            for de, ds in (('defl_D0', (0.05, 0.10, 0.20)), ('infl', (0.05, 0.10, 0.20)),
                           ('spread_D1', (0.10, 0.20, 0.40)), ('defl_all', (0.05, 0.10, 0.20))):
                for dl in ds:
                    cells.append((n, pD, de, dl, 1000))
    with Run(__file__, data=[], seed=seed, root=RESULTS) as run:
        res = []
        for (n, pD, de, dl, R) in cells:
            acc = {}
            for _ in range(R):
                for k, p in one(n, pD, de, dl, rng).items():
                    acc.setdefault(k, 0); acc[k] += (p <= 0.05)
            row = dict(n=n, pD=pD, de=de, delta=dl, R=R, tv_admitters=round(tv_admitters(pD, de, dl), 4))
            for k, c in acc.items():
                pr = c / R
                row[k] = round(pr, 4); row[k + '_mcse'] = round(math.sqrt(pr * (1 - pr) / R), 4)
            res.append(row)
            print({k: v for k, v in row.items() if not k.endswith('mcse')}, flush=True)
        run.save('sim_adm.json', res)
