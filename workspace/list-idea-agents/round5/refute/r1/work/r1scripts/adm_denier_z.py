"""r1: attainable alternative to c1's denier-stratum test: Bonferroni over the 2J inequalities with one-sided
pooled-variance two-proportion z tests (instead of exact Fisher). Same DGP as adm_check.py (plan text)."""
import os, sys, json, math
import numpy as np
from scipy import stats
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(W, 'sandbox/fields/list_experiments/pipeline')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from runstamp import Run
J = 4; PT = dict(adm=.55, wh=.45, non=.35)
def gen(n, pD, de, dl, rng):
    D = rng.random(n) < pD; X = D | (rng.random(n) < .2)
    p = np.where(D, PT['adm'], np.where(X, PT['wh'], PT['non'])); W0 = rng.binomial(J, p); W1 = W0.copy(); u = rng.random(n)
    if de == 'defl_D0': W1 = np.where(~D & (W0 >= 1) & (u < dl), W0 - 1, W0)
    if de == 'defl_all': W1 = np.where((W0 >= 1) & (u < dl), W0 - 1, W0)
    T = rng.random(n) < .5
    return np.where(T, W1 + X, W0), T, D
def zp(x1, n1, x0, n0):  # H1: x1/n1 > x0/n0
    p = (x1 + x0) / (n1 + n0); se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n0))
    return 1 - stats.norm.cdf((x1 / n1 - x0 / n0) / se) if se > 0 else 1.0
def test(v1, v0):
    ps = []
    for v in range(J):
        ps.append(zp((v1 <= v).sum(), len(v1), (v0 <= v).sum(), len(v0)))
        ps.append(zp((v0 <= v).sum(), len(v0), (v1 <= v + 1).sum(), len(v1)))
    return min(1, 2 * J * min(ps))
with Run(__file__, data=[], seed=4, root=os.path.join(W, 'adm/results')) as run:
    rng = np.random.default_rng(4); out = []
    for n in (500, 1000):
        for pD in (.1, .5):
            for de, dl in (('none', 0), ('defl_D0', .2), ('defl_all', .2)):
                R = 1000; r = 0
                for _ in range(R):
                    V, T, D = gen(n, pD, de, dl, rng); r += test(V[T & ~D], V[~T & ~D]) <= .05
                out.append(dict(n=n, pD=pD, de=de, delta=dl, power_z_bonf=r / R))
    run.save('adm_denier_z.json', out); print(out); print(run.stamp)
