"""Lemma check on the field: for each of the 31 datasets (listdata.datasets(), raw coordinates as fielded), the two
families of no-design-effect inequalities, read directionally under no liars and no false confessions:
  down family F1(v) <= F0(v): a violation proves some control counts moved DOWN (lower bound F1(v)-F0(v));
  up family   F0(v) <= F1(v+1): a violation proves some moved UP (lower bound F0(v)-F1(v+1)).
Each family: one-sided exact Fisher per v, Bonferroni over J; Holm over all 62 family tests."""
import numpy as np
from common import *
from runstamp import Run
import listdata
from c1lib import fisher_greater, holm

with Run(__file__, data=[listdata.LISTS_PATH, listdata.META_PATH], seed=None, root=RESULTS) as run:
    rows = []
    for key in listdata.datasets():
        d = listdata.load(key, coordinate='raw')
        J, n0, n1 = d['J'], np.array(d['n0']), np.array(d['n1'])
        N0, N1 = n0.sum(), n1.sum()
        if N0 == 0 or N1 == 0:
            continue
        C0, C1 = np.cumsum(n0), np.cumsum(n1)
        pd_, pu_ = [], []
        for v in range(J):
            pd_.append(fisher_greater(int(C1[v]), int(N1), int(C0[v]), int(N0)))
            pu_.append(fisher_greater(int(C0[v]), int(N0), int(C1[v + 1]), int(N1)))
        F0, F1 = C0 / N0, C1 / N1
        rows.append(dict(key=key, J=J, n=int(N0 + N1), affirmative=d['affirmative'],
                         p_down=min(1, J * min(pd_)), p_up=min(1, J * min(pu_)),
                         down_lb_plugin=float(max(0, (F1[:J] - F0[:J]).max())),
                         up_lb_plugin=float(max(0, (F0[:J] - F1[1:J + 1]).max()))))
    allp = np.array([r['p_down'] for r in rows] + [r['p_up'] for r in rows])
    adj = holm(allp); m = len(rows)
    for i, r in enumerate(rows):
        r['p_down_holm62'] = float(adj[i]); r['p_up_holm62'] = float(adj[m + i])
    summ = dict(n_datasets=m, down_nominal=sum(r['p_down'] < .05 for r in rows), up_nominal=sum(r['p_up'] < .05 for r in rows),
                down_holm=sum(r['p_down_holm62'] < .05 for r in rows), up_holm=sum(r['p_up_holm62'] < .05 for r in rows),
                up_plugin_positive=sum(r['up_lb_plugin'] > 0 for r in rows), down_plugin_positive=sum(r['down_lb_plugin'] > 0 for r in rows))
    run.save('field_direction.json', dict(rows=rows, summary=summ))
    for r in rows:
        if r['p_down'] < .2 or r['p_up'] < .2 or r['up_lb_plugin'] > 0:
            print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
    print(summ, run.stamp)
