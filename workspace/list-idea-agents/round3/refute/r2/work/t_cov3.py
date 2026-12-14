"""(b3) confirm the worst cell of t_cov2 with more reps: J=1, q0=(0.9,0.1), p=[0,1], n0=1000, n1=100."""
import sys, os, json, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from t_cov import cell, no_de
if __name__ == "__main__":
    q0 = np.array([0.9, 0.1]); q1 = no_de(q0, [0.0, 1.0])
    jobs = [("J1 bothbind a=0.1 1000/100", q0, q1, 1000, 100, 2500, 9000 + i) for i in range(4)] + \
           [("J1 bothbind a=0.03 2000/200", np.array([.97, .03]), no_de(np.array([.97, .03]), [0., 1.]), 2000, 200, 2500, 9100 + i) for i in range(4)]
    with Pool(4) as pool:
        res = pool.map(cell, jobs, chunksize=1)
    out = {}
    for name in sorted(set(r["name"] for r in res)):
        rr = [r for r in res if r["name"] == name]; R = sum(r["R"] for r in rr)
        c95 = sum(r["cov95"] * r["R"] for r in rr) / R; c90 = sum(r["cov90"] * r["R"] for r in rr) / R
        out[name] = dict(R=R, cov95=c95, mcse95=float(np.sqrt(c95 * (1 - c95) / R)), cov90=c90, mcse90=float(np.sqrt(c90 * (1 - c90) / R)))
        print(name, out[name])
    json.dump(out, open(os.path.join(HERE, "t_cov3.json"), "w"), indent=1)
