"""c1-DIR: what a single list's no-design-effect inequalities say about the DIRECTION of a design effect, holding no
liars and no false confessions (design effect relaxed alone).

Lemma (proof in ideas.json): with V(0) = W(0), V(1) = W(1) + X,
  F1(v) - F0(v)     = [P(W1 <= v) - P(W0 <= v)] - P(W1 = v,   X = 1)   (down family)
  F0(v) - F1(v+1)   = [P(W0 <= v) - P(W1 <= v)] - P(W1 = v+1, X = 0)   (up family)
so a down-family violation proves net downward crossing of v larger than the treated-potential holders at v, and an
up-family violation proves net upward crossing of v larger than the non-holders at v+1. Both directions are
detectable; the two are exchanged by recoding the item (X -> 1 - X).
Checks: (1) the identities on 2000 random latent laws (exact arithmetic in floats); (2) an exact J = 2 example with
an up-family violation; (3) the smallest share delta of respondents moving by one (uniform inflation of those below
J, or uniform deflation of those above 0, X independent of W) that produces a population violation, for a grid and
for the 31 fielded datasets (plug-in: control-arm law for W(0), difference in means for prevalence; raw coordinates)."""
import numpy as np
from common import *
from runstamp import Run
import listdata


def obs_cdfs(pw1x):
    """pw1x: array (J+1, 2) joint law of (W1, X). Returns F1 on 0..J+1."""
    J = pw1x.shape[0] - 1
    f1 = np.zeros(J + 2)
    for w in range(J + 1):
        f1[w] += pw1x[w, 0]; f1[w + 1] += pw1x[w, 1]
    return np.cumsum(f1)


def families(p0, pw1x):
    J = len(p0) - 1
    F0 = np.cumsum(np.append(p0, 0.0)); F1 = obs_cdfs(pw1x)
    down = np.array([F1[v] - F0[v] for v in range(J)]); up = np.array([F0[v] - F1[v + 1] for v in range(J)])
    return down, up


def identities(p0, pw1x):
    J = len(p0) - 1
    P0 = np.cumsum(p0); P1 = np.cumsum(pw1x.sum(1))
    down = np.array([(P1[v] - P0[v]) - pw1x[v, 1] for v in range(J)])
    up = np.array([(P0[v] - P1[v]) - pw1x[v + 1, 0] for v in range(J)])
    return down, up


def shifted(p0, pi, delta, kind):
    J = len(p0) - 1
    p1 = p0.copy()
    if kind == 'up':
        mv = p0[:J] * delta; p1[:J] -= mv; p1[1:] += mv
    else:
        mv = p0[1:] * delta; p1[1:] -= mv; p1[:J] += mv
    return np.stack([p1 * (1 - pi), p1 * pi], 1)   # X independent of W(1)


def delta_star(p0, pi, kind, grid=np.linspace(0, 1, 10001)):
    for d in grid[1:]:
        dn, up = families(p0, shifted(p0, pi, d, kind))
        if (up if kind == 'up' else dn).max() > 1e-12:
            return float(d)
    return None


with Run(__file__, data=[listdata.LISTS_PATH, listdata.META_PATH], seed=11, root=RESULTS) as run:
    rng = np.random.default_rng(11)
    # (1) identities
    err = 0.0
    for _ in range(2000):
        J = int(rng.integers(2, 7)); p0 = rng.dirichlet(np.ones(J + 1)); pw = rng.dirichlet(np.ones(2 * (J + 1))).reshape(J + 1, 2)
        a, b = families(p0, pw), identities(p0, pw)
        err = max(err, np.abs(a[0] - b[0]).max(), np.abs(a[1] - b[1]).max())
    # (2) exact J = 2 example: W(0) = 1 for all; X = 1 for all; share 0.1 move to W(1) = 2
    p0 = np.array([0.0, 1.0, 0.0]); pw = np.array([[0, 0], [0, 0.9], [0, 0.1]])
    dn, up = families(p0, pw)
    ex = dict(p0=p0.tolist(), w1x=pw.tolist(), treated_law_V=np.diff(np.append(0, obs_cdfs(pw))).tolist(),
              down_family=dn.tolist(), up_family=up.tolist())
    # (3a) grid
    grid = []
    from math import comb
    for J in (3, 4, 5):
        for p in (0.3, 0.5, 0.7):
            p0 = np.array([comb(J, w) * p ** w * (1 - p) ** (J - w) for w in range(J + 1)])
            for pi in (0.05, 0.1, 0.2, 0.5, 0.8, 0.95):
                grid.append(dict(J=J, p=p, pi=pi, delta_up=delta_star(p0, pi, 'up'), delta_down=delta_star(p0, pi, 'down')))
    # (3b) field
    field = []
    for key in listdata.datasets():
        d = listdata.load(key, coordinate='raw')
        n0, n1 = np.array(d['n0'], float), np.array(d['n1'], float)
        if n0.sum() == 0 or n1.sum() == 0:
            continue
        p0 = n0 / n0.sum(); J = d['J']
        dim = (np.arange(J + 2) * n1).sum() / n1.sum() - (np.arange(J + 1) * n0).sum() / n0.sum()
        pi = float(np.clip(dim, 0.005, 0.995))
        field.append(dict(key=key, J=J, affirmative=d['affirmative'], prevalence_plugin=round(pi, 4),
                          delta_up=delta_star(p0, pi, 'up'), delta_down=delta_star(p0, pi, 'down')))
    import pandas as pd
    fd = pd.DataFrame(field)
    both = fd.dropna(subset=['delta_up', 'delta_down'])
    summ = dict(identity_max_abs_err=float(err), example_up_violation=float(up.max()), n_datasets=len(fd),
                up_detectable_at_some_delta_le_1=int(fd.delta_up.notna().sum()), down_detectable=int(fd.delta_down.notna().sum()),
                median_delta_up=float(fd.delta_up.median()), median_delta_down=float(fd.delta_down.median()),
                up_harder_than_down=int((both.delta_up > both.delta_down).sum()), n_both=len(both),
                prevalence_above_half_and_up_easier=int(((both.prevalence_plugin > 0.5) & (both.delta_up < both.delta_down)).sum()))
    run.save('direction.json', dict(example=ex, grid=grid, field=field, summary=summ))
    pd.set_option('display.width', 200)
    print(ex); print(pd.DataFrame(grid).to_string()); print(fd.to_string()); print(summ, run.stamp)
