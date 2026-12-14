"""c1-SPILL on ACCG (both waves, pandas from seed/data; not in listdata): exact within-stratum permutation tests of
no spillover into each list j from the other four (max-|z| over senders), Holm over 10 (5 lists x 2 waves) per
statistic; plus the double-difference joint-prevalence estimate of the two sensitive items (lists 3, 4) with its
analytic SE, and the detectability ratio sd(Y_j Y_k) / (mean(Y_k) sd(Y_j)) for every ordered pair."""
import math
import numpy as np, pandas as pd
from common import *
from runstamp import Run
from c1spill import spill_test_maxk, _contrasts, dd_joint
from c1lib import holm

seed = 99
B = 4999
with Run(__file__, data=list(ACCG.values()), seed=seed, root=RESULTS) as run:
    rng = np.random.default_rng(seed)
    rows, pairs = [], []
    for wave, f in ACCG.items():
        d = pd.read_csv(f)
        tcols = [f'list{k}treat' for k in range(1, 6)]
        for j in range(1, 6):
            x = d[tcols + [f'list{j}N']].dropna()
            Yj = x[f'list{j}N'].to_numpy(float); T = x[tcols].to_numpy(np.int8)
            Tj = T[:, j - 1]; others = [k for k in range(1, 6) if k != j]
            To = T[:, [k - 1 for k in others]]
            p, obs = spill_test_maxk(Yj, Tj, To, B, rng)
            rows.append(dict(wave=wave, j=j, item=ITEMS[j], n=len(Yj), p_add=p['add'], p_int=p['int'], p_pool=p['pool'],
                             max_abs_z_add=round(max(abs(float(o['add'][0])) for o in obs), 3),
                             max_abs_z_int=round(max(abs(float(o['int'][0])) for o in obs), 3),
                             max_abs_z_pool=round(max(abs(float(o['pool'][0])) for o in obs), 3)))
            for c, k in enumerate(others):
                pairs.append(dict(wave=wave, receiver=j, sender=k, z_add=round(float(obs[c]['add'][0]), 3),
                                  z_int=round(float(obs[c]['int'][0]), 3), raw_int=round(float(obs[c]['raw_int'][0]), 4),
                                  z_pool=round(float(obs[c]['pool'][0]), 3)))
        # detectability ratio and DD for each ordered pair (receiver j, other list k)
        for j in range(1, 6):
            for k in range(1, 6):
                if k == j:
                    continue
                x = d[[f'list{j}treat', f'list{k}treat', f'list{j}N', f'list{k}N']].dropna()
                Yj, Yk = x[f'list{j}N'].to_numpy(float), x[f'list{k}N'].to_numpy(float)
                Tj, Tk = x[f'list{j}treat'].to_numpy(int), x[f'list{k}treat'].to_numpy(int)
                # ratio of the interaction test's noncentrality to DD's bias in SD units (spillover independent of list k)
                c00 = (Tj == 0) & (Tk == 0)
                ratio = float(np.std(Yj * Yk) / (Yk[Tk == 1].mean() * np.std(Yj[c00])))
                dd = dd_joint(Yj, Yk, Tj, Tk)
                se = math.sqrt(sum(np.var((Yj * Yk)[(Tj == a) & (Tk == b)], ddof=1) / ((Tj == a) & (Tk == b)).sum() for a in (0, 1) for b in (0, 1)))
                for prow in pairs:
                    if prow['wave'] == wave and prow['receiver'] == j and prow['sender'] == k:
                        prow.update(ratio=round(ratio, 3), dd_joint=round(dd, 4), dd_se=round(se, 4))
    df = pd.DataFrame(rows)
    for s in ('add', 'int', 'pool'):
        df[f'p_{s}_holm10'] = np.round(holm(df[f'p_{s}'].to_numpy()), 4)
    pf = pd.DataFrame(pairs)
    summ = {s: dict(nominal=int((df[f'p_{s}'] < .05).sum()), holm10=int((df[f'p_{s}_holm10'] < .05).sum())) for s in ('add', 'int', 'pool')}
    summ['ratio_range'] = [float(pf.ratio.min()), float(pf.ratio.max())]
    summ['dd_se_range'] = [float(pf.dd_se.min()), float(pf.dd_se.max())]
    run.save('real_spill.json', dict(per_receiver=df.to_dict('records'), pairs=pf.to_dict('records'), summary=summ, B=B))
    pd.set_option('display.width', 250)
    print(df.to_string()); print(pf[pf.receiver.isin([3, 4]) & pf.sender.isin([3, 4])].to_string()); print(summ, run.stamp)
