"""A2-2 simulation: plug-in vs inference for breakdown b(0.10) and robust bounds [L, U](eps_min + 0.02)."""
import sys, os, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer, runstamp
from sim_epsmin import pops

R = int(sys.argv[1]) if len(sys.argv) > 1 else 300
B = 60
C = 0.10
SEED = 20261214
INF = 9.0


def bd(x):
    return INF if x is None else x


def job(args):
    key, dgm, mult, seed = args
    N0, N1, P = pops(key)
    q0, q1 = P[dgm]
    N0, N1 = N0 * mult, N1 * mult
    n0r, n1r = engine_counts(key)
    a, b, p = bi_null(n0r / n0r.sum(), n1r / n1r.sum())
    e_floor = {"N": 0.0, "F2": 0.02, "F5": 0.05}[dgm]
    pi_true = (1 - e_floor) * float(p @ a)          # floor share are non-holders (NoLiars holds)
    de_true = e_floor * float(1 - a[0])              # their y1 = 0 != y0 unless y0 = 0
    g, _ = infer.reduced(q0, 1, q1, 1)
    J = len(q0) - 1
    l, u, dim = g[:J], g[J:2 * J], g[2 * J]
    em = infer.eps_min_greedy(l, u)
    eps = em + 0.02
    b_true = bd(infer.band_lp(l, u, dim, "pv", c=C))
    Lt, Ut = infer.band_lp(l, u, dim, "pi_min", eps=eps), infer.band_lp(l, u, dim, "pi_max", eps=eps)
    rng = np.random.default_rng(seed)
    do_boot = mult == 1
    rows = []
    for r in range(R):
        b0 = rng.multinomial(N0, q0); b1 = rng.multinomial(N1, q1)
        pb = bd(infer.plug_reduced(b0, b1, "breakdown", c=C))
        pbn = infer.plug_reduced(b0, b1, "bounds", eps=eps)
        wb = bd(infer.widen(b0, b1, "breakdown", c=C, rng=rng))
        wbn = infer.widen(b0, b1, "bounds", eps=eps, rng=rng)
        row = dict(pb=pb, pL=np.nan if pbn is None else pbn[0], pU=np.nan if pbn is None else pbn[1],
                   wb=wb, wL=np.nan if wbn is None else wbn[0], wU=np.nan if wbn is None else wbn[1])
        if do_boot:
            h0, h1 = b0 / N0, b1 / N1
            bb, bL, bU = [], [], []
            for _ in range(B):
                c0 = rng.multinomial(N0, h0); c1 = rng.multinomial(N1, h1)
                bb.append(bd(infer.plug_reduced(c0, c1, "breakdown", c=C)))
                x = infer.plug_reduced(c0, c1, "bounds", eps=eps)
                if x is not None:
                    bL.append(x[0]); bU.append(x[1])
            bb = np.array(bb); fin = bb[bb < INF]
            row["bootb"] = float(np.quantile(bb, 0.05))
            sdb = float(fin.std()) if len(fin) > 2 else 0.0
            row["imb"] = pb - 1.645 * sdb if pb < INF else (INF if len(fin) < 0.05 * B else float(np.quantile(bb, .05)))
            if len(bL) > 2 and pbn is not None:
                row["bootL"], row["bootU"] = float(np.quantile(bL, .025)), float(np.quantile(bU, .975))
                row["imL"], row["imU"] = pbn[0] - 1.645 * float(np.std(bL)), pbn[1] + 1.645 * float(np.std(bU))
            else:
                row["bootL"] = row["bootU"] = row["imL"] = row["imU"] = np.nan
            row["boot_empty"] = 1 - len(bL) / B
        rows.append(row)

    def col(k):
        return np.array([rw.get(k, np.nan) for rw in rows], float)

    def rate(x):
        x = x[~np.isnan(x)]
        if len(x) == 0:
            return (None, None, 0)
        p_ = float(x.mean()); return (p_, float(np.sqrt(p_ * (1 - p_) / len(x))), int(len(x)))

    out = dict(key=key, dgm=dgm, mult=mult, n0=N0, n1=N1, eps_min=em, eps=eps, de_true=de_true, b_true=b_true, L=Lt, U=Ut,
               pi=pi_true, R=R)
    # breakdown: coverage of an LCB = P(LCB <= b); overstatement = P(b-hat > b)
    for m in ("pb", "wb", "bootb", "imb"):
        x = col(m)
        if np.all(np.isnan(x)):
            continue
        out[m + "_cov"] = rate((x <= b_true + 1e-9).astype(float))
        out[m + "_over"] = rate((x > b_true + 1e-9).astype(float))
        fin = x[(x < INF) & ~np.isnan(x)]
        out[m + "_mean_finite"] = float(fin.mean()) if len(fin) else None
        out[m + "_inf_rate"] = float(np.mean(x >= INF))
    # bounds: identified-set coverage, pi coverage, empty rate, width
    for m in ("p", "w", "boot", "im"):
        lo, hi = col(m + "L"), col(m + "U")
        if np.all(np.isnan(lo)) and m in ("boot", "im"):
            continue
        empty = np.isnan(lo)
        set_cov = np.where(empty, 0.0, ((lo <= Lt + 1e-9) & (hi >= Ut - 1e-9)).astype(float))
        pi_cov = np.where(empty, 0.0, ((lo <= pi_true + 1e-9) & (hi >= pi_true - 1e-9)).astype(float))
        out[m + "_setcov"] = rate(set_cov)
        out[m + "_picov"] = rate(pi_cov) if de_true <= eps + 1e-12 else (None, None, 0)
        out[m + "_empty"] = float(empty.mean())
        out[m + "_width"] = float(np.nanmean(hi - lo)) if (~empty).any() else None
    return out


if __name__ == "__main__":
    jobs, i = [], 0
    for k in D.datasets():
        for dgm in ("N", "F2", "F5"):
            for mult in (1, 4):
                jobs.append((k, dgm, mult, SEED + i)); i += 1
    with runstamp.Run(__file__, data=[LISTS], seed=SEED, root=RESULTS) as run:
        with Pool(4) as pool:
            res = pool.map(job, jobs, chunksize=1)
        run.save("sim_breakdown.json", dict(R=R, B=B, C=C, jobs=len(jobs), rows=res))
        print(run.stamp)
