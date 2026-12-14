"""Reproduce Aronow, Coppock, Crawford and Green 2015, online appendix C (Placebo Tests I and II)."""
import math
import numpy as np, pandas as pd
from common import *
from runstamp import Run
from c1lib import aronow_test1, Phi

PUB1 = {('A', 1): (0.938, 0.104, 0.549, 327), ('A', 2): (0.949, 0.089, 0.566, 281), ('A', 3): (0.816, 0.311, 0.554, 31),
        ('A', 4): (1.048, 0.297, 0.872, 42), ('A', 5): (0.711, 0.133, 0.029, 206),
        ('B', 1): (0.739, 0.110, 0.018, 299), ('B', 2): (0.795, 0.097, 0.034, 263), ('B', 3): (0.301, 0.262, 0.008, 50),
        ('B', 4): (1.005, 0.297, 0.987, 52), ('B', 5): (0.759, 0.141, 0.087, 231)}
PUB2 = {('A', 1): (-0.059, 0.042, 0.166), ('A', 2): (0.017, 0.044, 0.699), ('A', 3): (0.031, 0.021, 0.154),
        ('A', 4): (-0.009, 0.025, 0.729), ('A', 5): (0.075, 0.044, 0.087),
        ('B', 1): (-0.003, 0.044, 0.941), ('B', 2): (0.075, 0.044, 0.094), ('B', 3): (-0.001, 0.027, 0.974),
        ('B', 4): (0.039, 0.027, 0.141), ('B', 5): (0.092, 0.044, 0.038)}

with Run(__file__, data=list(ACCG.values()), seed=None, root=RESULTS) as run:
    out = {}
    for wave, f in ACCG.items():
        d = pd.read_csv(f)
        for study, order in (('A', 1), ('B', 0)):
            s = d[d.directsfirst == order]
            for k in range(1, 6):
                x = s[[f'list{k}treat', f'list{k}N', f'direct{k}']].dropna()
                a = x[x[f'direct{k}'] == 1]
                b, se, p = aronow_test1(a.loc[a[f'list{k}treat'] == 1, f'list{k}N'], a.loc[a[f'list{k}treat'] == 0, f'list{k}N'])
                t = x[f'list{k}treat']; D = x[f'direct{k}']
                d2 = D[t == 1].mean() - D[t == 0].mean()
                se2 = math.sqrt(D[t == 1].var(ddof=1) / (t == 1).sum() + D[t == 0].var(ddof=1) / (t == 0).sum())
                p2 = 2 * (1 - Phi(abs(d2) / se2))
                out[f'{wave}|{study}|{k}'] = dict(test1=[round(b, 3), round(se, 3), round(p, 3), len(a)], pub1=PUB1[(study, k)],
                                                  test2=[round(d2, 3), round(se2, 3), round(p2, 3), len(x)], pub2=PUB2[(study, k)])
    # match score per wave
    summ = {}
    for wave in ACCG:
        m1 = sum(all(abs(out[f'{wave}|{s}|{k}']['test1'][i] - PUB1[(s, k)][i]) <= 0.0025 for i in range(3)) for s in 'AB' for k in range(1, 6))
        m2 = sum(all(abs(out[f'{wave}|{s}|{k}']['test2'][i] - PUB2[(s, k)][i]) <= 0.0025 for i in range(3)) for s in 'AB' for k in range(1, 6))
        summ[wave] = dict(test1_match_of_10=m1, test2_match_of_10=m2)
    run.save('reproduction.json', dict(rows=out, summary=summ))
    print(summ)
    for kk, v in out.items():
        if kk.startswith('replication'):
            print(kk, v)
