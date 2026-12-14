"""r1: independent p-value for the one ACCG cell that survives Holm in c1-ADM (main wave, directsfirst==1, list 1
nuclear): asymptotic chi-square (scipy) and own Monte Carlo permutation with B = 200000; also the other wave's same cell."""
import os, sys, json
import numpy as np, pandas as pd
from scipy import stats
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(W, 'sandbox/fields/list_experiments/pipeline'))
from runstamp import Run
files = {w: os.path.join(W, f'seed/data/accg15_{w}.csv') for w in ('main', 'replication')}
with Run(__file__, data=list(files.values()), seed=12, root=os.path.join(W, 'adm/results')) as run:
    rng = np.random.default_rng(12); out = {}
    for w, f in files.items():
        d = pd.read_csv(f); s = d[d.directsfirst == 1][['list1treat', 'list1N', 'direct1']].dropna()
        a = s[(s.list1treat == 1) & (s.direct1 == 1)].list1N.to_numpy(int) - 1
        b = s[(s.list1treat == 0) & (s.direct1 == 1)].list1N.to_numpy(int)
        cats = np.unique(np.concatenate([a, b])); t = np.array([[(a == c).sum() for c in cats], [(b == c).sum() for c in cats]])
        chi, pa, _, _ = stats.chi2_contingency(t, correction=False)
        pool = t.sum(0); n1 = t[0].sum(); e1 = n1 * pool / pool.sum(); e0 = (pool.sum() - n1) * pool / pool.sum()
        st = lambda x: (((x - e1) ** 2) / e1).sum(-1) + (((pool - x - e0) ** 2) / e0).sum(-1)
        P = rng.multivariate_hypergeometric(pool, n1, size=200000)
        pp = (1 + (st(P) >= st(t[0]) - 1e-9).sum()) / 200001
        out[w] = dict(cats=cats.tolist(), table=t.tolist(), chi2=float(chi), p_asym=float(pa), p_perm=float(pp), holm20_bound=float(min(1, 20 * pp)))
    run.save('adm_real_check.json', out); print(json.dumps(out, indent=1)); print(run.stamp)
