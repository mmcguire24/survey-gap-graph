"""A2-1 simulation: plug-in vs inference for eps_min. Run: python3 sim_epsmin.py [R]"""
import sys, os, json, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer, runstamp

R = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
B = 200
SEED = 20261213


def pops(key):
    n0, n1 = engine_counts(key)
    q0, q1 = n0 / n0.sum(), n1 / n1.sum()
    a, b, p = bi_null(q0, q1)
    out = {"N": (a, b)}
    for e in (0.02, 0.05):
        qf = (1 - e) * b; qf[0] += e
        out[f"F{int(e*100)}"] = (a, qf)
    return int(n0.sum()), int(n1.sum()), out


def job(args):
    key, dgm, mult, seed = args
    N0, N1, P = pops(key)
    q0, q1 = P[dgm]
    N0, N1 = N0 * mult, N1 * mult
    truth = infer.eps_min_fast(q0, q1)
    rng = np.random.default_rng(seed)
    rows = []
    for r in range(R):
        b0 = rng.multinomial(N0, q0); b1 = rng.multinomial(N1, q1)
        h0, h1 = b0 / N0, b1 / N1
        pl = infer.eps_min_fast(h0, h1)
        wid, _ = infer.eps_min_lcb_widen(b0, b1, rng=rng)
        bs = [infer.eps_min_fast(rng.multinomial(N0, h0) / N0, rng.multinomial(N1, h1) / N1) for _ in range(B)]
        bp = float(np.quantile(bs, 0.05))
        pr = infer.project(b0, b1, "eps_min", rng=rng) if r < R // 5 else np.nan   # projection on a fifth
        rows.append((pl, wid, bp, pr))
    A = np.array(rows, float)
    def cov(x):
        x = x[~np.isnan(x)]; p = float(np.mean(x <= truth + 1e-12)); return p, float(np.sqrt(p * (1 - p) / len(x)))
    def rej(x):
        x = x[~np.isnan(x)]; return float(np.mean(x > 1e-9))
    return dict(key=key, dgm=dgm, mult=mult, n0=N0, n1=N1, truth=truth,
                plugin_mean=float(A[:, 0].mean()), plugin_bias=float(A[:, 0].mean() - truth),
                plugin_rmse=float(np.sqrt(((A[:, 0] - truth) ** 2).mean())),
                plugin_gt0=rej(A[:, 0]), plugin_gt02=float(np.mean(A[:, 0] > 0.02)),
                widen_cov=cov(A[:, 1]), widen_rej=rej(A[:, 1]), widen_mean=float(A[:, 1].mean()),
                boot_cov=cov(A[:, 2]), boot_rej=rej(A[:, 2]), boot_mean=float(A[:, 2].mean()),
                proj_cov=cov(A[:, 3]), proj_rej=rej(A[:, 3]), proj_mean=float(np.nanmean(A[:, 3])),
                R=R, R_proj=int((~np.isnan(A[:, 3])).sum()))


if __name__ == "__main__":
    keys = D.datasets()
    jobs = []
    i = 0
    for k in keys:
        for dgm in ("N", "F2", "F5"):
            for mult in (1, 4):
                jobs.append((k, dgm, mult, SEED + i)); i += 1
    with runstamp.Run(__file__, data=[LISTS], seed=SEED, root=RESULTS) as run:
        with Pool(4) as pool:
            res = pool.map(job, jobs, chunksize=1)
        run.save("sim_epsmin.json", dict(R=R, B=B, jobs=len(jobs), rows=res))
        print(run.stamp)
