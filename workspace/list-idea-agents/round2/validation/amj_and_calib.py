import sys, os, csv, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import listlp as L
from vset import VSET
from analyze import bisect_min, truth_as, eps_min
V = {x["key"]: x for x in VSET}
for k in ("AMJ14_1", "AMJ14_2"):
    it = V[k]; d = L.ListData(J=it["J"], n0=it["n0"], n1=it["n1"], affirmative=True)
    T = truth_as(it["truth"])
    g_any = bisect_min(d, [L.NoLiars()] + T, lambda x: L.FalseConfessionCap(x))
    top = it["n1"][-1] / sum(it["n1"])
    front = {g: eps_min(d, [L.NoLiars(), L.FalseConfessionCap(g)] + T) for g in (0.03, 0.05, 0.08, 0.1, 0.15)}
    print(k, f"share treated at J+1 {top:.4f}; min FC rate with any DE {g_any:.4f}; eps_min(gamma):",
          {g: None if v is None else round(v, 4) for g, v in front.items()})
# calibration: eps_min across the 32 engine lists (data alone, no truth)
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(__file__), "..", "..", "engine", "data", "m15_summary.csv"))))
e = np.array([float(r["eps_min"]) for r in rows]); lo = np.array([float(r["eps_min_lo95"]) for r in rows])
print("eps_min over", len(e), "lists: quantiles 50/75/90/max", np.round(np.quantile(e, [.5, .75, .9, 1]), 4),
      "; lists with eps_min_lo95 > 0:", int((lo > 0).sum()))
print("lists with eps_min > 0.059 (Mississippi truth demand):", [r["key"] for r in rows if float(r["eps_min"]) > 0.059])
