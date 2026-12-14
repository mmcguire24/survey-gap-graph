"""r1 independent check of c1-ADM. DGP re-implemented from the ADEMP plan text (not the code). Tests: Welch mean
test of Aronow Placebo I (null diff 1) and an asymptotic chi-square homogeneity test of law(V-1|T=1,D=1) vs
law(V|T=0,D=1) (scipy), plus my own permutation chi-square (B=199) on a subset. Oracle power of the denier-stratum
inequalities: exact population violation at the best single v, one-sided z at alpha .05 with no multiplicity.
Holds no liars, no false confessions, no false direct admission, randomization; design effect is the only violation."""
import os, sys, json, math
import numpy as np, pandas as pd
from scipy import stats
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(W, 'sandbox/fields/list_experiments/pipeline'))
from runstamp import Run
J = 4; PT = dict(adm=.55, wh=.45, non=.35)
def gen(n, pD, de, dl, rng):
    D = rng.random(n) < pD; X = D | (rng.random(n) < .2)
    p = np.where(D, PT['adm'], np.where(X, PT['wh'], PT['non'])); W0 = rng.binomial(J, p); W1 = W0.copy(); u = rng.random(n)
    if de == 'spread_D1':
        W1 = np.where(D & (u < dl / 2) & (W0 < J), W0 + 1, np.where(D & (u >= dl / 2) & (u < dl) & (W0 > 0), W0 - 1, W0))
    if de == 'infl': W1 = np.where((W0 < J) & (u < dl), W0 + 1, W0)
    T = rng.random(n) < .5
    return np.where(T, W1 + X, W0), T, D
def chi_p(a, b):
    cats = np.arange(-1, J + 2); t = np.array([[(a == c).sum() for c in cats], [(b == c).sum() for c in cats]]); t = t[:, t.sum(0) > 0]
    return stats.chi2_contingency(t, correction=False)[1]
def perm_p(a, b, rng, B=199):
    x = np.concatenate([a, b]); n1 = len(a); cats = np.unique(x)
    def st(xx):
        t = np.array([[(xx[:n1] == c).sum() for c in cats], [(xx[n1:] == c).sum() for c in cats]], float)
        e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum(); return ((t - e) ** 2 / e).sum()
    o = st(x); return (1 + sum(st(rng.permutation(x)) >= o - 1e-12 for _ in range(B))) / (B + 1)
with Run(__file__, data=[], seed=3, root=os.path.join(W, 'adm/results')) as run:
    rng = np.random.default_rng(3); out = {}
    for de, dl in (('none', 0), ('spread_D1', .4), ('infl', .2)):
        R = 2000 if de == 'none' else 1000; r1 = r2 = r3 = 0; m3 = 0
        for i in range(R):
            V, T, D = gen(1000, .5, de, dl, rng); a = V[T & D] - 1; b = V[~T & D]
            z = (a.mean() - b.mean()) / math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)); r1 += abs(z) > 1.96
            r2 += chi_p(a, b) <= .05
            if i < 300: r3 += perm_p(a, b, rng) <= .05; m3 += 1
        out[f'{de}_{dl}'] = dict(R=R, mean_test=r1 / R, chisq_asym=r2 / R, perm_B199=r3 / m3, perm_R=m3)
    # oracle denier power: exact laws of V among deniers by arm
    from math import comb
    def binp(p): return np.array([comb(J, w) * p ** w * (1 - p) ** (J - w) for w in range(J + 1)])
    orc = []
    for n in (500, 1000):
        for pD in (.1, .5):
            for de, dl in (('defl_D0', .2), ('defl_all', .2), ('infl', .2)):
                nd = n * (1 - pD) / 2   # deniers per arm
                f0 = np.zeros(J + 2); f1 = np.zeros(J + 2)
                for x, wt, p in ((1, .2, PT['wh']), (0, .8, PT['non'])):
                    b0 = binp(p); b1 = b0.copy()
                    if de in ('defl_D0', 'defl_all'): m = b0[1:] * dl; b1[1:] -= m; b1[:J] += m
                    if de == 'infl': m = b0[:J] * dl; b1[:J] -= m; b1[1:] += m
                    f0[:J + 1] += wt * b0; f1[x:x + J + 1] += wt * b1
                F0, F1 = np.cumsum(f0), np.cumsum(f1); best = 0
                for v in range(J):
                    for d_, s_ in ((F1[v] - F0[v], F1[v] * (1 - F1[v]) + F0[v] * (1 - F0[v])), (F0[v] - F1[v + 1], F0[v] * (1 - F0[v]) + F1[v + 1] * (1 - F1[v + 1]))):
                        if d_ > 0: best = max(best, stats.norm.cdf(d_ / math.sqrt(s_ / nd) - 1.645))
                orc.append(dict(n=n, pD=pD, de=de, delta=dl, oracle_single_v_power=round(best, 3)))
    out['denier_oracle'] = orc
    run.save('adm_check.json', out); print(json.dumps(out, indent=1)); print(run.stamp)
