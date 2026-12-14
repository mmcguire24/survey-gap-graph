"""(e2) Does B = 60 in a2/sim_breakdown.py's bootstrap-percentile comparator for b(0.10) depress its coverage?
Paired: per sample, the 5% percentile LCB from B = 400 draws, and the average coverage of the B = 60 rule over 200
random 60-subsets of those draws. DGM N at own n, the cells a2 lists between 0.89 and 0.93."""
import sys, os, json, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
from sim_epsmin import pops
C = 0.10; INF = 9.0
bd = lambda x: INF if x is None else x

def job(args):
    key, R, BB, seed = args
    N0, N1, P = pops(key); q0, q1 = P["N"]
    g, _ = infer.reduced(q0, 1, q1, 1); J = len(q0) - 1
    b_true = bd(infer.band_lp(g[:J], g[J:2 * J], g[2 * J], "pv", c=C))
    rng = np.random.default_rng(seed)
    c400, c60 = [], []
    for r in range(R):
        b0 = rng.multinomial(N0, q0); b1 = rng.multinomial(N1, q1); h0, h1 = b0 / N0, b1 / N1
        bb = np.array([bd(infer.plug_reduced(rng.multinomial(N0, h0), rng.multinomial(N1, h1), "breakdown", c=C)) for _ in range(BB)])
        c400.append(float(np.quantile(bb, 0.05) <= b_true + 1e-9))
        c60.append(float(np.mean([np.quantile(rng.choice(bb, 60, replace=False), 0.05) <= b_true + 1e-9 for _ in range(200)])))
    c400, c60 = np.array(c400), np.array(c60)
    d = c400 - c60
    return dict(key=key, b_true=b_true, R=R, cov_B400=float(c400.mean()), cov_B60=float(c60.mean()),
                diff=float(d.mean()), diff_se=float(d.std(ddof=1) / np.sqrt(R)))

if __name__ == "__main__":
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    keys = ["FGMR16_1", "FGMR16_2", "IPG15", "CRAN_mexico", "CRAN_mis", "HM09", "Coppock17", "ACCG15_5"]
    with Pool(4) as pool:
        res = pool.map(job, [(k, R, 400, 31 + i) for i, k in enumerate(keys)], chunksize=1)
    for r in res: print(r)
    json.dump(res, open(os.path.join(HERE, "t_bootB.json"), "w"), indent=1)
