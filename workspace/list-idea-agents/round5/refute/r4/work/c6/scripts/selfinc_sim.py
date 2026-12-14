"""Idea C6-1: randomized self-inclusion in an aggregated relational count (NSUM / confidante / social-circle question).

Design: respondent i (a probability sample from population U) first reports a pre-treatment tie count d_i, then
answers "How many people you know have X?" (control, T=0)  or
        "How many people among you AND the people you know have X?" (treated, T=1).
Y_i = A_i + T_i Z_i, A_i = reported alters with X, Z_i = own trait.
Maintained: T random; self-inclusion does not change A_i (no design effect); ego reports own Z truthfully when included
(no ego liars/false confessions). Alters' status may be under-reported (transmission error), which is the target.

Identity (handshake / multiplicity, symmetric ties, sampling frame = U):  sum_i sum_{j in N(i)} Z_j = sum_j d_j Z_j.
Hence  tau := E[A] / E[ sum_{j in N(i)} Z_j ]  =  E[A] / E[d Z],
       E[d Z] = E[d Y | T=1] - E[d Y | T=0]   (weighted difference in means),  pi = E[Y|T=1]-E[Y|T=0].
Basic NSUM ratio E[A]/E[d] = tau * delta * pi with degree ratio delta = E[dZ]/(pi E[d]).

Comparator (published practice, confidante 'approach 2' / self-report visibility): tau_SR = E[A]/E[d D], D = direct self-report.
"""
import sys, json, numpy as np
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/refute/r4/work/sandbox/fields/list_experiments/pipeline")
from runstamp import Run

RES = "/mnt/project-files/list-idea-agents/round5/refute/r4/work/c6/results"


def make_network(rng, N, mean_deg, pi, homoph, sigma=0.8):
    """Chung-Lu style multigraph-free undirected graph with lognormal weights and trait homophily.
    Returns Z (N,), edge arrays (u,v) with u<v unique."""
    Z = (rng.random(N) < pi).astype(int)
    w = rng.lognormal(0, sigma, N)
    w = w / w.mean() * mean_deg
    M = int(N * mean_deg / 2 * 1.15)
    p = w / w.sum()
    u = rng.choice(N, M, p=p); v = rng.choice(N, M, p=p)
    keep = u != v
    u, v = u[keep], v[keep]
    # homophily: keep holder-nonholder edges with prob 1/homoph (thins cross edges)
    cross = Z[u] != Z[v]
    keep = ~cross | (rng.random(len(u)) < 1.0 / homoph)
    u, v = u[keep], v[keep]
    a, b = np.minimum(u, v), np.maximum(u, v)
    e = np.unique(a.astype(np.int64) * N + b)
    a, b = e // N, e % N
    return Z, a, b


def lin_if(V, T, W, p=0.5):
    """Influence functions (per unit) for E[V(1)] and E[V(0)] by Lin regression adjustment on W (arm-specific OLS,
    evaluated at the full-sample mean of W). Returns theta1, theta0, IF1, IF0 (each length n)."""
    n = len(V)
    Wc = W - W.mean(0)
    X = np.column_stack([np.ones(n), Wc])
    out = []
    for arm, pr in ((T, p), (~T, 1 - p)):
        b = np.linalg.lstsq(X[arm], V[arm], rcond=None)[0]
        mu = X @ b
        e = V - mu
        theta = mu.mean()
        IF = arm / arm.mean() * e + (mu - theta)
        out.append((theta, IF))
    return out[0][0], out[1][0], out[0][1], out[1][1]


