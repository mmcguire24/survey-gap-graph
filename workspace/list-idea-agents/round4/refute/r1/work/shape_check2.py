"""r1 B1-SHAPE, part 2 (own code; cone_mle/pb/pb_mle/holm copied from r1 shape_check.py run 1397c286):
E1/E2 wording: finitely exchangeable items (count fixed; urn draws without replacement = N-extendable) vs the cone;
E3 size of the chi2_J-bound tests at fitted null laws, 50 reps on 6 arms (trimmed for usage), independent seed per arm;
E4 variance-ratio 95% CI entirely below 1 (b1: 11 of 28), independent seed per arm;
E5 treated-arm PB test (J+1 trials, chi2_{J+1} bound, Holm over 31). Control arm only for E1-E4; no list
assumption relaxed."""
import os, sys, json, zlib
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom, chi2, hypergeom
R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, R4 + "/sandbox/fields/list_experiments/pipeline")
import listdata as D
from runstamp import Run
HERE = os.path.dirname(os.path.abspath(__file__))

def ll(n, q):
    m = n > 0
    return float((n[m] * np.log(np.clip(q[m], 1e-300, None))).sum())

def cone_mle(n, G=401, iters=20000):
    J = len(n) - 1; grid = np.linspace(0, 1, G); N = n.sum()
    B = binom.pmf(np.arange(J + 1)[:, None], J, grid[None, :])
    w = np.full(G, 1 / G)
    for _ in range(iters):
        q = B @ w
        w = w * (B.T @ (n / np.clip(q, 1e-300, None))) / N
    return B @ w

def pb(p):
    J = len(p); q = np.zeros(J + 1); q[0] = 1.0
    for pj in p:
        q[1:] = q[1:] * (1 - pj) + q[:-1] * pj; q[0] *= (1 - pj)
    return q

def pb_mle(n, rng, starts=30):
    J = len(n) - 1; best = None
    f = lambda x: -ll(n, pb(np.clip(x, 0, 1)))
    for _ in range(starts):
        r = minimize(f, rng.uniform(0, 1, J), method="L-BFGS-B", bounds=[(0, 1)] * J)
        if best is None or r.fun < best.fun: best = r
    return pb(np.clip(best.x, 0, 1))

def lr(n, qfit):
    qh = n / n.sum(); return max(0.0, 2 * (ll(n, qh) - ll(n, qfit)))

def holm(ps, a=0.05):
    ps = np.asarray(ps); o = np.argsort(ps); m = len(ps); rej = np.zeros(m, bool)
    for j, i in enumerate(o):
        if ps[i] <= a / (m - j): rej[i] = True
        else: break
    return rej

