"""r1 known-answer tests: Blair-Imai type_ranges vs closed form; RIS16 coding; Li 2019 hand formula."""
import os, sys, json
import numpy as np
W = '/mnt/project-files/list-idea-agents/round5/refute/r3/work'
R5='/mnt/project-files/list-idea-agents/round5'
PIPE = os.path.join(R5, 'sandbox/fields/list_experiments/pipeline')
sys.path.insert(0, PIPE); sys.path.insert(0, os.path.join(R5, 'sandbox/bounds'))
import listdata, listlp as L
from runstamp import Run

with Run(__file__, data=[listdata.LISTS_PATH, listdata.META_PATH], root=os.path.join(W, 'kat/results')) as run:
    out = {}
    keys = listdata.datasets()
    # 1 Blair-Imai
    bi = []
    for k in keys:
        d = listdata.load(k, 'engine')
        cf = L.blair_imai_shares(d)
        tr = L.type_ranges(d, L.blair_imai())
        if tr is None:
            bi.append(dict(key=k, feasible=False, min_closed_form=float(min(cf.values()))))
            continue
        err = max(max(abs(tr[c][0] - cf[c]), abs(tr[c][1] - cf[c])) for c in cf)
        bi.append(dict(key=k, feasible=True, maxerr=float(err)))
    out['blair_imai'] = dict(rows=bi, n=len(keys),
                            pass_=all((r['feasible'] and r['maxerr'] < 1e-7) or (not r['feasible'] and r['min_closed_form'] < 0) for r in bi))
    # 2 coding
    a = listdata.load('RIS16', 'raw'); b = listdata.load('RIS16_yes', 'raw')
    def dim(r):
        n0 = np.array(r['n0'], float); n1 = np.array(r['n1'], float)
        return float((n1 * np.arange(len(n1))).sum() / n1.sum() - (n0 * np.arange(len(n0))).sum() / n0.sum())
    def dime(d):
        q0 = np.asarray(d.q0); q1 = np.asarray(d.q1)
        return float((q1 * np.arange(len(q1))).sum() - (q0 * np.arange(len(q0))).sum())
    e = listdata.load('RIS16', 'engine')
    J = a['J']; n0 = np.array(a['n0'], float); n1 = np.array(a['n1'], float)
    hand0 = n0[::-1] / n0.sum(); hand1 = n1[::-1] / n1.sum()
    eng0 = np.asarray(e.q0); eng1 = np.asarray(e.q1)
    out['coding'] = dict(RIS16_affirmative=a.get('affirmative'), RIS16_yes_affirmative=b.get('affirmative'),
                         dim_RIS16=dime(listdata.load('RIS16','engine')), dim_RIS16_yes=dime(listdata.load('RIS16_yes','engine')), raw_dim_equal=abs(dim(a)-dim(b))<1e-12, sum=dime(listdata.load('RIS16','engine')) + dime(listdata.load('RIS16_yes','engine')),
                         engine_vs_hand_mirror_maxerr=float(max(abs(hand0 - eng0).max(), abs(hand1 - eng1).max())))
    out['coding']['pass_'] = abs(out['coding']['sum'] - 1) < 1e-9 and out['coding']['engine_vs_hand_mirror_maxerr'] < 1e-12
    # 3 Li 2019 by hand: h(y) = F0(y) - F1(y); lambda = 1 - q1(J+1)/q0(J); upper = sum h + sum min(h lam/(1-lam), q0 - h)
    li = []
    for k in keys:
        d = listdata.load(k, 'engine')
        q0 = np.asarray(d.q0); q1 = np.asarray(d.q1); J = d.J
        h = np.cumsum(q0) - np.cumsum(q1)[:J + 1]
        if (h < -1e-12).any() or (q0 - h < -1e-12).any():
            li.append(dict(key=k, feasible_hand=False)); continue
        lam = 1 - q1[J + 1] / q0[J]
        up = h.sum() + (np.minimum(h * lam / (1 - lam), q0 - h).sum() if lam < 1 else (q0 - h).sum())
        r, lamlp = L.li2019(d)
        li.append(dict(key=k, feasible_hand=True, lam_hand=float(lam), lam_lp=lamlp, lo_hand=float(h.sum()), up_hand=float(up),
                       lo_lp=r.lower, up_lp=r.upper))
    ok = all((not r['feasible_hand']) or (abs(r['lam_hand'] - r['lam_lp']) < 1e-6 and abs(r['up_hand'] - r['up_lp']) < 1e-6 and abs(r['lo_hand'] - r['lo_lp']) < 1e-6) for r in li)
    out['li2019'] = dict(rows=li, pass_=ok)
    run.save('kat.json', out)
    print(json.dumps({k: v.get('pass_') for k, v in out.items()}), out['coding'])
    print([r for r in li if r['feasible_hand']][:3])
    print(sum(r['feasible_hand'] for r in li), sum(r['feasible'] for r in bi))
