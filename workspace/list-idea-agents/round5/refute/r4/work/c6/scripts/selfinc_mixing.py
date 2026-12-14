"""Idea C6-2: the mixing (homophily) of a hidden binary trait from one randomized self-inclusion count.

Same design as C6-1: Y = A + T Z, A = number of alters the respondent reports as holding X, Z = own trait, T ~ Bern(1/2),
d = reported tie count.  Maintained: no design effect (A unchanged by T, jointly with Z), no liars, no false
confessions for the ego's own Z.  Alters may be under-reported with alter-specific probability tau_j.

Identification (second factorial moment): with W = Y(Y-1)/2, since Z^2 = Z,
   W | T=1 = A(A-1)/2 + A Z,  W | T=0 = A(A-1)/2,  so  E[W|T=1] - E[W|T=0] = E[A Z].
   r := E[A Z] / E[A]  = share of reported holder-alter ties whose ego also holds X
   q := E[d Z] / E[d]  = E[dY|T=1]-E[dY|T=0] over mean degree = degree-weighted prevalence (share of tie ends at holders)
Under proportionate mixing (P(alter holds X) = q for every tie, independently of tau_j), r = q, whatever the alter
visibilities tau_j.  Homophily index  H = r - q  (0 under proportionate mixing).  Test H0: H = 0 by delta method.
Comparator: the same index from direct self-report D (concealers say no), r_D = E[A D]/E[A], q_D = E[d D]/E[d],
everyone answering A and D (n respondents, no split).
DGMs: proportionate mixing (null) and homophily 2, 3; concealment random among holders or tied to network position
(holders with fewer holder alters conceal more); a violation: ego-dependent transmission (holders see holder alters
better).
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


def run_dgm(rng, net, n, tau_holder, conceal, conceal_mode, ego_boost, reps):
    Z, a, b = net; N = len(Z)
    d = np.bincount(a, minlength=N) + np.bincount(b, minlength=N)
    src = np.concatenate([a, b]); dst = np.concatenate([b, a])
    hn = np.bincount(src, weights=Z[dst].astype(float), minlength=N)       # true holder alters
    fr = np.random.default_rng(12345)
    if conceal_mode == "random":
        cprob = np.full(N, conceal)
    else:  # network-tied: holders with no holder alters conceal with prob 0.7, with >=1 holder alter 0.7*conceal/0.7 scaled
        share = np.where(d > 0, hn / np.maximum(d, 1), 0)
        cprob = np.clip(conceal * 1.75 * np.exp(-3 * share), 0, 0.95)
    concealer = (Z == 1) & (fr.random(N) < cprob)
    tauj = np.where(concealer, 0.4 * tau_holder, tau_holder)
    pr = np.clip((Z * tauj)[dst] * np.where(Z[src] == 1, ego_boost, 1.0), 0, 1)
    EA = np.bincount(src, weights=pr, minlength=N)
    r_rep = (Z * EA).sum() / EA.sum()                     # estimand identified by the design
    r_true = (Z * hn).sum() / (d * Z).sum()                # true tie-share (no transmission)
    q = (d * Z).sum() / d.sum()
    D = Z * (~concealer)
    EAD = (D * EA).sum() / EA.sum(); qD = (d * D).sum() / d.sum()
    truth = dict(N=N, mean_deg=float(d.mean()), pi=float(Z.mean()), q=float(q), r_reported=float(r_rep), r_true=float(r_true),
                 H_reported=float(r_rep - q), H_true=float(r_true - q), H_selfreport_pop=float(EAD - qD),
                 share_holders_concealing=float(concealer.sum() / Z.sum()))
    est = []
    for _ in range(reps):
        S = rng.choice(N, n, replace=False)
        T = rng.random(n) < 0.5
        Afull = np.bincount(src, weights=(rng.random(len(src)) < pr), minlength=N)
        A = Afull[S]; z = Z[S]; Y = A + T * z; dd = d[S].astype(float); Wv = Y * (Y - 1) / 2; Ds = D[S]
        row = []
        for Wc in (np.zeros((n, 0)), np.column_stack([dd, dd ** 2])):
            w1, w0, IW1, IW0 = lin_if(Wv, T, Wc)
            y1, y0, IY1, IY0 = lin_if(Y, T, Wc)
            g1, g0, IG1, IG0 = lin_if(dd * Y, T, Wc)
            EAZ, IF_AZ = w1 - w0, IW1 - IW0
            EA_, IF_A = y0, IY0
            EdZ, IF_dZ = g1 - g0, IG1 - IG0
            dbar, IF_d = dd.mean(), dd - dd.mean()
            r = EAZ / EA_; qh = EdZ / dbar
            IF_H = (IF_AZ - r * IF_A) / EA_ - (IF_dZ - qh * IF_d) / dbar
            se = np.sqrt(IF_H.var() / n)
            row += [r - qh, se, r, qh]
        # comparator: direct self-report, everyone answers A and D
        rD = (A * Ds).sum() / A.sum(); qD_ = (dd * Ds).sum() / dd.sum()
        IF_HD = (A * Ds - rD * A) / A.mean() - (dd * Ds - qD_ * dd) / dd.mean()
        row += [rD - qD_, np.sqrt(IF_HD.var() / n)]
        est.append(row)
    E = np.array(est)
    out = {}
    tgt = truth["H_reported"]
    for k, lab in ((0, "raw"), (4, "adj"), (8, "selfreport")):
        H, se = E[:, k], E[:, k + 1]
        out[lab] = dict(H_mean=float(H.mean()), H_sd=float(H.std()), se_mean=float(se.mean()),
                        reject_H0=float(np.mean(np.abs(H / se) > 1.96)),
                        cover95_H_reported=float(np.mean(np.abs(H - tgt) <= 1.96 * se)))
    out["r_mean_raw"] = float(E[:, 2].mean()); out["q_mean_raw"] = float(E[:, 3].mean())
    out["reps"] = reps; out["mcse_reject_at_0.05"] = float(np.sqrt(0.05 * 0.95 / reps))
    return truth, out


if __name__ == "__main__":
    seed = 20261215
    rng = np.random.default_rng(seed)
    # name, N, mean_deg, pi, homophily, tau_holder, conceal, conceal_mode, ego_boost, n, reps
    dgms = [
        ("null_random_conceal_n5000", 30000, 4, 0.15, 1.0, 0.6, 0.4, "random", 1.0, 5000, 1000),
        ("null_network_conceal_n5000", 30000, 4, 0.15, 1.0, 0.6, 0.4, "network", 1.0, 5000, 1000),
        ("null_network_conceal_n20000", 60000, 4, 0.15, 1.0, 0.6, 0.4, "network", 1.0, 20000, 400),
        ("null_ego_dependent_transmission_n5000", 30000, 4, 0.15, 1.0, 0.6, 0.4, "random", 1.6, 5000, 1000),
        ("homophily2_random_conceal_n5000", 30000, 4, 0.15, 2.0, 0.6, 0.4, "random", 1.0, 5000, 1000),
        ("homophily2_random_conceal_n2000", 30000, 4, 0.15, 2.0, 0.6, 0.4, "random", 1.0, 2000, 1000),
        ("homophily3_random_conceal_n2000", 30000, 4, 0.15, 3.0, 0.6, 0.4, "random", 1.0, 2000, 1000),
        ("homophily2_network_conceal_n5000", 30000, 4, 0.15, 2.0, 0.6, 0.4, "network", 1.0, 5000, 1000),
        ("homophily1p5_random_conceal_n5000", 30000, 4, 0.15, 1.5, 0.6, 0.4, "random", 1.0, 5000, 1000),
        ("household_homophily1p5_n5000", 30000, 2, 0.20, 1.5, 0.7, 0.3, "random", 1.0, 5000, 1000),
        ("acquaintance_rare_homophily1p5_n5000", 30000, 150, 0.02, 1.5, 0.6, 0.4, "random", 1.0, 5000, 200),
    ]
    with Run(__file__, seed=seed, root=RES) as run:
        res = {}
        for i, (name, N, md, pi, h, th, cc, cm, eb, n, reps) in enumerate(dgms):
            net = make_network(np.random.default_rng(seed + 101 * i), N, md, pi, h)
            truth, out = run_dgm(rng, net, n, th, cc, cm, eb, reps)
            res[name] = dict(params=dict(N=N, mean_deg=md, pi=pi, homophily=h, tau_holder=th, conceal=cc, conceal_mode=cm,
                                         ego_boost=eb, n=n), truth=truth, perf=out)
            print(name, json.dumps(truth), json.dumps(out), flush=True)
        run.save("mixing_results.json", res)
        print("stamp", run.stamp)
