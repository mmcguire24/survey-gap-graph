"""(a) exact taut-string eps_min vs engine LP (NoLiars+NoFalseConfessions only); two-gap form lower bound."""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
BI2 = [L.NoLiars(), L.NoFalseConfessions()]
rng = np.random.default_rng(2026)
N = 2000; worst = 0; above = 0; differs = 0; byJ = {}
for t in range(N):
    J = int(rng.integers(1, 7))
    a = rng.uniform(.1, 3)
    q0 = rng.dirichlet(np.ones(J + 1) * a); q1 = rng.dirichlet(np.ones(J + 2) * rng.uniform(.1, 3))
    d = L.ListData(J, q0, q1)
    em = L.min_design_effect(d, BI2)
    g = infer.eps_min_fast(d.q0, d.q1); ks = epsmin_closed(d.q0, d.q1)
    worst = max(worst, abs(em - g))
    above += ks > em + 1e-9
    if abs(ks - em) > 1e-9:
        differs += 1; byJ[J] = byJ.get(J, 0) + 1
print(dict(N=N, worst_greedy_vs_engine=worst, twogap_above=int(above), twogap_differs=differs, byJ=byJ))
# hand-built counterexample: J=4, path must go up (l_0>0), down (u_1<0), up (l_3>0)
q0 = np.array([0.0, 0.5, 0.0, 0.0, 0.5])
# want F1(0) > F0(0)=0 ; F1(2) < F0(1)=0.5 ; F1(3) > F0(3) = 0.5
q1 = np.array([0.2, 0.0, 0.2, 0.4, 0.0, 0.2])
F0, F1 = np.cumsum(q0), np.cumsum(q1)
l = [F1[y] - F0[y] for y in range(4)]; u = [F1[y + 1] - F0[y] for y in range(4)]
d = L.ListData(4, q0, q1)
em = L.min_design_effect(d, BI2)
print("hand cex  l", np.round(l, 3), "u", np.round(u, 3))
print("engine eps_min (NoLiars+NoFC)", em, " greedy", infer.eps_min_fast(q0, q1), " two-gap", epsmin_closed(q0, q1))
# PV of path by hand: 0 -> 0.2 -> -0.3 -> ... min path: D0 in [0.2,0.2], D1 in [l1,u1]
json.dump(dict(N=N, worst=worst, twogap_above=int(above), twogap_differs=differs, byJ=byJ,
               hand_cex=dict(q0=q0.tolist(), q1=q1.tolist(), l=l, u=u, engine=em,
                             greedy=infer.eps_min_fast(q0, q1), twogap=epsmin_closed(q0, q1))),
          open(os.path.join(HERE, "t_closed.json"), "w"), indent=1)
