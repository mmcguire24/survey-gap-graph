"""Check the Poisson-binomial frontier eps_PB(delta) of privacy_newton.py (multistart SLSQP, an upper bound)
against a dense grid over sorted item probabilities, J = 4: the grid minimum is also an upper bound, so
agreement within grid resolution is the check; a grid value clearly below SLSQP would mean SLSQP missed the optimum."""
import os, sys, json, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "sandbox", "fields", "list_experiments", "pipeline"))
from runstamp import Run  # noqa
SRC = os.path.join(HERE, "..", "results", sys.argv[1], "B_frontiers.json")
with Run(__file__, data=[SRC], root=os.path.join(HERE, "..", "results")) as run:
    J = 4
    g = np.r_[np.geomspace(1e-4, 0.02, 25), np.linspace(0.025, 0.975, 39), 1 - np.geomspace(0.02, 1e-4, 25)]
    combos = np.array(list(itertools.combinations_with_replacement(range(len(g)), J)))
    P = g[combos]                                        # (M, J)
    Q = np.ones((len(P), 1))
    for j in range(J):
        Q = np.hstack([Q * (1 - P[:, [j]]), np.zeros((len(P), 1))]) + np.hstack([np.zeros((len(P), 1)), Q * P[:, [j]]])
    E = np.abs(np.log(Q[:, :-1] / Q[:, 1:])).max(axis=1)
    Dl = np.maximum(Q[:, 0], Q[:, J])
    rows = json.load(open(SRC))[str(J)]
    out = []
    for r in rows:
        m = Dl <= r["delta"]
        gmin = float(E[m].min()) if m.any() else None
        out.append(dict(delta=r["delta"], slsqp=r["eps_pb"], grid=gmin,
                        grid_below_slsqp_by=None if gmin is None else r["eps_pb"] - gmin))
    run.save("gridcheck_J4.json", dict(grid_points=len(P), rows=out,
             max_grid_below_slsqp=max(o["grid_below_slsqp_by"] for o in out if o["grid"] is not None)))
    print(len(P), max(o["grid_below_slsqp_by"] for o in out if o["grid"] is not None)); print(run.stamp)
