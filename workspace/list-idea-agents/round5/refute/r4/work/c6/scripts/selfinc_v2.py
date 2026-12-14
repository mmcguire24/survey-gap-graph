"""Idea C6-1 (final run): randomized self-inclusion in an aggregated relational count identifies the transmission
(visibility) rate tau separately from the degree ratio delta.  Supersedes selfinc_sim.py runs (same model; adds the
'ratio' comparator NSUM / indirect prevalence = tau*delta, a privacy check, and vectorized alter draws).

Design: respondent i (probability sample from population U, frame = U) reports a tie count d_i, then is randomized:
  T=0: "How many people you know have X?"                       Y = A_i
  T=1: "How many people among you AND the people you know have X?" Y = A_i + Z_i
Maintained: T random; asking T=1 does not change A_i (no design effect); ego's own Z enters truthfully when included
(no liars, no false confessions).  Alters' X may be under-reported: P(i reports alter j | j holds X) = tau_j.
Identity (symmetric ties): sum_i sum_{j in N(i)} Z_j = sum_j d_j Z_j, hence
  tau := sum_j tau_j d_j Z_j / sum_j d_j Z_j = E[A] / E[dZ],  E[dZ] = E[dY|T=1] - E[dY|T=0].
Comparators:  (a) ratio method  E[A] / (E[d] * pi) = tau * delta, delta = E[dZ]/(pi E[d])  (NSUM / indirect prevalence)
              (b) self-report   E[A] / E[d D],  D = direct self-report (concealers answer no)
"""
import sys, json, numpy as np
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/refute/r4/work/sandbox/fields/list_experiments/pipeline")
from runstamp import Run

RES = "/mnt/project-files/list-idea-agents/round5/refute/r4/work/c6/results"


def make_network(rng, N, mean_deg, pi, homoph, sigma=0.8):
    Z = (rng.random(N) < pi).astype(int)
    w = rng.lognormal(0, sigma, N); w = w / w.mean() * mean_deg
    M = int(N * mean_deg / 2 * 1.15)
    p = w / w.sum()
    u = rng.choice(N, M, p=p); v = rng.choice(N, M, p=p)
    keep = u != v; u, v = u[keep], v[keep]
    cross = Z[u] != Z[v]
    keep = ~cross | (rng.random(len(u)) < 1.0 / homoph); u, v = u[keep], v[keep]
    a, b = np.minimum(u, v), np.maximum(u, v)
    e = np.unique(a.astype(np.int64) * N + b)
    return Z, e // N, e % N


def lin_if(V, T, W):
    n = len(V); X = np.column_stack([np.ones(n), W - W.mean(0)])
    out = []
    for arm in (T, ~T):
        b = np.linalg.lstsq(X[arm], V[arm], rcond=None)[0]
        mu = X @ b; e = V - mu; theta = mu.mean()
        out.append((theta, arm / arm.mean() * e + (mu - theta)))
    return out[0][0], out[1][0], out[0][1], out[1][1]


def fieller(num, den, Vn, Vd, C, z=1.96):
    qa = den ** 2 - z * z * Vd; qb = -2 * (num * den - z * z * C); qc = num ** 2 - z * z * Vn
    disc = qb ** 2 - 4 * qa * qc
    if qa > 0 and disc > 0:
        return (-qb - np.sqrt(disc)) / (2 * qa), (-qb + np.sqrt(disc)) / (2 * qa), 1.0
    return -np.inf, np.inf, 0.0


