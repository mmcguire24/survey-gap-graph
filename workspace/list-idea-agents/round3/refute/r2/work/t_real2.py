"""Which datasets are borderline for the A2-2 real counts; vary the max-t seed (10 seeds) and draws."""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
INF = float("inf"); f = lambda x: INF if x is None else float(x)
A2 = json.load(open(os.path.join(R3, "a2/results/20261213T185948891814Z-25d3b772/real_breakdown.json")))
a2rows = {r["key"]: r for r in A2["rows"]}
counts_b = []; counts_L = []; per = {}
for seed in range(10):
    rng = np.random.default_rng(100 + seed); nb = nL = 0
    for k in D.datasets():
        n0, n1 = engine_counts(k)
        em = infer.plug_reduced(n0, n1, "eps_min"); pb = f(infer.plug_reduced(n0, n1, "breakdown", c=0.10))
        if pb > em + 1e-9:
            wb = f(infer.widen(n0, n1, "breakdown", c=0.10, rng=rng)); nb += wb > 0.02
            per.setdefault(k, {}).setdefault("wb", []).append(round(min(wb, 9), 4))
        w = infer.widen(n0, n1, "bounds", eps=0.02, rng=rng)
        if w is not None:
            nL += w[0] > 0.10; per.setdefault(k, {}).setdefault("wL", []).append(round(w[0], 4))
    counts_b.append(int(nb)); counts_L.append(int(nL))
print("widen b(0.10) > 0.02 counts over 10 seeds:", counts_b)
print("widen L(0.02) > 0.10 counts over 10 seeds:", counts_L)
for k, v in per.items():
    wb = v.get("wb"); wL = v.get("wL")
    a = a2rows[k]
    if wb and min(wb) < 0.03 and max(wb) > 0.01:
        print(k, "wb", min(wb), max(wb), "a2:", round(min(a["b0.1_widen"], 9), 4))
    if wL and min(wL) < 0.11 and max(wL) > 0.09:
        print(k, "wL", min(wL), max(wL), "a2:", a["L0.02_widen"])
json.dump(dict(counts_b=counts_b, counts_L=counts_L, per=per), open(os.path.join(HERE, "t_real2.json"), "w"), indent=1)
