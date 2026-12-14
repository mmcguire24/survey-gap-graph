"""D3 supplement: robustness-privacy frontier. For each J and privacy budget I(Z;Y1) <= m bits, the smallest identified
width (eps=0.05, delta=0.1, pi=0.3, trait independent) over the one-parameter dispersion family t in [-0.95, 0.95].

    python d3_frontier.py
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from d3_control_design import family, treated, width, mutual_info, PI  # noqa
import listlp as L  # noqa

grid = np.round(np.arange(-0.95, 0.951, 0.05), 3)
tab = {}
for J in (2, 3, 4, 5, 6):
    pts = []
    for t in grid:
        q0 = family(J, t); b = width(L.ListData(J, q0, treated(q0, PI)))
        pts.append((float(t), mutual_info(q0), b[1] - b[0]))
    tab[J] = pts
out = {"points": tab, "frontier": {}}
print("budget(bits)  " + "  ".join(f"J={J}" for J in tab))
for m in (0.10, 0.15, 0.20, 0.25, 0.30, 0.40):
    row = {}
    for J, pts in tab.items():
        ok = [w for t, mi, w in pts if mi <= m]
        row[J] = min(ok) if ok else None
    out["frontier"][m] = row
    print(f"  {m:.2f}       " + "  ".join("  -  " if row[J] is None else f"{row[J]:.3f}" for J in tab))
json.dump(out, open(os.path.join(HERE, "d3_frontier_results.json"), "w"), indent=1)
