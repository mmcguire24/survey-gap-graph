"""(e3) coverage of the widened breakdown LCB b(0.10) and the widened [L, U](eps_min + 0.02) under DGPs outside
a2's calibrated set: J = 1 and J = 3 with rare cells, unbalanced arms, claims near the boundary. NoLiars, NoFC,
DesignEffectTV only (no liar relaxation anywhere)."""
import sys, os, json, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
from t_cov import no_de
C = 0.10; INF = 9.0
bd = lambda x: INF if x is None else x

def job(args):
    name, q0, q1, N0, N1, R, seed = args
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    g, _ = infer.reduced(q0, 1, q1, 1); J = len(q0) - 1
    l, u, dim = g[:J], g[J:2 * J], g[2 * J]
    em = infer.eps_min_greedy(l, u); eps = em + 0.02
    b_true = bd(infer.band_lp(l, u, dim, "pv", c=C))
    Lt, Ut = infer.band_lp(l, u, dim, "pi_min", eps=eps), infer.band_lp(l, u, dim, "pi_max", eps=eps)
    rng = np.random.default_rng(seed); cb = cs = 0; over = 0
    for r in range(R):
        b0 = rng.multinomial(N0, q0); b1 = rng.multinomial(N1, q1)
        wb = bd(infer.widen(b0, b1, "breakdown", c=C, rng=rng)); cb += wb <= b_true + 1e-9
        over += bd(infer.plug_reduced(b0, b1, "breakdown", c=C)) > b_true + 1e-9
        w = infer.widen(b0, b1, "bounds", eps=eps, rng=rng)
        cs += (w is not None) and w[0] <= Lt + 1e-9 and w[1] >= Ut - 1e-9
    return dict(name=name, n0=N0, n1=N1, eps_min=em, b_true=b_true, L=Lt, U=Ut, dim=dim, R=R,
                cov_b=cb / R, cov_set=cs / R, plugin_over=over / R)

if __name__ == "__main__":
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    jobs = []; s = 700
    for (n0, n1) in ((1000, 100), (100, 1000), (300, 300)):
        for a, p in ((0.1, [0.0, 1.0]), (0.15, [0.0, 1.0]), (0.5, [0.1, 0.1]), (0.5, [0.05, 0.15])):
            q0 = np.array([1 - a, a]); q1 = no_de(q0, p)
            jobs.append((f"J1 a={a} p={p}", q0, q1, n0, n1, R, s)); s += 1
        q0 = np.array([0.05, 0.45, 0.45, 0.05]); q1 = no_de(q0, [0.0, 0.1, 0.1, 1.0])
        jobs.append(("J3 rare ends p=[0,.1,.1,1]", q0, q1, n0, n1, R, s)); s += 1
        q0 = np.array([0.3, 0.3, 0.3, 0.1]); q1 = no_de(q0, [0.12] * 4)
        jobs.append(("J3 flat p=.12 (b at DiM edge)", q0, q1, n0, n1, R, s)); s += 1
    with Pool(4) as pool:
        res = pool.map(job, jobs, chunksize=1)
    for r in res:
        lo = 0.95 - 2 * np.sqrt(.95 * .05 / R)
        print(f'{r["name"]:32s} n0={r["n0"]:5d} n1={r["n1"]:5d} b={r["b_true"]:.3f} cov_b={r["cov_b"]:.3f}{"*" if r["cov_b"] < lo else " "} cov_set={r["cov_set"]:.3f}{"*" if r["cov_set"] < lo else " "} over={r["plugin_over"]:.2f}')
    json.dump(dict(R=R, rows=res), open(os.path.join(HERE, "t_bd.json"), "w"), indent=1)
