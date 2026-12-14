"""r1 independent check of c1-SPILL: (a) DD bias by large-n Monte Carlo; (b) power of the usual pooled check vs the
interaction contrast under each spillover form (normal-approx z tests, own code); (c) on ACCG, the pooled check's
detectability ratio per DD SE next to c1's rho. Holds randomization, no DE / no liars / no false confessions within a list."""
import os, sys, json, math
import numpy as np, pandas as pd
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(W, 'sandbox/fields/list_experiments/pipeline'))
from runstamp import Run
J, PW = 4, 0.45
def gen(model, s, n, rng):
    W1 = rng.binomial(J, PW, n); W2 = rng.binomial(J, PW, n)
    Z1 = (rng.random(n) < .2).astype(int)
    Z2 = np.where(Z1 == 1, rng.random(n) < .2, rng.random(n) < .2).astype(int)   # independent: P(both)=.04
    T1 = rng.integers(0, 2, n); T2 = rng.integers(0, 2, n); M = rng.random(n) < s
    A1 = A2 = B1 = 0
    if model == 'add': A1 = (M & (W1 < J)).astype(int)
    if model == 'int': B1 = (M & (W1 < J)).astype(int)
    if model == 'bi': A1 = (M & (W1 < J)).astype(int); A2 = (M & (W2 < J)).astype(int)
    return W1 + T1 * Z1 + T2 * A1 + T1 * T2 * B1, W2 + T2 * Z2 + T1 * A2, T1, T2, Z1 * Z2
def dd(Y1, Y2, T1, T2):
    m = lambda a, b: (Y1 * Y2)[(T1 == a) & (T2 == b)].mean()
    return m(1, 1) - m(1, 0) - m(0, 1) + m(0, 0)
def zs(Y, T1, T2):
    c = {(a, b): Y[(T1 == a) & (T2 == b)] for a in (0, 1) for b in (0, 1)}
    v = {k: x.var(ddof=1) / len(x) for k, x in c.items()}; mu = {k: x.mean() for k, x in c.items()}
    zi = ((mu[1, 1] - mu[1, 0]) - (mu[0, 1] - mu[0, 0])) / math.sqrt(sum(v.values()))
    a, b = Y[T2 == 1], Y[T2 == 0]
    zp = (a.mean() - b.mean()) / math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    return zi, zp
with Run(__file__, data=[], seed=7, root=os.path.join(W, 'spill/results')) as run:
    rng = np.random.default_rng(7); out = {}
    for model in ('none', 'add', 'int', 'bi'):
        Y1, Y2, T1, T2, ZZ = gen(model, 0.2, 4_000_000, rng)
        out[f'bias_{model}_s0.2'] = float(dd(Y1, Y2, T1, T2) - ZZ.mean())
    pw = {}
    for model in ('none', 'add', 'int', 'bi'):
        R = 2000; ri = rp = 0
        for _ in range(R):
            Y1, Y2, T1, T2, _z = gen(model, 0.2 if model != 'none' else 0, 1000, rng)
            zi, zp = zs(Y1, T1, T2); ri += abs(zi) > 1.96; rp += abs(zp) > 1.96
        pw[model] = dict(int=ri / R, pool=rp / R, mcse=round(math.sqrt(.25 / R), 4))
    out['power_s0.2_n1000'] = pw
    # ACCG: rho (interaction) and rho_pool = 0.5*SE(DD)/(E[Yk|Tk=1]*SE(pool)) per ordered pair
    rows = []
    for wave in ('main', 'replication'):
        d = pd.read_csv(os.path.join(W, f'seed/data/accg15_{wave}.csv'))
        for j in range(1, 6):
            for k in range(1, 6):
                if j == k: continue
                x = d[[f'list{j}treat', f'list{k}treat', f'list{j}N', f'list{k}N']].dropna()
                Yj, Yk = x[f'list{j}N'].to_numpy(float), x[f'list{k}N'].to_numpy(float)
                Tj, Tk = x[f'list{j}treat'].to_numpy(int), x[f'list{k}treat'].to_numpy(int)
                cells = [(Tj == a) & (Tk == b) for a in (0, 1) for b in (0, 1)]
                sdd = math.sqrt(sum((Yj * Yk)[m].var(ddof=1) / m.sum() for m in cells))
                sint = math.sqrt(sum(Yj[m].var(ddof=1) / m.sum() for m in cells))
                spool = math.sqrt(Yj[Tk == 1].var(ddof=1) / (Tk == 1).sum() + Yj[Tk == 0].var(ddof=1) / (Tk == 0).sum())
                e = Yk[Tk == 1].mean()
                rows.append(dict(wave=wave, j=j, k=k, rho_int=sdd / (e * sint), rho_pool=0.5 * sdd / (e * spool)))
    df = pd.DataFrame(rows)
    out['accg'] = dict(rho_int_min=df.rho_int.min(), rho_int_med=df.rho_int.median(), rho_int_max=df.rho_int.max(),
                       rho_pool_min=df.rho_pool.min(), rho_pool_med=df.rho_pool.median(), rho_pool_max=df.rho_pool.max(),
                       pool_ge_int=int((df.rho_pool >= df.rho_int).sum()), n=len(df), ratio_pool_over_int_med=float((df.rho_pool / df.rho_int).median()))
    run.save('spill_check.json', dict(summary=out, accg_pairs=rows))
    print(json.dumps(out, indent=1, default=float)); print(run.stamp)
