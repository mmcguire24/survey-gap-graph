"""Summarise the independence cost on the privacy frontier from a privacy_newton.py run:
cost(delta) = eps_PB(delta) - eps_all(delta), as an odds factor exp(cost), for delta <= 2^-J."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "sandbox", "fields", "list_experiments", "pipeline"))
from runstamp import Run  # noqa
SRC = os.path.join(HERE, "..", "results", sys.argv[1], "B_frontiers.json")
with Run(__file__, data=[SRC], root=os.path.join(HERE, "..", "results")) as run:
    B = json.load(open(SRC)); out = {}
    for J, rows in B.items():
        J = int(J)
        c = [(r["delta"], r["eps_pb"] - r["eps_all"]) for r in rows if r["delta"] <= 2.0 ** -J + 1e-12]
        cs = np.array([x[1] for x in c])
        big = [(r["delta"], r["eps_pb"] - r["eps_all"]) for r in rows if r["delta"] > 2.0 ** -J + 1e-12]
        out[J] = dict(delta_range=[min(x[0] for x in c), max(x[0] for x in c)], cost_min=float(cs.min()),
                      cost_max=float(cs.max()), odds_factor_min=float(np.exp(cs.min())),
                      odds_factor_max=float(np.exp(cs.max())), above_2_minus_J=big)
    run.save("frontier_cost.json", out)
    print(json.dumps(out, indent=1)); print(run.stamp)
