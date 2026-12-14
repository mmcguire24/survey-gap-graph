import sys, json
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/rerun/work")
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/sandbox/fields/list_experiments/pipeline")
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/sandbox/bounds")
import listdata as D, listlp as L
from epsforms import cf_taut


def own_eps_pi(q0, q1, pi=None):
    """min P(y0 != y1) over joint x[y0, y1, z] (no liars, no false confessions), optional P(z=1) = pi."""
    J = len(q0) - 1
    idx = [(a, b, z) for a in range(J + 1) for b in range(J + 1) for z in (0, 1)]
    c = np.array([float(a != b) for a, b, z in idx])
    A = [[float(a == y) for a, b, z in idx] for y in range(J + 1)] + [[float(b + z == y) for a, b, z in idx] for y in range(J + 2)]
    bb = list(q0) + list(q1)
    if pi is not None:
        A.append([float(z) for a, b, z in idx]); bb.append(pi)
    r = linprog(c, A_eq=np.array(A), b_eq=bb, bounds=(0, None), method="highs")
    return r.fun if r.status == 0 else None


def engine_eps(d, pi=None):
    extra = [] if pi is None else [L.PrevalenceAtMost(pi), L.PrevalenceAtLeast(pi)]
    return L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()] + extra)


raw = D.load("RIS16", "raw"); d = D.load("RIS16", "engine")
truth = raw["truth"]; print("truth", truth, raw.get("truth_label"), "affirmative", raw["affirmative"])
N0, N1 = sum(raw["n0"]), sum(raw["n1"])
e_pi_L, e_L = engine_eps(d, truth), engine_eps(d)
e_pi_own, e_own = own_eps_pi(d.q0, d.q1, truth), own_eps_pi(d.q0, d.q1)
print("eps*(0.653): listlp %.5f own %.5f | eps_min: listlp %.5f own %.5f taut %.5f" % (e_pi_L, e_pi_own, e_L, e_own, cf_taut(d.q0, d.q1)))
print("DiM (engine)", d.dim)
rng = np.random.default_rng(int(sys.argv[1]))
B = 1000; gt = 0; diffs = []; infeas = 0
for b in range(B):
    x0 = rng.multinomial(N0, d.q0); x1 = rng.multinomial(N1, d.q1)
    db = L.ListData(4, x0, x1, True, "boot")       # already engine coordinates
    ep = engine_eps(db, truth); em = engine_eps(db)
    if ep is None: infeas += 1; gt += 1; continue
    diffs.append(ep - em); gt += (ep - em) > 1e-9
print("share eps*(pi) > eps_min:", gt / B, "infeasible", infeas)
res = dict(truth=truth, eps_at_truth_listlp=e_pi_L, eps_at_truth_own=e_pi_own, eps_min_listlp=e_L, eps_min_own=e_own,
           B=B, share_gt=gt / B, diff_quantiles=[float(x) for x in np.quantile(diffs, [0.01, 0.015, 0.05, 0.5])],
           dim_engine=d.dim)
json.dump(res, open("../c5_out_seed%s.json" % sys.argv[1], "w"), indent=1)
print(res)