def run_dgm(rng, net, n, tau_holder, conceal, reps):
    Z, a, b = net; N = len(Z)
    d = np.bincount(a, minlength=N) + np.bincount(b, minlength=N)
    concealer = (Z == 1) & (np.random.default_rng(12345).random(N) < conceal)
    tauj = np.clip(np.where(concealer, 0.4 * tau_holder, tau_holder), 0, 1) if tau_holder < 1 else np.ones(N)
    src = np.concatenate([a, b]); dst = np.concatenate([b, a])
    pr = (Z * tauj)[dst]
    in_exp = np.bincount(src, weights=pr, minlength=N)
    varA = np.bincount(src, weights=pr * (1 - pr), minlength=N)
    tau = in_exp.sum() / (d * Z).sum(); pi = Z.mean(); delta = (d * Z).mean() / (pi * d.mean())
    m1 = d * (in_exp + Z); s1 = d ** 2 * (varA + (in_exp + Z) ** 2); m0 = d * in_exp; s0 = d ** 2 * (varA + in_exp ** 2)
    rse_sqrt_n = np.sqrt(2 * ((s1.mean() - m1.mean() ** 2) + (s0.mean() - m0.mean() ** 2))) / (d * Z).mean()
    truth = dict(N=N, mean_deg=float(d.mean()), pi=float(pi), tau=float(tau), delta=float(delta),
                 tau_times_delta=float(tau * delta), dZ=float((d * Z).mean()),
                 handshake_check=float(np.bincount(src, weights=Z[dst].astype(float), minlength=N).sum() - (d * Z).sum()),
                 rse_tau_times_sqrt_n_closed_form=float(rse_sqrt_n), n_for_rse_0p25=float((rse_sqrt_n / 0.25) ** 2))
    # privacy of the T=1 answer: likelihood ratio P(Y=y|Z=1)/P(Y=y|Z=0) over the population (exact Poisson-binomial
    # approximated by 20 full-population draws), y with P(Y=y) >= 0.005
    ys = []
    for _ in range(20):
        Afull = np.bincount(src, weights=(rng.random(len(src)) < pr), minlength=N).astype(int)
        ys.append(Afull + Z)
    Yall = np.concatenate(ys); Zall = np.tile(Z, 20)
    K = Yall.max() + 1
    p1 = np.bincount(Yall[Zall == 1], minlength=K) / (Zall == 1).sum()
    p0 = np.bincount(Yall[Zall == 0], minlength=K) / (Zall == 0).sum()
    py = pi * p1 + (1 - pi) * p0
    ok = (py >= 0.005) & (p0 > 0) & (p1 > 0)
    LR = p1[ok] / p0[ok]
    truth["privacy_max_LR_T1"] = float(LR.max()); truth["privacy_argmax_y"] = int(np.arange(K)[ok][LR.argmax()])
    truth["share_T1_answers_Y0_revealing_nonholder"] = float(py[0]) if K > 0 else None
    est = []
    for r in range(reps):
        S = rng.choice(N, n, replace=False)
        T = rng.random(n) < 0.5
        # alter draws for sampled respondents only (vectorized by edge mask)
        Afull = np.bincount(src, weights=(rng.random(len(src)) < pr), minlength=N)
        A = Afull[S]; z = Z[S]; Y = A + T * z; dd = d[S].astype(float)
        D = z * (~concealer[S])
        row = []
        for W in (np.zeros((n, 0)), np.column_stack([dd, dd ** 2])):
            a1, a0, I1, I0 = lin_if(Y, T, W)
            b1, b0, J1, J0 = lin_if(dd * Y, T, W)
            dZh = b1 - b0; IFD = J1 - J0; m0h = a0; IFm = I0
            Vn = IFm.var() / n; Vd = IFD.var() / n; C = np.mean((IFm - IFm.mean()) * (IFD - IFD.mean())) / n
            lo, hi, bd = fieller(m0h, dZh, Vn, Vd, C)
            z1 = (m0h - dZh) / np.sqrt(max(Vn - 2 * C + Vd, 1e-300))
            pih = a1 - a0
            ratio = m0h / (dd.mean() * pih) if pih > 0 else np.nan
            row += [m0h / dZh, lo, hi, bd, z1, ratio, pih]
        row += [A.mean() / (dd * D).mean() if (dd * D).sum() > 0 else np.nan]
        est.append(row)
    E = np.array(est)
    out = {}
    for k, suf in ((0, "raw"), (7, "adj")):
        th, lo, hi, bd, z1, ratio, pih = (E[:, k + i] for i in range(7))
        b = bd == 1
        out[suf] = dict(tau_median=float(np.median(th)), fieller_cover95=float(np.mean((lo <= tau) & (tau <= hi))),
                        fieller_bounded_share=float(b.mean()),
                        fieller_median_width_bounded=float(np.median((hi - lo)[b])) if b.any() else None,
                        reject_tau_eq_1=float(np.mean(np.abs(z1) > 1.96)),
                        ratio_method_mean=float(np.nanmean(ratio)), ratio_method_median=float(np.nanmedian(ratio)),
                        pi_mean=float(pih.mean()))
    out["self_report_mean"] = float(np.nanmean(E[:, 14])); out["self_report_sd"] = float(np.nanstd(E[:, 14]))
    out["reps"] = reps; out["mcse_cover95"] = float(np.sqrt(0.95 * 0.05 / reps)); out["mcse_reject05"] = float(np.sqrt(0.05 * 0.95 / reps))
    return truth, out


if __name__ == "__main__":
    seed = 20261214
    rng = np.random.default_rng(seed)
    dgms = [  # name, N, mean_deg, pi, homophily, tau_holder, conceal, n, reps
        ("confidante_transmission_n2000", 30000, 4, 0.15, 2.0, 0.6, 0.4, 2000, 1000),
        ("confidante_transmission_n5000", 30000, 4, 0.15, 2.0, 0.6, 0.4, 5000, 1000),
        ("confidante_transmission_n20000", 60000, 4, 0.15, 2.0, 0.6, 0.4, 20000, 400),
        ("confidante_null_tau1_n5000", 30000, 4, 0.15, 2.0, 1.0, 0.4, 5000, 1000),
        ("confidante_null_tau1_n20000", 60000, 4, 0.15, 2.0, 1.0, 0.4, 20000, 400),
        ("confidante_noconceal_n5000", 30000, 4, 0.15, 2.0, 0.6, 0.0, 5000, 1000),
        ("confidante_no_homophily_n5000", 30000, 4, 0.15, 1.0, 0.6, 0.4, 5000, 1000),
        ("household_like_n5000", 30000, 2, 0.20, 1.5, 0.7, 0.3, 5000, 1000),
        ("acquaintance_rare_n5000", 30000, 150, 0.02, 1.5, 0.6, 0.4, 5000, 200),
    ]
    with Run(__file__, seed=seed, root=RES) as run:
        res = {}
        for i, (name, N, md, pi, h, th, cc, n, reps) in enumerate(dgms):
            net = make_network(np.random.default_rng(seed + 101 * i), N, md, pi, h)
            truth, out = run_dgm(rng, net, n, th, cc, reps)
            res[name] = dict(params=dict(N=N, mean_deg=md, pi=pi, homophily=h, tau_holder=th, conceal=cc, n=n), truth=truth, perf=out)
            print(name, json.dumps(truth), json.dumps(out), flush=True)
        run.save("selfinc_v2_results.json", res)
        print("stamp", run.stamp)
