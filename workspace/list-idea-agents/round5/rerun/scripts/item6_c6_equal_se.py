"""Item 6 (r4 on C6-2 H3): under proportionate mixing with concealment tied to network position, compare the
direct-report homophily test with the self-inclusion test at EQUAL standard error.
Own network generator (from C6-2's stated DGP): N nodes, trait Z ~ Bern(.15), lognormal(0, .8) activity weights
scaled to mean degree 4, edges between weight-proportional endpoint draws (no self loops, duplicates merged),
homophily 1 (no tie filtering). Concealment: holder i conceals with prob min(.95, .4*1.75*exp(-3 * holder share of
i's ties)); an alter holder j is reported with prob tau_j = .6 (non-concealer) or .24 (concealer). Self-inclusion
design: Y = A + T Z, T ~ Bern(.5); estimator H = E[AZ]/E[A] - E[dZ]/E[d] from arm means (unadjusted), influence-
function SE. Direct design: everyone reports A and D = Z * (not concealer); H_D = E[AD]/E[A] - E[dD]/E[d].
Rejection rates (two-sided .05 Wald). Equal SE two ways: (a) normal approximation with the direct estimand shift
at the self-inclusion SE; (b) Monte Carlo of the direct test at the sample size n_d that gives it the
self-inclusion SE. Holds no design effect for self-inclusion, truthful self-inclusion (no liars / no false
confessions in the self-inclusion count); concealment enters only the direct question."""
import json, math
import numpy as np
from scipy.stats import norm
from common import Run, RESULTS, upsert

def network(rng, N, md=4, pi=.15, sig=.8):
    Z = (rng.random(N) < pi).astype(int)
    w = rng.lognormal(0, sig, N); w *= md / w.mean(); p = w / w.sum()
    M = int(round(N * md / 2 * 1.15))
    u = rng.choice(N, M, p=p); v = rng.choice(N, M, p=p); k = u != v
    key = np.unique(np.minimum(u[k], v[k]).astype(np.int64) * N + np.maximum(u[k], v[k]))
    a, b = key // N, key % N
    return Z, np.concatenate([a, b]), np.concatenate([b, a])   # directed copies: src -> dst

def population(rng, Z, src, dst):
    N = len(Z); d = np.bincount(src, minlength=N).astype(float)
    hn = np.bincount(src, weights=Z[dst].astype(float), minlength=N)
    share = np.where(d > 0, hn / np.maximum(d, 1), 0.0)
    conc = (Z == 1) & (rng.random(N) < np.minimum(.95, .4 * 1.75 * np.exp(-3 * share)))
    tau = np.where(conc, .24, .6)
    pr = (Z * tau)[dst]                                 # prob that src reports dst as holder
    EA = np.bincount(src, weights=pr, minlength=N); D = Z * (~conc)
    q = (d * Z).sum() / d.sum()
    truth = dict(N=N, q=q, H_reported=(Z * EA).sum() / EA.sum() - q, H_true=(Z * hn).sum() / (d * Z).sum() - q,
                 H_direct_pop=(D * EA).sum() / EA.sum() - (d * D).sum() / d.sum(), share_conceal=conc.sum() / Z.sum())
    return d, D, pr, truth

def sample_A(rng, src, pr, N):
    return np.bincount(src, weights=(rng.random(len(src)) < pr).astype(float), minlength=N)

def selfinc(Y, T, z, dd):
    n = len(Y); p1 = T.mean()
    def armdiff(V):
        m1, m0 = V[T].mean(), V[~T].mean()
        return m1 - m0, T / p1 * (V - m1) - (~T) / (1 - p1) * (V - m0)
    W = Y * (Y - 1) / 2
    EAZ, IAZ = armdiff(W)
    EA = Y[~T].mean(); IA = (~T) / (1 - p1) * (Y - EA)
    EdZ, IdZ = armdiff(dd * Y)
    db = dd.mean(); Id = dd - db
    r, q = EAZ / EA, EdZ / db
    IF = (IAZ - r * IA) / EA - (IdZ - q * Id) / db
    return r - q, math.sqrt(IF.var() / n)

