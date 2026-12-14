"""A3-1: what a known truth proves about the design effect when nobody misreports the sensitive item.

Model: no liars, no false confessions (both kept throughout; only the design effect is relaxed).
1. Identity: E[y1 - y0] = DiM - pi exactly, so a truth point-identifies the mean design effect.
2. Jump-capped demand: eps*_k(pi) = min P(y1 != y0) with |y1 - y0| <= k; proved lower bound |pi - DiM| / k.
3. Frontier: least mass of respondents moving >= j items, given a total moved share e.
4. Sampling: one-sided 95% lower confidence bound (|pi - DiM| - z * se) / k (z = 1.96, direction-free).
5. Coding check: RIS16 (NO coding) and RIS16_yes (YES coding, same data) give the same numbers.
6. Null check: placebo splits of every dataset's control arm, pseudo-truth 0 (nothing sensitive asked):
   rate at which the lower confidence bound is > 0 (should be about 5% or less).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa
import artefact_check as A

Z = 1.959964


def frontier(d, pi, J, budgets):
    out = {}
    for e in budgets:
        row = {}
        for j in range(2, J + 1):
            v = L.min_share(d, MISREPORT_FREE + truth(pi) + [L.DesignEffectTV(e)],
                            lambda m, j=j: (np.abs(m.y1 - m.y0) >= j).astype(float))
            row[f"min_share_moving_ge_{j}"] = v
        out[f"{e:.4f}"] = row
    return out


with Run(__file__, data=[LISTS], seed=0, root=RESULTS) as run:
    res = {}
    for key in ("RIS16", "RIS16_yes"):
        d = D.load(key, "engine")
        raw = D.load(key, "raw")
        pi = raw["truth"]
        dim, se = dim_se(d)
        J = d.J
        r = dict(key=key, J=J, truth=pi, truth_label=raw["truth_label"], dim=dim, dim_se=se,
                 mean_design_effect_items=dim - pi,
                 eps_min_counts=L.min_design_effect(d, MISREPORT_FREE))
        r["by_jump_cap"] = {}
        for k in range(1, J + 1):
            e = eps_star(d, pi, [JumpCap(k)])
            lb = abs(pi - dim) / k
            lcb = max(0.0, (abs(pi - dim) - Z * se) / k)
            r["by_jump_cap"][k] = dict(eps_star=e, mean_bound=lb, gap=e - lb, lcb95=lcb,
                                       eps_min_counts=L.min_design_effect(d, MISREPORT_FREE + [JumpCap(k)]))
        # optimal type distribution at k = J: which moves the minimum uses
        m = L.build(d, MISREPORT_FREE + truth(pi))
        v, x = m.solve(m.moved)
        moves = {}
        for i in np.where(x > 1e-9)[0]:
            y0, y1, z, w = (int(t) for t in m.T[i])
            if y0 != y1:
                moves[f"{y0}->{y1}"] = moves.get(f"{y0}->{y1}", 0.0) + float(x[i])
        r["optimal_moves_engine_coords"] = moves
        es = r["by_jump_cap"][J]["eps_star"]
        r["frontier"] = frontier(d, pi, J, [es, 0.07, 0.0782, 0.10, 0.1173, 0.15, 0.2346])
        res[key] = r
    a, b = res["RIS16"], res["RIS16_yes"]
    res["coding_check"] = dict(dim_sum=a["dim"] + b["dim"],
                               max_abs_diff_eps=max(abs(a["by_jump_cap"][k]["eps_star"] - b["by_jump_cap"][k]["eps_star"])
                                                    for k in a["by_jump_cap"]))
    # proved lower bound holds on every dataset (with its own DiM), pseudo-truths on a grid
    viol, n = 0, 0
    for key in D.datasets():
        d = D.load(key, "engine")
        for k in range(1, d.J + 1):
            for pi in np.linspace(0, 1, 21):
                e = eps_star(d, pi, [JumpCap(k)])
                if e is None:
                    continue
                n += 1
                viol += e < abs(pi - d.dim) / k - 1e-9
    res["mean_bound_check"] = dict(lp_solves=n, violations=int(viol), datasets=len(D.datasets()))
    # placebo null for the lower confidence bound
    hits, tot = 0, 0
    for key in D.datasets():
        for rep in range(20):
            p = A.placebo_split(key, seed=rep)
            n0 = np.asarray(A.D.load(key, "raw")["n0"], int)
            # se from the placebo arms
            q0, q1 = p.q0, p.q1
            yy0, yy1 = np.arange(len(q0)), np.arange(len(q1))
            N = n0.sum(); na = N // 2; nb = N - na
            se = np.sqrt((q0 @ (yy0 - q0 @ yy0) ** 2) / na + (q1 @ (yy1 - q1 @ yy1) ** 2) / nb)
            lcb = (abs(0.0 - p.dim) - Z * se) / p.J
            hits += lcb > 0
            tot += 1
    res["placebo_null"] = dict(splits=tot, lcb_positive=int(hits), rate=hits / tot)
    run.save("jump_frontier.json", res)
    print(json.dumps(res, indent=1, default=str) if False else "")
    import json
    print(json.dumps(res, indent=1, default=float))