def simulate(rng, net, n, tau_holder, conceal, reps, d_noise=0.0):
    Z, a, b = net
    N = len(Z)
    d = np.bincount(a, minlength=N) + np.bincount(b, minlength=N)
    # hidden-member visibility tau_j and concealment (direct-question denial) correlated:
    # concealers (prob conceal among holders) are seen with prob tau_holder*0.4, others with tau_holder*(1+...)
    rng_fixed = np.random.default_rng(12345)
    concealer = (Z == 1) & (rng_fixed.random(N) < conceal)
    tauj = np.where(concealer, 0.4 * tau_holder, tau_holder) if tau_holder < 1 else np.ones(N)
    tauj = np.clip(tauj, 0, 1)
    # finite-population truths
    in_true = np.bincount(a, weights=Z[b], minlength=N) + np.bincount(b, weights=Z[a], minlength=N)  # true alters with X
    in_exp = np.bincount(a, weights=(Z * tauj)[b], minlength=N) + np.bincount(b, weights=(Z * tauj)[a], minlength=N)
    tau_pop = in_exp.sum() / (d * Z).sum()
    pi_pop = Z.mean()
    delta_pop = (d * Z).mean() / (pi_pop * d.mean())
    # closed-form (no adjustment) variance of the weighted DiM per respondent, from exact population moments:
    # Var(d Y | T=t) with Y = A + t Z, A_i | i ~ sum of independent Bernoulli(tau_j) over holder alters
    varA_i = np.bincount(a, weights=(Z * tauj * (1 - tauj))[b], minlength=N) + np.bincount(b, weights=(Z * tauj * (1 - tauj))[a], minlength=N)
    EA_i = in_exp
    m1 = d * (EA_i + Z); s1 = d ** 2 * (varA_i + (EA_i + Z) ** 2)
    m0_ = d * EA_i; s0 = d ** 2 * (varA_i + EA_i ** 2)
    v1 = s1.mean() - m1.mean() ** 2; v0 = s0.mean() - m0_.mean() ** 2
    dz = (d * Z).mean()
    rse1 = np.sqrt(2 * (v1 + v0)) / dz   # RSE of weighted DiM times sqrt(n), with n/2 per arm
    out_cf = dict(rse_dZ_times_sqrt_n=float(rse1), n_for_rse_0p25=float((rse1 / 0.25) ** 2))
    out = dict(N=N, mean_deg=float(d.mean()), pi=float(pi_pop), tau=float(tau_pop), delta=float(delta_pop), **out_cf,
               dZ=float((d * Z).mean()), check_handshake=float(in_true.sum() - (d * Z).sum()))
    est = []
    # adjacency lists via CSR for sampled respondents
    order = np.argsort(np.concatenate([a, b]), kind="stable")
    src = np.concatenate([a, b])[order]; dst = np.concatenate([b, a])[order]
    ptr = np.searchsorted(src, np.arange(N + 1))
    for r in range(reps):
        S = rng.choice(N, n, replace=False)
        T = rng.random(n) < 0.5
        A = np.empty(n)
        for k, i in enumerate(S):
            nb = dst[ptr[i]:ptr[i + 1]]
            A[k] = (rng.random(len(nb)) < (Z[nb] * tauj[nb])).sum()
        z = Z[S]
        Y = A + T * z
        dd = d[S].astype(float)
        if d_noise > 0:
            dd = dd * rng.lognormal(0, d_noise, n)
        D = z * (~concealer[S])
        n1, n0 = T.sum(), (~T).sum()
        m0 = Y[~T].mean(); pi_h = Y[T].mean() - m0
        dZ_h = (dd * Y)[T].mean() - (dd * Y)[~T].mean(); tau_h = m0 / dZ_h
        se_pi = np.sqrt(Y[T].var(ddof=1) / n1 + Y[~T].var(ddof=1) / n0)
        res = {}
        for lab, W in (("raw", np.zeros((n, 0))), ("adj", np.column_stack([dd, dd ** 2]))):
            a1, a0, I1, I0 = lin_if(Y, T, W)
            b1, b0, J1, J0 = lin_if(dd * Y, T, W)
            IF_m0 = I0; IF_D = J1 - J0; IF_pi = I1 - I0
            Dh = b1 - b0; m0h = a0
            V_m0 = IF_m0.var() / n; V_D = IF_D.var() / n; C = np.mean((IF_m0 - IF_m0.mean()) * (IF_D - IF_D.mean())) / n
            stat1 = (m0h - Dh) / np.sqrt(max(V_m0 - 2 * C + V_D, 1e-300))
            z2 = 1.96 ** 2
            qa = Dh ** 2 - z2 * V_D; qb = -2 * (m0h * Dh - z2 * C); qc = m0h ** 2 - z2 * V_m0
            disc = qb ** 2 - 4 * qa * qc
            if qa > 0 and disc > 0:
                lo, hi, bd = (-qb - np.sqrt(disc)) / (2 * qa), (-qb + np.sqrt(disc)) / (2 * qa), 1.0
            else:
                lo, hi, bd = -np.inf, np.inf, 0.0
            res[lab] = [a1 - a0, np.sqrt(IF_pi.var() / n), Dh, np.sqrt(V_D), stat1, lo, hi, bd, m0h / Dh]
        tau_sr = A.mean() / (dd * D).mean() if (dd * D).sum() > 0 else np.nan
        nsum_basic = A.mean() / dd.mean()
        est.append([tau_sr, nsum_basic] + res['raw'] + res['adj'])
    E = np.array(est)
    base = ["pi_hat", "se_pi", "dZ_hat", "se_dZ", "z_tau1", "f_lo", "f_hi", "f_bounded", "tau_hat"]
    cols = ["tau_sr", "nsum_basic"] + base + [b + "_adj" for b in base]
    return out, E, cols


