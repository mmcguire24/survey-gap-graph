"""d1 Idea 1: one-sided (eps,delta) frontier. Checks by LP feasibility (exact garbling search):
(a) every random channel with one-sided profile delta_Q(eps) is a garbling of M_{eps,delta_Q(eps)};
(b) garblings of M are one-sided (eps,delta) private; (c) Fisher info <= I*(pi;eps,delta);
(d) known-f list channel is Blackwell-EQUIVALENT to M_{eps,delta_f(eps)} iff f is truncated geometric with ratio e^-eps."""
import sys, os, json
import numpy as np
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "..", "sandbox", "fields", "list_experiments", "pipeline")); sys.path.insert(0, HERE)
from runstamp import Run
from finfo import M_channel, I_known, I_star, list_channel, delta_of, geom

def garbling_feasible(P0, P1, Q0, Q1):
    """Is (Q0,Q1) a garbling of (P0,P1)? Find row-stochastic W (kp x kq) with P_t W = Q_t. Returns max residual of LP."""
    kp, kq = len(P0), len(Q0); nv = kp * kq
    Aeq = []; beq = []
    for P, Q in ((P0, Q0), (P1, Q1)):
        for j in range(kq):
            row = np.zeros(nv); row[[i * kq + j for i in range(kp)]] = P; Aeq.append(row); beq.append(Q[j])
    for i in range(kp):
        row = np.zeros(nv); row[i * kq:(i + 1) * kq] = 1; Aeq.append(row); beq.append(1.0)
    res = linprog(np.zeros(nv), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=(0, None), method="highs")
    return res.status == 0

with Run(__file__, seed=7, root=os.path.join(ROOT, "results")) as run:
    rng = np.random.default_rng(7); out = {}
    # (a),(c)
    ok_a = ok_c = n = 0; worst_c = -np.inf
    for it in range(1500):
        k = rng.integers(2, 7)
        Q0 = rng.dirichlet(np.ones(k) * 0.7); Q1 = rng.dirichlet(np.ones(k) * 0.7)
        if it % 3 == 0: Q0[rng.integers(k)] = 0; Q0 /= Q0.sum()   # some outputs reveal holders
        eps = rng.uniform(0.05, 3); dl = min(1.0, delta_of(Q0, Q1, eps))
        M0, M1 = M_channel(eps, dl)
        ok_a += garbling_feasible(M0, M1, Q0, Q1)
        pi = rng.uniform(0.01, 0.99)
        c = I_known(Q0, Q1, pi) - I_star(eps, dl, pi) if dl > 0 else I_known(Q0, Q1, pi) - I_star(eps, 1e-300, pi)
        worst_c = max(worst_c, c / I_star(eps, max(dl, 1e-300), pi)); ok_c += c <= 1e-9 * I_star(eps, max(dl, 1e-300), pi); n += 1
    out["a_garbling_of_M"] = f"{ok_a} of {n}"; out["c_info_le_Istar"] = f"{ok_c} of {n}"; out["c_max_rel_excess"] = worst_c
    # (b) random garblings of M are private
    ok_b = 0
    for it in range(500):
        eps = rng.uniform(0.05, 3); dl = rng.uniform(0, 0.5); M0, M1 = M_channel(eps, dl)
        W = rng.dirichlet(np.ones(rng.integers(2, 7)), size=3); Q0, Q1 = M0 @ W, M1 @ W
        ok_b += delta_of(Q0, Q1, eps) <= dl + 1e-12
    out["b_garblings_private"] = f"{ok_b} of 500"
    # (d) lists
    geo_equiv = geo_n = rnd_equiv = rnd_n = 0; strict = []
    for J in range(1, 7):
        for t in range(25):
            r = rng.uniform(0.1, 0.95); f = geom(J, r); Q0, Q1 = list_channel(f); eps = -np.log(r); dl = delta_of(Q0, Q1, eps)
            M0, M1 = M_channel(eps, dl)
            geo_equiv += garbling_feasible(Q0, Q1, M0, M1) and garbling_feasible(M0, M1, Q0, Q1); geo_n += 1
            f = rng.dirichlet(np.ones(J + 1)); Q0, Q1 = list_channel(f)
            for eps in [0.3, 1.0, 2.0]:
                dl = delta_of(Q0, Q1, eps); M0, M1 = M_channel(eps, dl)
                rnd_equiv += garbling_feasible(Q0, Q1, M0, M1); rnd_n += 1
                pi = 0.2; strict.append(I_known(Q0, Q1, pi) / I_star(eps, dl, pi))
    out["d_geometric_equivalent"] = f"{geo_equiv} of {geo_n}"
    out["d_random_f_equivalent"] = f"{rnd_equiv} of {rnd_n}"
    out["d_random_f_info_ratio_max"] = max(strict); out["d_random_f_info_ratio_median"] = float(np.median(strict))
    run.save("results.json", out); print(json.dumps(out, indent=1, default=float)); print(run.stamp)
