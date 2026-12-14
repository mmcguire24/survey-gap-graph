"""r4 / b4-OT1 tests with the r4 coupling LP (common.coupling_lp; NoLiars + NoFalseConfessions built in).
(a) closed form vs LP on 31 datasets and random/edge instances J = 1..6; W1min three ways;
(b) W1 vs mean-shift at equal budget; (c) TV(eps) vs one-item TV(eps), Disp(2), W1(eps), W1(J eps)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, common as C
import listdata as D, runstamp

def neg_bi(q0, q1):
    h1, h0 = C.bi_shares(q0, q1)
    return float(sum(min(0.0, s) for s in h1 + h0)) * -1

def check_instance(q0, q1, ws):
    """max |closed - LP| over budgets ws, feasibility mismatches, W1min three ways."""
    mx, mism = 0.0, 0
    cf0, w1min_cf = C.claimed_closed_form(q0, q1, 0.0)
    w1min_lp = C.coupling_lp(q0, q1, "w1", objective="mincost")
    w1min_bi = neg_bi(q0, q1)
    for w in ws:
        if w < 0:
            continue
        cf, _ = C.claimed_closed_form(q0, q1, w)
        lp = C.coupling_lp(q0, q1, "w1", budget=w + 1e-10)
        if (cf is None) != (lp is None):
            mism += 1
        elif cf is not None:
            mx = max(mx, abs(cf[0] - lp[0]), abs(cf[1] - lp[1]))
    below = None
    if w1min_lp > 1e-3:
        below = C.coupling_lp(q0, q1, "w1", budget=w1min_lp - 1e-4) is None
    return dict(maxdiff=mx, mism=mism, w1min_lp=w1min_lp, w1min_cf=w1min_cf, w1min_bi=w1min_bi, empty_below=below)

with runstamp.Run(__file__, data=[C.LISTS], seed=41, root=C.RESULTS) as run:
    rng = np.random.default_rng(41)
    out = dict(datasets={}, random={}, edge={})
    # ---- (a) datasets
    for key in D.datasets():
        d = D.load(key, "engine")
        w1m = C.coupling_lp(d.q0, d.q1, "w1", objective="mincost")
        r = check_instance(d.q0, d.q1, [w1m + s for s in (0, 0.01, 0.02, 0.05, 0.1, 0.3, 2.0)])
        out["datasets"][key] = r
    # ---- random instances, J = 1..6
    rows = []
    for t in range(600):
        J = int(rng.integers(1, 7)); a = float(rng.choice([0.3, 0.7, 2.0]))
        q0 = rng.dirichlet(np.ones(J + 1) * a); q1 = rng.dirichlet(np.ones(J + 2) * a)
        if t % 3 == 0:                                   # near BI-consistent: mixture of a valid type law
            s = rng.dirichlet(np.ones(2 * (J + 1)) * a); s0, s1 = s[:J + 1], s[J + 1:]
            q0 = s0 + s1; q1 = np.zeros(J + 2); q1[:J + 1] += s0; q1[1:] += s1
            q1 = 0.9 * q1 + 0.1 * rng.dirichlet(np.ones(J + 2))
        w1m = C.coupling_lp(q0, q1, "w1", objective="mincost")
        ws = [0.0, w1m, w1m + rng.uniform(0, 0.5), w1m + rng.uniform(0, 3), w1m - 0.01]
        r = check_instance(q0, q1, ws); r["J"] = J; rows.append(r)
    out["random"] = dict(n=len(rows), maxdiff=max(r["maxdiff"] for r in rows), mism=sum(r["mism"] for r in rows),
                         w1min_cf_vs_lp=max(abs(r["w1min_cf"] - r["w1min_lp"]) for r in rows),
                         w1min_bi_vs_lp=max(abs(r["w1min_bi"] - r["w1min_lp"]) for r in rows),
                         n_violating=sum(r["w1min_lp"] > 1e-9 for r in rows),
                         empty_below=f'{sum(r["empty_below"] is True for r in rows)} of {sum(r["empty_below"] is not None for r in rows)}',
                         by_J={J: sum(r["J"] == J for r in rows) for J in range(1, 7)})
    # ---- edge cases
    E = {}
    for J in (1, 2, 4, 6):
        u = np.ones(J + 1) / (J + 1)
        E[f"J{J}_pi0"] = (u, np.concatenate([u, [0.0]]))                 # q1 = q0 padded: pi = 0
        E[f"J{J}_pi1"] = (u, np.concatenate([[0.0], u]))                 # q1 = q0 shifted: pi = 1
        pm = np.zeros(J + 1); pm[J] = 1.0
        E[f"J{J}_pointmass_top"] = (pm, np.concatenate([np.zeros(J), [0.5, 0.5]]))
        pm0 = np.zeros(J + 1); pm0[0] = 1.0
        E[f"J{J}_pointmass_bottom_q1top"] = (pm0, np.concatenate([np.zeros(J + 1), [1.0]]))   # extreme violation
        E[f"J{J}_q1_all_zero"] = (u, np.concatenate([[1.0], np.zeros(J + 1)]))
        z = rng.dirichlet(np.ones(J + 1)); z[min(1, J)] = 0; z /= z.sum()
        E[f"J{J}_zero_cells"] = (z, np.concatenate([z * 0.7, [0]]) + 0.3 * np.concatenate([[0], z]))
    for name, (q0, q1) in E.items():
        w1m = C.coupling_lp(q0, q1, "w1", objective="mincost")
        E[name] = check_instance(q0, q1, [0.0, w1m, w1m + 0.05, w1m + 1, 10.0])
    out["edge"] = E
    agg = lambda dct: dict(maxdiff=max(r["maxdiff"] for r in dct.values()), mism=sum(r["mism"] for r in dct.values()),
                           w1min_cf_vs_lp=max(abs(r["w1min_cf"] - r["w1min_lp"]) for r in dct.values()),
                           w1min_bi_vs_lp=max(abs(r["w1min_bi"] - r["w1min_lp"]) for r in dct.values()))
    summ = dict(datasets=agg(out["datasets"]), random=out["random"], edge=agg(out["edge"]),
                n_W1min_zero=sum(r["w1min_lp"] < 1e-9 for r in out["datasets"].values()))
    run.save("rows.json", out); run.save("summary.json", summ)
    print(run.stamp); print(json.dumps(summ, indent=1))
