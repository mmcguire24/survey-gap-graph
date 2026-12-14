"""Idea c3-1: verify the control items, not (only) the sensitive item.

Design: every control item's truth is on the sampling frame or in records (record count r per respondent),
so the analyst observes r alongside the list answer. Throughout: NoLiars and NoFalseConfessions are held; the
design effect (y1 != y0) is the assumption examined. The sensitive item's truth is never modelled as misreported.

Parts
 (a) sharp bounds for the verified design by LP; check the closed form width <= 2 eps on random data
 (b) 31 datasets (listdata.datasets()): sharp robust prevalence interval at TV budget eps, standard design vs
     verified-control design, on the same population (the Blair-Imai-implied population of each list)
 (c) variance factors for detecting a mean design effect: aggregate truth only (A), individual sensitive truth
     (B), verified controls + aggregate truth (D)
 (d) Mississippi (RIS16): minimum detectable mean design effect at its n under A, B, D
"""
import itertools
import numpy as np
from statistics import NormalDist
from common import D, L, runstamp, RESULTS, LISTS, bi_population, q_from_population
from scipy.optimize import linprog  # numpy stand-in from c3/_shim when scipy is absent

EPS = [0.01, 0.02, 0.05]


def verified_bounds(data, J, eps):
    """data[r, c] = P(record count r, treated list answer c), c = 0..J+1 (treated arm; population shares).
    Types (y0 = r, y1, z), no liars/false confessions; DE share <= eps. Returns (lo, hi) or None."""
    types = [(y0, y1, z) for y0 in range(J + 1) for y1 in range(J + 1) for z in (0, 1)]
    A_eq, b_eq = [], []
    for r in range(J + 1):
        for c in range(J + 2):
            A_eq.append([1.0 if (t[0] == r and t[1] + t[2] == c) else 0.0 for t in types])
            b_eq.append(float(data[r, c]))
    A_ub = [[1.0 if t[0] != t[1] else 0.0 for t in types]]
    zv = np.array([t[2] for t in types], float)
    lo = linprog(zv, A_ub=A_ub, b_ub=[eps], A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * len(types))
    if lo.status != 0:
        return None
    hi = linprog(-zv, A_ub=A_ub, b_ub=[eps], A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * len(types))
    return lo.fun, -hi.fun


def verified_closed_form(P, J, eps):
    """No design effect in the data-generating population: D = c - r in {0, 1}. P[r, z]."""
    pd1 = P[:, 1].sum()
    down = min(eps, P[:J, 1].sum())          # D=1 with r <= J-1 can be a non-holder moved +1
    up = min(eps, P[1:, 0].sum())             # D=0 with r >= 1 can be a holder moved -1
    return pd1 - down, pd1 + up


def var_factors(P):
    J = P.shape[0] - 1
    y = np.arange(J + 1)
    pi = P[:, 1].sum()
    q0 = P.sum(1)
    m0 = y @ q0
    V0 = (y ** 2) @ q0 - m0 ** 2
    m1 = y @ q0 + pi
    E2 = sum(P[a, z] * (a + z) ** 2 for a in range(J + 1) for z in (0, 1))
    V1 = E2 - m1 ** 2
    ev = 0.0
    for z in (0, 1):
        w = P[:, z].sum()
        if w > 0:
            qz = P[:, z] / w
            ev += w * ((y ** 2) @ qz - (y @ qz) ** 2)
    return dict(pi=pi, V0=V0, V1=V1, EVar_y0_given_z=ev,
                A=V1 + V0, B=2 * ev, D=pi * (1 - pi))


