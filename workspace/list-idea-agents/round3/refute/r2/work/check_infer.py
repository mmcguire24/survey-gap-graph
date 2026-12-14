import time, numpy as np
from common import *
import infer, rlp
rng = np.random.default_rng(3)
# band-form eps_min equals rlp eps_min
w = 0
for t in range(300):
    J = int(rng.integers(1, 6))
    q0 = rng.dirichlet(np.ones(J + 1)); q1 = rng.dirichlet(np.ones(J + 2))
    g, _ = infer.contrasts(q0, 100, q1, 100)
    w = max(w, abs(infer.eps_min_from_band(g[:J], g[J:]) - rlp.epsmin(q0, q1)))
print("band vs rlp", w)
for k in ["RIS16", "AMJ14_2", "Eady17", "KCG97_1"]:
    d = D.load(k, "raw"); n0 = d["n0"]; n1 = d["n1"]
    e = D.load(k, "engine")
    n0e = (e.q0 * sum(n0)).round().astype(int); n1e = (e.q1 * sum(n1)).round().astype(int)
    t = time.time()
    print(k, "plugin", round(infer.plugin(n0e, n1e, "eps_min"), 4), "engine", round(L.min_design_effect(e), 4),
          "widen", [round(x, 4) for x in infer.eps_min_lcb_widen(n0e, n1e)],
          "proj", round(infer.project(n0e, n1e, "eps_min"), 4), "t", round(time.time() - t, 3))
t = time.time(); infer.boot(n0e, n1e, "eps_min", B=200); print("boot200", time.time() - t)
