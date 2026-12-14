"""(b) coverage of the band-widening LCB for eps_min under adversarial DGPs (boundary, sparse cells, eps_min>0)."""
import sys, os, json, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer

def no_de(q0, p):
    """treated = y0 + z, z ~ Bern(p[y0]) : NoDesignEffect, NoLiars, NoFC, eps_min = 0"""
    J = len(q0) - 1; q1 = np.zeros(J + 2)
    for y in range(J + 1):
        q1[y] += q0[y] * (1 - p[y]); q1[y + 1] += q0[y] * p[y]
    return q1

def cell(args):
    name, q0, q1, n0, n1, R, seed = args
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    truth = infer.eps_min_fast(q0, q1)
    rng = np.random.default_rng(seed)
    w95 = []; w90 = []; dk = []
    for r in range(R):
        b0 = rng.multinomial(n0, q0); b1 = rng.multinomial(n1, q1)
        w95.append(infer.widen(b0, b1, "eps_min", rng=rng))
        w90.append(infer.widen(b0, b1, "eps_min", alpha=0.10, rng=rng))
        dk.append(infer.widen_dkw(b0, b1, "eps_min"))
    w95, w90, dk = map(np.array, (w95, w90, dk))
    c95 = float(np.mean(w95 <= truth + 1e-12)); c90 = float(np.mean(w90 <= truth + 1e-12))
    return dict(name=name, n0=n0, n1=n1, J=len(q0) - 1, truth=truth, R=R,
                cov95=c95, mcse95=float(np.sqrt(c95 * (1 - c95) / R)), cov90=c90, mcse90=float(np.sqrt(c90*(1-c90)/R)),
                dkw_cov=float(np.mean(dk <= truth + 1e-12)), mean_lcb95=float(w95.mean()))

if __name__ == "__main__":
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    jobs = []; s = 100
    # 1. placebo-like boundary: every l_y binds (treated = control law, pi = 0)
    for J, q in [(1, [0.5, 0.5]), (1, [0.9, 0.1]), (2, [0.3, 0.4, 0.3]), (3, [0.1, 0.3, 0.4, 0.2]),
                 (4, [0.05, 0.2, 0.4, 0.25, 0.1]), (6, [0.02, 0.08, 0.2, 0.3, 0.2, 0.15, 0.05])]:
        for n in (50, 100, 300, 1000):
            q = np.array(q); jobs.append((f"placebo J{J} q{list(q)}", q, np.r_[q, 0], n, n, R, s)); s += 1
    # 2. sparse binding cells, pi>0: J=1 and 3, a rare cell where a constraint binds
    for n in (100, 300, 1000):
        q0 = np.array([0.97, 0.03]); q1 = no_de(q0, [0.0, 1.0])        # l_0 and u_0 both bind
        jobs.append(("sparse J1 p=[0,1]", q0, q1, n, n, R, s)); s += 1
        q0 = np.array([0.03, 0.97]); q1 = no_de(q0, [0.0, 0.3])
        jobs.append(("sparse J1 floor rare p=[0,.3]", q0, q1, n, n, R, s)); s += 1
        q0 = np.array([0.02, 0.48, 0.48, 0.02]); q1 = no_de(q0, [0.0, 0.0, 0.0, 1.0])
        jobs.append(("sparse J3 all low bind except top", q0, q1, n, n, R, s)); s += 1
        q0 = np.array([0.02, 0.48, 0.48, 0.02]); q1 = no_de(q0, [1.0, 1.0, 1.0, 1.0])
        jobs.append(("J3 everyone holds (all u bind)", q0, q1, n, n, R, s)); s += 1
    # 3. eps_min > 0: hand counterexample (alternating path) mixed with a no-design-effect population
    cq0 = np.array([0.0, 0.5, 0.0, 0.0, 0.5]); cq1 = np.array([0.2, 0.0, 0.2, 0.4, 0.0, 0.2])
    base0 = np.array([0.1, 0.25, 0.3, 0.25, 0.1]); base1 = no_de(base0, [0.2] * 5)
    for w in (0.05, 0.15, 0.4):
        q0 = (1 - w) * base0 + w * cq0; q1 = (1 - w) * base1 + w * cq1
        for n in (300, 1000):
            jobs.append((f"alternating mix w={w}", q0, q1, n, n, R, s)); s += 1
    # 4. near boundary: tiny floor-shaped design effect e on a 'real-like' population
    base0 = np.array([0.15, 0.3, 0.3, 0.2, 0.05]); base1 = no_de(base0, [0.0, 0.1, 0.2, 0.3, 0.5])
    for e in (0.002, 0.01, 0.03):
        q1 = (1 - e) * base1; q1[0] += e
        for n in (300, 1000):
            jobs.append((f"floor e={e} (binding p=0 at y0=0)", base0, q1, n, n, R, s)); s += 1
    with Pool(4) as pool:
        res = pool.map(cell, jobs, chunksize=1)
    for r in res:
        flag = "BELOW" if r["cov95"] < 0.95 - 2 * max(r["mcse95"], np.sqrt(.95*.05/R)) else ""
        print(f'{r["name"]:45s} n={r["n0"]:5d} truth={r["truth"]:.4f} cov95={r["cov95"]:.3f} cov90={r["cov90"]:.3f} dkw={r["dkw_cov"]:.3f} {flag}')
    json.dump(dict(R=R, rows=res), open(os.path.join(HERE, "t_cov.json"), "w"), indent=1)