with runstamp.Run(__file__, data=[LISTS], seed=1, root=RESULTS) as run:
    rng = np.random.default_rng(1)
    out = {}
    # (a) LP vs closed form, and the 2*eps ceiling on random data with design effects present
    cf_err, max_width_ratio = 0.0, 0.0
    for t in range(300):
        J = int(rng.integers(2, 6))
        # random population of (y0, y1, z) with a random design effect, then its observable joint (r, c)
        K = (J + 1) * (J + 1) * 2
        w = rng.dirichlet(np.ones(K) * 0.3)
        eps_true = rng.uniform(0, 0.15)
        types = [(a, b, z) for a in range(J + 1) for b in range(J + 1) for z in (0, 1)]
        moved = np.array([a != b for a, b, z in types])
        w[moved] *= eps_true / max(w[moved].sum(), 1e-12)
        w[~moved] *= (1 - eps_true) / w[~moved].sum()
        data = np.zeros((J + 1, J + 2))
        for (a, b, z), p in zip(types, w):
            data[a, b + z] += p
        for eps in (eps_true, eps_true + 0.05):
            res = verified_bounds(data, J, eps)
            m_out = sum(data[r, c] for r in range(J + 1) for c in range(J + 2) if c - r not in (0, 1))
            max_width_ratio = max(max_width_ratio, (res[1] - res[0]) / (2 * eps - m_out) if 2 * eps - m_out > 1e-9 else 0)
        # closed form when there is no design effect
        Pz = rng.dirichlet(np.ones((J + 1) * 2)).reshape(J + 1, 2)
        data0 = np.zeros((J + 1, J + 2))
        for a in range(J + 1):
            data0[a, a] += Pz[a, 0]; data0[a, a + 1] += Pz[a, 1]
        e = rng.uniform(0, 0.2)
        lp = verified_bounds(data0, J, e); cf = verified_closed_form(Pz, J, e)
        cf_err = max(cf_err, abs(lp[0] - cf[0]), abs(lp[1] - cf[1]))
    out["a_closed_form_maxerr"] = cf_err
    out["a_max_width_over_(2eps-m_out)"] = max_width_ratio

    # (b), (c): 31 datasets
    rows = []
    for k in D.datasets():
        d = D.load(k, coordinate="engine")
        P, neg = bi_population(d)
        q0, q1 = q_from_population(P)
        dp = L.ListData(d.J, list(q0), list(q1), True, k + "/BIpop")
        row = dict(key=k, J=d.J, n=int(sum(D.load(k, "raw")["n0"]) + sum(D.load(k, "raw")["n1"])), neg_mass=neg)
        data = np.zeros((d.J + 1, d.J + 2))
        for a in range(d.J + 1):
            data[a, a] += P[a, 0]; data[a, a + 1] += P[a, 1]
        for eps in EPS:
            r = L.bounds(dp, [L.DesignEffectTV(eps), L.NoLiars(), L.NoFalseConfessions()])
            v = verified_bounds(data, d.J, eps)
            row[f"std_width_{eps}"] = r.upper - r.lower
            row[f"ver_width_{eps}"] = v[1] - v[0]
            rr = L.bounds(d, [L.DesignEffectTV(eps), L.NoLiars(), L.NoFalseConfessions()])
            row[f"std_width_raw_{eps}"] = (rr.upper - rr.lower) if rr.feasible else None
        row.update(var_factors(P))
        row["ratio_A_over_B"] = row["A"] / row["B"]
        row["ratio_A_over_D"] = row["A"] / row["D"]
        rows.append(row)
    out["datasets"] = rows
    summ = {"n_datasets": len(rows)}
    for eps in EPS:
        s = np.array([r[f"std_width_{eps}"] for r in rows]); v = np.array([r[f"ver_width_{eps}"] for r in rows])
        summ[f"eps{eps}"] = dict(std_median=float(np.median(s)), std_min=float(s.min()), std_max=float(s.max()),
                                 ver_median=float(np.median(v)), ver_max=float(v.max()),
                                 ratio_median=float(np.median(s / v)), ratio_min=float((s / v).min()))
    for key in ("ratio_A_over_B", "ratio_A_over_D", "pi", "V0"):
        a = np.array([r[key] for r in rows])
        summ[key] = dict(median=float(np.median(a)), min=float(a.min()), max=float(a.max()))
    out["summary"] = summ

    # (d) RIS16 minimum detectable mean design effect (80% power, two-sided 0.05), n as fielded
    d = D.load("RIS16", coordinate="engine")
    P, _ = bi_population(d)
    f = var_factors(P)
    n = int(sum(D.load("RIS16", "raw")["n0"]) + sum(D.load("RIS16", "raw")["n1"]))
    z = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(0.8)
    y = np.arange(d.J + 2)
    varA_real = (y ** 2 @ d.q1 - (y @ d.q1) ** 2) + (y[:-1] ** 2 @ d.q0 - (y[:-1] @ d.q0) ** 2)
    mde = {k: z * np.sqrt(v / (n / 2)) for k, v in dict(A=varA_real, B=f["B"], D=0.653 * 0.347).items()}
    out["ris16"] = dict(n=n, dim=d.dim, truth=0.653, demanded_mean_shift=d.dim - 0.653, mde_items=mde,
                        eps_truth=L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions(),
                                                          L.PrevalenceAtLeast(0.653), L.PrevalenceAtMost(0.653)]))
    run.save("c3_1_identification.json", out)
    print(json_summary := {k: v for k, v in out.items() if k != "datasets"})
    print(run.stamp)
