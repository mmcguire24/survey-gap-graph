"""Does the NPMLE's bias at the boundary shrink with n? Point estimates only, truths as in coverage_sim.py.
Usage: python3 -I large_n.py <out.json> [reps]"""
import sys, os, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ml2x2 import Pair, draw
from coverage_sim import truths


def one(a):
    lab, P, n, seed = a
    pr = Pair(4, 3); rng = np.random.default_rng(seed)
    idx, tA, tB = draw(P, n, rng); T = pr.T
    rA = T[idx, 0] + tA * T[idx, 1]; rB = T[idx, 2] + tB * T[idx, 3]
    cnt = pr.counts(tA, tB, rA, rB)
    _, x0 = pr.free(cnt); x = pr.em(cnt, x0=x0, iters=5000, tol=1e-11)
    return dict(truth=lab, n=n, est=pr.summ(x))


if __name__ == '__main__':
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    pr = Pair(4, 3); tr = truths(pr)
    jobs = [(lab, tr[lab], n, 7_000_000 + 1000 * i + r) for i, (lab, n) in
            enumerate([(l, n) for l in ('T0_indep', 'T1_main') for n in (1014, 4056, 16224, 64896)]) for r in range(reps)]
    with Pool(4) as p:
        res = p.map(one, jobs, chunksize=4)
    out = {}
    for lab in ('T0_indep', 'T1_main'):
        t = pr.summ(tr[lab])
        for n in (1014, 4056, 16224, 64896):
            rr = [o['est'] for o in res if o['truth'] == lab and o['n'] == n]
            out[f'{lab}_n{n}'] = {k: dict(true=t[k], bias=float(np.mean([e[k] for e in rr]) - t[k]),
                                          sd=float(np.std([e[k] for e in rr], ddof=1))) for k in t}
    json.dump(dict(reps=reps, summary=out), open(sys.argv[1], 'w'), indent=1)
    for k, v in out.items():
        print(k, {m: (round(v[m]['bias'], 4), round(v[m]['sd'], 4)) for m in v})