def summarize(out, E, cols, n_resp, tau_null=1.0):
    c = {k: E[:, i] for i, k in enumerate(cols)}
    R = len(E)
    s = {"reps": R, "mcse_cover": float(np.sqrt(0.95 * 0.05 / R)),
         "tau_sr_mean": float(np.nanmean(c["tau_sr"])), "tau_sr_bias": float(np.nanmean(c["tau_sr"]) - out["tau"]),
         "nsum_basic_mean": float(c["nsum_basic"].mean()), "tau_sr_sd": float(np.nanstd(c["tau_sr"])),
         "rse_dZ_closed_form_at_n": out["rse_dZ_times_sqrt_n"] / np.sqrt(n_resp)}
    for suf in ("", "_adj"):
        g = lambda k: c[k + suf]
        s["pi_bias" + suf] = float(g("pi_hat").mean() - out["pi"])
        s["pi_sd" + suf] = float(g("pi_hat").std()); s["pi_mean_se" + suf] = float(g("se_pi").mean())
        s["pi_cover95" + suf] = float(np.mean(np.abs(g("pi_hat") - out["pi"]) <= 1.96 * g("se_pi")))
        s["dZ_bias" + suf] = float(g("dZ_hat").mean() - out["dZ"])
        s["dZ_rse" + suf] = float(g("se_dZ").mean() / out["dZ"])
        s["dZ_cover95" + suf] = float(np.mean(np.abs(g("dZ_hat") - out["dZ"]) <= 1.96 * g("se_dZ")))
        s["tau_median" + suf] = float(np.median(g("tau_hat")))
        s["tau_fieller_cover95" + suf] = float(np.mean((g("f_lo") <= out["tau"]) & (out["tau"] <= g("f_hi"))))
        b = g("f_bounded") == 1
        s["tau_fieller_bounded_share" + suf] = float(b.mean())
        s["tau_fieller_median_width_bounded" + suf] = float(np.median((g("f_hi") - g("f_lo"))[b])) if b.any() else None
        s["reject_tau_eq_1" + suf] = float(np.mean(np.abs(g("z_tau1")) > 1.96))
    return s


if __name__ == "__main__":
    seed = 20261213
    rng = np.random.default_rng(seed)
    with Run(__file__, seed=seed, root=RES) as run:
        res = {}
        # DGMs: (name, N, mean_deg, pi, homophily, tau_holder, conceal, n, reps)
        dgms = [
            ("confidante_transmission", 30000, 4, 0.15, 2.0, 0.6, 0.4, 2000, 1000),
            ("confidante_transmission_n5000", 30000, 4, 0.15, 2.0, 0.6, 0.4, 5000, 1000),
            ("confidante_null_tau1_n5000", 30000, 4, 0.15, 2.0, 1.0, 0.4, 5000, 1000),
            ("confidante_transmission_noconceal_n5000", 30000, 4, 0.15, 2.0, 0.6, 0.0, 5000, 1000),
            ("confidante_null_tau1",    30000, 4, 0.15, 2.0, 1.0, 0.4, 2000, 1000),
            ("confidante_transmission_n20000", 60000, 4, 0.15, 2.0, 0.6, 0.4, 20000, 300),
            ("confidante_null_tau1_n20000", 60000, 4, 0.15, 2.0, 1.0, 0.4, 20000, 300),
            ("confidante_no_homophily", 30000, 4, 0.15, 1.0, 0.6, 0.4, 2000, 1000),
            ("household_like_small",    30000, 2, 0.20, 1.5, 0.7, 0.3, 1000, 1000),
            ("acquaintance_rare",       30000, 150, 0.02, 1.5, 0.6, 0.4, 2000, 300),
        ]
        for name, N, md, pi, h, th, cc, n, reps in dgms:
            net = make_network(np.random.default_rng(seed + hash(name) % 1000), N, md, pi, h)
            out, E, cols = simulate(rng, net, n, th, cc, reps)
            s = summarize(out, E, cols, n)
            # closed-form RSE approximation for pi-hat: 2*sqrt((Var(A)+pi(1-pi)/2)/n)/pi, Var(A) from sim control arm proxy
            res[name] = dict(truth=out, summary=s, n=n, homophily=h, tau_holder=th, conceal=cc)
            print(name, json.dumps(out), json.dumps(s))
        run.save("selfinc_results.json", res)
        print("stamp", run.stamp)
