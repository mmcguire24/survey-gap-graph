"""r1 independent check of c1-DIR: closed-form thresholds (no grid), J=2 example, coding symmetry, and
detectability by mover type. Holds no liars and no false confessions (design effect relaxed alone)."""
import os, sys, json
import numpy as np
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(W, 'sandbox/fields/list_experiments/pipeline')); sys.path.insert(0, os.path.join(W, 'sandbox/bounds'))
import listdata
from runstamp import Run

def thr(p0, pi, kind):
    J = len(p0) - 1; ts = []
    for v in range(J):
        if kind == 'up':   # delta*pi*p0[v] > (1-pi)*p1(v+1) with p1(v+1)=p0[v+1](1-delta)+delta p0[v] (v+1<J) else p0[J]+delta p0[J-1]
            a, b = pi * p0[v], (1 - pi) * p0[v + 1]
            if v + 1 < J:  # delta(a + b) > b  ->  wait: delta p0v - (1-pi)(p0[v+1](1-d) + d p0v) >0 -> d(p0v pi + b) > b
                t = b / (a + b) if a > 0 else np.inf
            else:
                t = b / a if a > 0 else np.inf
        else:              # delta*p0[v+1](1-pi) > pi*p1(v), p1(v)=p0[v](1-d)+d p0[v+1] (v>=1) ; p0[0]+d p0[1] (v=0)
            a, b = (1 - pi) * p0[v + 1], pi * p0[v]
            if v >= 1:
                t = b / (a + b) if a > 0 else np.inf   # d(p0[v+1](1-pi)+pi p0v) > pi p0v ... careful below
            else:
                t = b / a if a > 0 else np.inf
        ts.append(t)
    t = min(ts)
    return float(t) if t <= 1 else None

def fams(p0, pi, d, kind):
    J = len(p0) - 1; p1 = p0.copy()
    if kind == 'up': m = p0[:J] * d; p1[:J] -= m; p1[1:] += m
    else: m = p0[1:] * d; p1[1:] -= m; p1[:J] += m
    f1 = np.zeros(J + 2); f1[:J + 1] += p1 * (1 - pi); f1[1:] += p1 * pi
    F0 = np.cumsum(np.append(p0, 0)); F1 = np.cumsum(f1)
    return max(F1[v] - F0[v] for v in range(J)), max(F0[v] - F1[v + 1] for v in range(J))

with Run(__file__, data=[listdata.LISTS_PATH, listdata.META_PATH], root=os.path.join(W, 'dir/results')) as run:
    out = {}
    # field thresholds, raw and engine coordinates
    rows = []
    for k in listdata.datasets():
        for coord in ('raw', 'engine'):
            if coord == 'raw':
                d = listdata.load(k, 'raw'); n0 = np.array(d['n0'], float); n1 = np.array(d['n1'], float); J = d['J']; aff = d['affirmative']
            else:
                e = listdata.load(k, 'engine'); n0 = np.asarray(e.q0, float); n1 = np.asarray(e.q1, float); J = e.J; aff = None
            p0 = n0 / n0.sum(); q1 = n1 / n1.sum()
            pi = float(np.clip((np.arange(J + 2) * q1).sum() - (np.arange(J + 1) * p0).sum(), 0.005, 0.995))
            tu, td = thr(p0, pi, 'up'), thr(p0, pi, 'down')
            # verify thresholds against direct evaluation just above / below
            chk = []
            for t, kind, idx in ((tu, 'up', 1), (td, 'down', 0)):
                if t is not None:
                    chk.append(fams(p0, pi, min(1, t + 1e-6), kind)[idx] > 0 and fams(p0, pi, max(0, t - 1e-6), kind)[idx] <= 1e-12)
            rows.append(dict(key=k, coord=coord, affirmative=aff, pi=pi, d_up=tu, d_down=td, thr_ok=all(chk)))
    import pandas as pd
    df = pd.DataFrame(rows)
    for c in ('raw', 'engine'):
        s = df[df.coord == c]; b = s.dropna(subset=['d_up', 'd_down'])
        out[c] = dict(n=len(s), median_up=float(s.d_up.median()), median_down=float(s.d_down.median()),
                      up_none=int(s.d_up.isna().sum()), down_none=int(s.d_down.isna().sum()),
                      up_harder=int((b.d_up > b.d_down).sum()), n_both=len(b), thr_ok_all=bool(s.thr_ok.all()))
    # J=2 example
    p0 = np.array([0, 1.0, 0]); out['example_up_violation'] = 1.0 - 0.9  # F0(1)-F1(2) with V1 law {2:.9,3:.1}
    # mover-type detectability: one-step moves confined to one type, X indep, J=4 binomial(.45), pi=.2, share 0.5 of that type
    from math import comb
    J = 4; p0 = np.array([comb(J, w) * .45 ** w * .55 ** (J - w) for w in range(J + 1)]); pi = 0.2
    def law(move_type, direction, s):
        pw = np.zeros((J + 1, 2)); pw[:, 0] = p0 * (1 - pi); pw[:, 1] = p0 * pi
        col = 0 if move_type == 'nonholder' else 1; c = pw[:, col].copy(); n = c.copy()
        if direction == 'up': m = c[:J] * s; n[:J] -= m; n[1:] += m
        else: m = c[1:] * s; n[1:] -= m; n[:J] += m
        pw[:, col] = n
        f1 = np.zeros(J + 2); f1[:J + 1] += pw[:, 0]; f1[1:] += pw[:, 1]
        F0 = np.cumsum(np.append(p0, 0)); F1 = np.cumsum(f1)
        return dict(down=float(max(F1[v] - F0[v] for v in range(J))), up=float(max(F0[v] - F1[v + 1] for v in range(J))))
    out['mover_type'] = {f'{t}_{dr}': law(t, dr, 1.0) for t in ('nonholder', 'holder') for dr in ('up', 'down')}
    run.save('dir_check.json', dict(summary=out, rows=rows))
    print(json.dumps(out, indent=1)); print(run.stamp)
