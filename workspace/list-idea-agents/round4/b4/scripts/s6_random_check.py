"""b4 / OT1: check the closed forms against the engine LP on random count distributions (J = 2..5, Dirichlet(0.7)
cells, so most violate the Blair-Imai inequalities): (a) W1-budget bounds (transport form) and emptiness just below
W1min; (b) TV(eps) + one-item moves (box knapsack, disp=1); (c) W1(w) + displacement <= k, k = 1, 2.
Also counts how often (b) differs from the W1(eps) bounds."""
import numpy as np, otlib as O
import runstamp

N, SEED = 400, 5
with runstamp.Run(__file__, data=[O.LISTS], seed=SEED, root=O.RESULTS) as run:
    rng = np.random.default_rng(SEED)
    mx = dict(w1=0.0, tvd1=0.0, w1dk=0.0); feas_mismatch = 0; empty_ok = 0; empty_checked = 0
    n_tvd1 = n_tvd1_diff = 0; n_bi_violating = 0
    for t in range(N):
        J = int(rng.integers(2, 6)); q0 = rng.dirichlet(np.ones(J + 1) * 0.7); q1 = rng.dirichlet(np.ones(J + 2) * 0.7)
        d = O.L.ListData(J, q0, q1); s = O.pieces(q0, q1)
        n_bi_violating += s["W1min"] > 1e-9
        w = s["W1min"] + rng.uniform(0, 0.5)
        a = O.w1_bounds_transport(q0, q1, w); b = O.lp_bounds(d, [O.TransportBudget(w + 1e-10, 1)])
        mx["w1"] = max(mx["w1"], abs(a[0] - b[0]), abs(a[1] - b[1]))
        if s["W1min"] > 1e-3:
            empty_checked += 1
            empty_ok += O.lp_bounds(d, [O.TransportBudget(s["W1min"] - 1e-4, 1)]) is None
        eps = rng.uniform(0, 0.6)
        a = O.box_knapsack_bounds(q0, q1, eps, disp=1); b = O.lp_bounds(d, [O.L.DesignEffectTV(eps), O.MaxDisplacement(1)])
        if (a is None) != (b is None):
            feas_mismatch += 1
        elif a is not None:
            n_tvd1 += 1
            mx["tvd1"] = max(mx["tvd1"], abs(a[0] - b[0]), abs(a[1] - b[1]))
            c = O.w1_bounds(q0, q1, eps)
            n_tvd1_diff += c is None or abs(c[0] - a[0]) > 1e-7 or abs(c[1] - a[1]) > 1e-7
        for k in (1, 2):
            a = O.box_knapsack_bounds(q0, q1, w, disp=k); b = O.lp_bounds(d, [O.TransportBudget(w + 1e-10, 1), O.MaxDisplacement(k)])
            if (a is None) != (b is None):
                feas_mismatch += 1
            elif a is not None:
                mx["w1dk"] = max(mx["w1dk"], abs(a[0] - b[0]), abs(a[1] - b[1]))
    summ = dict(n_instances=N, n_bi_violating=int(n_bi_violating), max_abs_diff=mx, feasibility_mismatches=feas_mismatch,
                empty_below_W1min=f"{empty_ok} of {empty_checked}", tv_disp1_feasible=n_tvd1,
                tv_disp1_differs_from_w1=n_tvd1_diff)
    run.save("summary.json", summ)
    print(run.stamp, summ)