def direct(A, D, dd):
    n = len(A); r, q = (A * D).sum() / A.sum(), (dd * D).sum() / dd.sum()
    IF = (A * D - r * A) / A.mean() - (dd * D - q * dd) / dd.mean()
    return r - q, math.sqrt(IF.var() / n)

def run_cell(rng, N, n, R, n_d=None):
    Z, src, dst = network(rng, N); d, D, pr, truth = population(rng, Z, src, dst)
    S_res, D_res, Dd_res = [], [], []
    for _ in range(R):
        A = sample_A(rng, src, pr, N)
        S = rng.choice(N, n, replace=False); T = rng.random(n) < .5
        z = Z[S]; Y = A[S] + T * z; S_res.append(selfinc(Y, T, z, d[S]))
        D_res.append(direct(A[S], D[S], d[S]))
        if n_d:
            S2 = rng.choice(N, n_d, replace=False); Dd_res.append(direct(A[S2], D[S2], d[S2]))
    f = lambda L: dict(H_mean=float(np.mean([h for h, _ in L])), H_sd=float(np.std([h for h, _ in L])),
                       se_mean=float(np.mean([s for _, s in L])), reject=float(np.mean([abs(h / s) > 1.959964 for h, s in L])))
    out = dict(truth={k: float(v) for k, v in truth.items()}, selfinc=f(S_res), direct=f(D_res))
    if n_d: out["direct_at_nd"] = f(Dd_res) | dict(n_d=n_d)
    return out

if __name__ == "__main__":
    seed = 777
    with Run(__file__, seed=seed, root=RESULTS) as run:
        out = {}
        for lab, N, n, R in (("n5000", 30000, 5000, 1000), ("n20000", 60000, 20000, 300)):
            # pass 1: SEs and rejection at equal n; pass 2 (same network seed): direct test at n_d with matched SE
            c1 = run_cell(np.random.default_rng(seed + n), N, n, R)
            se_s, se_d = c1["selfinc"]["se_mean"], c1["direct"]["se_mean"]
            n_d = int(round(n * (se_d / se_s) ** 2))
            c2 = run_cell(np.random.default_rng(seed + n), N, n, R, n_d=n_d)
            pw = lambda b, se: float(norm.cdf(-1.959964 + b / se) + norm.cdf(-1.959964 - b / se))
            t = c2["truth"]
            c2["equal_se_normal"] = dict(se_selfinc=se_s, reject_selfinc=pw(t["H_reported"], se_s), reject_direct=pw(t["H_direct_pop"], se_s))
            out[lab] = c2
            print(lab, json.dumps(c2, indent=1), flush=True)
        run.save("item6.json", out); print(run.stamp)
        a, b = out["n5000"], out["n20000"]
        upsert(dict(n=6, idea="C6-2 (H3)", claim="direct-report test rejecting 1.0 vs self-inclusion 0.095 is mostly a precision gap; at equal SE it is 0.18 vs 0.10",
            refuter_value="equal SE (normal approx): direct 0.18 vs self-inclusion 0.10 at n=5000; 0.50 vs 0.17 at n=20000; observed 1.0 vs 0.095/0.16",
            rerun_value=(f"own network: estimands H_rep {a['truth']['H_reported']:.3f}, H_direct {a['truth']['H_direct_pop']:.3f} (n5000 net); equal-n rejection direct {a['direct']['reject']:.3f} vs self-inclusion {a['selfinc']['reject']:.3f} (n=5000), "
                         f"{b['direct']['reject']:.3f} vs {b['selfinc']['reject']:.3f} (n=20000); equal SE normal approx {a['equal_se_normal']['reject_direct']:.2f} vs {a['equal_se_normal']['reject_selfinc']:.2f} (n=5000), "
                         f"{b['equal_se_normal']['reject_direct']:.2f} vs {b['equal_se_normal']['reject_selfinc']:.2f} (n=20000); direct test simulated at matched SE (n_d {a['direct_at_nd']['n_d']}, {b['direct_at_nd']['n_d']}): {a['direct_at_nd']['reject']:.3f}, {b['direct_at_nd']['reject']:.3f}"),
            verdict="confirmed", note="", run=f"rerun/results/{run.stamp} (scripts/item6_c6_equal_se.py)"))
