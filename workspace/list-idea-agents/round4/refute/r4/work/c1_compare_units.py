"""r4: data-free nesting (compare.implies, J = 3, 4) among W1, TV, mean budgets, all with NoLiars and
NoFalseConfessions; and units.same_scale for TV(eps) vs a budget in items."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, common as C
import listlp as L, compare as CP, units as U, runstamp

class W1(L.Assumption):
    def __init__(self, b): self.b = b
    def apply(self, m): m.add_le(np.abs(m.y1 - m.y0).astype(float), self.b)

class Disp(L.Assumption):
    def __init__(self, k): self.k = k
    def apply(self, m): m.zero |= np.abs(m.y1 - m.y0) > self.k

B = lambda: [L.NoLiars(), L.NoFalseConfessions()]
b = 0.05
with runstamp.Run(__file__, data=[C.LISTS], root=C.RESULTS) as run:
    out = {}
    for J in (3, 4):
        pairs = {"W1(b) => TV(b)": ([W1(b)], [L.DesignEffectTV(b)]),
                 "TV(b) => W1(b)": ([L.DesignEffectTV(b)], [W1(b)]),
                 "TV(b) => W1(J b)": ([L.DesignEffectTV(b)], [W1(J * b)]),
                 "TV(b) => W1((J-0.5) b)": ([L.DesignEffectTV(b)], [W1((J - 0.5) * b)]),
                 "W1(b) => Mean(b)": ([W1(b)], [L.DesignEffectMean(b)]),
                 "Mean(b) => W1(b)": ([L.DesignEffectMean(b)], [W1(b)]),
                 "TV(b)+Disp(1) => W1(b)": ([L.DesignEffectTV(b), Disp(1)], [W1(b)]),
                 "W1(b) => TV(b)+Disp(1)": ([W1(b)], [L.DesignEffectTV(b), Disp(1)])}
        for name, (a, c) in pairs.items():
            ok, wit = CP.implies(B() + a, B() + c, J)
            out[f"J{J}: {name}"] = ok
    try:
        U.same_scale(("DesignEffectTV", b), ("DesignEffectMean", b)); out["units_TV_vs_items"] = "comparable"
    except U.UnitError as e:
        out["units_TV_vs_items"] = f"UnitError: {e}"
    run.save("summary.json", out)
    print(run.stamp); print(json.dumps(out, indent=1))
