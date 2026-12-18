"""Sharp identified interval (LP over all joint laws of (Y,Z)) for the joint prevalence P(Z1=Z2=1), K=2, at a
plausible base law, for every 3-arm design (one arm of the 2x2 factorial dropped) and for the full factorial.
Base law: Z1~Bern(.3), Z2~Bern(.2) independent of each other and of Y~Bin(J,.5); also a dependent variant."""
import sys, itertools
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round6/sandbox/fields/list_experiments/pipeline")
import numpy as np
from scipy.optimize import linprog
from math import comb
from runstamp import Run
pc = lambda x: bin(x).count("1")

def base(J, dep):
    p = {}
    for y in range(J + 1):
        for z in range(4):
            z1, z2 = z & 1, z >> 1 & 1
            if dep:  # holders of both report more control items; Z1,Z2 positively associated
                pz = {0: .6, 1: .14, 2: .1, 3: .16}[z]; py = comb(J, y) * (.3 + .4 * (z == 3)) ** y * (.7 - .4 * (z == 3)) ** (J - y)
            else:
                pz = (.3 if z1 else .7) * (.2 if z2 else .8); py = comb(J, y) * .5 ** J
            p[(y, z)] = pz * py
    return p

def bounds(p, J, F):
    S = list(p); A_eq = [[1.0] * len(S)]; b_eq = [1.0]
    for A in F:
        for t in range(J + pc(A) + 1):
            A_eq.append([1.0 if y + pc(z & A) == t else 0.0 for (y, z) in S]); b_eq.append(sum(v for (y, z), v in p.items() if y + pc(z & A) == t))
    obj = np.array([1.0 if z == 3 else 0.0 for (y, z) in S])
    lo = linprog(obj, A_eq=A_eq, b_eq=b_eq, bounds=(0, 1), method="highs"); hi = linprog(-obj, A_eq=A_eq, b_eq=b_eq, bounds=(0, 1), method="highs")
    return round(lo.fun, 6), round(-hi.fun, 6)

with Run(__file__, root="/mnt/project-files/list-idea-agents/round6/refute/r1/results") as run:
    out = []
    names = {0: "control", 1: "+item1", 2: "+item2", 3: "+both"}
    for J in (1, 2, 3, 4):
        for dep in (False, True):
            p = base(J, dep); truth = sum(v for (y, z), v in p.items() if z == 3)
            rec = dict(J=J, dependent=dep, truth=round(truth, 6), full_factorial=bounds(p, J, [0, 1, 2, 3]))
            for drop in range(4):
                rec["drop_" + names[drop]] = bounds(p, J, [A for A in range(4) if A != drop])
            out.append(rec); print(rec)
    run.save("lp_width.json", out)