sd = lambda k, t: zlib.crc32(f"{k}|{t}".encode())
out = {}
with Run(__file__, data=[R4 + "/sandbox/bounds/data/lists.json"], seed="crc32(key|tag) per arm", root=HERE + "/results") as run:
    crit = float(chi2.ppf(0.95, 4))
    # E1: J=4, exactly 2 items true at uniformly random positions (finitely exchangeable, not extendable)
    q = np.array([0, 0, 1.0, 0, 0]); qc = cone_mle(q * 1e6)
    kl = float(-(q[2] * np.log(qc[2])))
    out["E1_fixed_count"] = dict(q=q.tolist(), kl_to_cone_per_resp=kl, kl_closed_form=float(-np.log(6 / 16)),
                                 n_for_expected_LR_at_chi2_4_crit=crit / (2 * kl))
    # E2: J=4 items drawn without replacement from an urn of N items, N/2 true (exchangeable, N-extendable)
    E2 = []
    for N in (4, 5, 6, 8, 12, 16, 32, 64, 128, 256):
        q = hypergeom.pmf(np.arange(5), N, N // 2, 4); qc = cone_mle(q * 1e7, iters=40000)
        kl = float((q[q > 0] * np.log(q[q > 0] / qc[q > 0])).sum())
        E2.append(dict(N=N, q=np.round(q, 5).tolist(), var_ratio=float(((np.arange(5) - 4 * (N // 2) / N) ** 2 @ q) / (4 * (N // 2) / N * (1 - (N // 2) / N))),
                       kl_to_cone_per_resp=kl, n_for_expected_LR_at_crit=(crit / (2 * kl)) if kl > 1e-12 else None))
    out["E2_urn_extendable"] = E2
    # data
    rows = []; seen = set()
    for k in D.datasets():
        raw = D.load(k, "raw"); cid = raw["meta"]["control_arm_id"]
        if cid in seen: continue
        seen.add(cid); rows.append((k, raw))
    # E3 size
    cone_arms = ["GLYNN13", "CRAN_mexico", "AMJ14_2"]
    pb_arms = ["RTF10", "BIL14", "KCG97_1"]
    E3 = []
    for k, raw in rows:
        if k not in cone_arms + pb_arms: continue
        n = np.array(raw["n0"], float); J = raw["J"]; N = int(n.sum()); rng = np.random.default_rng(sd(k, "size"))
        if k in cone_arms:
            q0 = cone_mle(n); q0 = q0 / q0.sum(); ps = []
            for _ in range(50):
                x = rng.multinomial(N, q0).astype(float); ps.append(chi2.sf(lr(x, cone_mle(x, iters=3000)), J))
            E3.append(dict(key=k, test="cone", n=N, reps=50, rate05=float(np.mean(np.array(ps) <= 0.05)), rate_holm_single=float(np.mean(np.array(ps) <= 0.05 / 28))))
        else:
            q0 = pb_mle(n, rng); ps = []
            for _ in range(50):
                x = rng.multinomial(N, q0).astype(float); ps.append(chi2.sf(lr(x, pb_mle(x, rng, starts=6)), J))
            E3.append(dict(key=k, test="pb", n=N, reps=50, rate05=float(np.mean(np.array(ps) <= 0.05)), rate_holm_single=float(np.mean(np.array(ps) <= 0.05 / 28))))
    out["E3_size"] = E3
    # E4 variance ratio CI
    E4 = []
    for k, raw in rows:
        n = np.array(raw["n0"]); J = raw["J"]; N = int(n.sum()); y = np.arange(J + 1)
        bs = np.random.default_rng(sd(k, "vr")).multinomial(N, n / N, size=4000) / N
        mu = bs @ y; vr = (bs @ y ** 2 - mu ** 2) / (mu * (1 - mu / J))
        E4.append(dict(key=k, lo=float(np.quantile(vr, .025)), hi=float(np.quantile(vr, .975))))
    out["E4_var_ratio_ci"] = E4
    out["E4_n_ci_below_1"] = int(sum(r["hi"] < 1 for r in E4))
    # E5 treated arms
    E5 = []
    for k in D.datasets():
        raw = D.load(k, "raw"); n = np.array(raw["n1"], float); J1 = raw["J"] + 1
        rng = np.random.default_rng(sd(k, "treated"))
        L = lr(n, pb_mle(n, rng)); E5.append(dict(key=k, lr=L, p=float(chi2.sf(L, J1))))
    h = holm([r["p"] for r in E5])
    for r, a in zip(E5, h): r["holm"] = bool(a)
    out["E5_treated"] = E5; out["E5_n_holm"] = int(h.sum())
    run.save("shape_check2.json", out)
    print(json.dumps(out["E1_fixed_count"])); [print(r["N"], round(r["var_ratio"], 3), r["kl_to_cone_per_resp"], r["n_for_expected_LR_at_crit"]) for r in E2]
    [print(r) for r in E3]; print("E4", out["E4_n_ci_below_1"], [r["key"] for r in E4 if r["hi"] < 1]); print("E5", out["E5_n_holm"], [r["key"] for r in E5 if r["holm"]])
