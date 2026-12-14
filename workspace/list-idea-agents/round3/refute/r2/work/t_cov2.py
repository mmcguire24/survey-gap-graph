"""(b2) search for undercoverage of widen at an exact (non-conservative) configuration: J=1, both contrasts bind
(q1(1) = 0: p = [0, 1]), rare cell a, unbalanced arms. Also J=1 with only l binding at a rare cell."""
import sys, os, json, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from t_cov import cell, no_de
if __name__ == "__main__":
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    jobs = []; s = 500
    for a in (0.01, 0.03, 0.1, 0.3, 0.5):
        for n0, n1 in ((100, 100), (1000, 100), (100, 1000), (300, 300), (2000, 200)):
            q0 = np.array([1 - a, a]); q1 = no_de(q0, [0.0, 1.0])
            jobs.append((f"J1 bothbind a={a}", q0, q1, n0, n1, R, s)); s += 1
    with Pool(4) as pool:
        res = pool.map(cell, jobs, chunksize=1)
    for r in res:
        lo = 0.95 - 2 * max(r["mcse95"], np.sqrt(.95 * .05 / R)); lo9 = 0.90 - 2 * max(r["mcse90"], np.sqrt(.9 * .1 / R))
        flag = ("BELOW95 " if r["cov95"] < lo else "") + ("BELOW90" if r["cov90"] < lo9 else "")
        print(f'{r["name"]:22s} n0={r["n0"]:5d} n1={r["n1"]:5d} cov95={r["cov95"]:.3f} cov90={r["cov90"]:.3f} dkw={r["dkw_cov"]:.3f} {flag}')
    json.dump(dict(R=R, rows=res), open(os.path.join(HERE, "t_cov2.json"), "w"), indent=1)
