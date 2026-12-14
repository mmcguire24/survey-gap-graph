"""(b4) Power of 'LCB > 0' (widen) vs the field's Blair-Imai Bonferroni test on a2's F2/F5 DGMs at own n,
and size on N. R reduced to 300 per cell (a2 used 1000)."""
import sys, os, json, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
from sim_epsmin import pops
from t_placebo import bi_bonf

def job(args):
    key, dgm, R, seed = args
    N0, N1, P = pops(key); q0, q1 = P[dgm]
    rng = np.random.default_rng(seed); w = b = 0
    for r in range(R):
        b0 = rng.multinomial(N0, q0); b1 = rng.multinomial(N1, q1)
        w += infer.widen(b0, b1, "eps_min", rng=rng) > 1e-9; b += bi_bonf(b0, b1)
    return dict(key=key, dgm=dgm, R=R, truth=infer.eps_min_fast(q0, q1), widen_rej=w / R, bi_rej=b / R)

if __name__ == "__main__":
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    jobs = [(k, g, R, 50 + i) for i, (k, g) in enumerate((k, g) for k in D.datasets() for g in ("N", "F2", "F5"))]
    with Pool(4) as pool:
        res = pool.map(job, jobs, chunksize=1)
    S = {}
    for g in ("N", "F2", "F5"):
        rr = [r for r in res if r["dgm"] == g]
        S[g] = dict(widen=float(np.mean([r["widen_rej"] for r in rr])), bi_bonf=float(np.mean([r["bi_rej"] for r in rr])),
                    widen_max=float(np.max([r["widen_rej"] for r in rr])), bi_max=float(np.max([r["bi_rej"] for r in rr])),
                    truth_mean=float(np.mean([r["truth"] for r in rr])))
    print(json.dumps(S, indent=1))
    json.dump(dict(R=R, summary=S, rows=res), open(os.path.join(HERE, "t_power.json"), "w"), indent=1)
