"""d1 Idea 2: calibration sandwich. Random calibrated masking designs (X ~ G unknown, Y|X,T ~ K_T(.|X), control arm sees X,
X independent of T): check primal (projection) == dual (max over estimating functions), and
I_known/4 <= I_unk(1/2) <= sup_lam I_unk <= I_known, I_unk(lam) <= lam*I_known. Also lists, OR-design closed form, sharpness,
and difference-in-means (needed when X,T dependent) against I_known."""
import sys, os, json
import numpy as np
from scipy.optimize import minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join("/mnt/project-files/list-idea-agents/round6", "sandbox", "fields", "list_experiments", "pipeline")); sys.path.insert(0, HERE)
from runstamp import Run
from finfo import geom, list_channel, I_known, I_star

def design_mats(K0, K1, G, pi):
    A = (1 - pi) * K0 + pi * K1            # k x m, columns sum to 1
    g = A @ G; d = (K1 - K0) @ G
    return A, g, d

def I_unk_primal(K0, K1, G, pi, lam):
    A, g, d = design_mats(K0, K1, G, pi); m = len(G)
    keep = g > 0; A2, g2, d2 = A[keep], g[keep], d[keep]
    B = np.vstack([np.eye(m - 1), -np.ones((1, m - 1))])
    AB = A2 @ B
    H = lam * AB.T @ (AB / g2[:, None]) + (1 - lam) * B.T @ (B / G[:, None])
    b = lam * AB.T @ (d2 / g2)
    return float(lam * d2 @ (d2 / g2) - b @ np.linalg.solve(H, b))

def I_unk_dual(K0, K1, G, pi, lam):
    A, g, d = design_mats(K0, K1, G, pi)
    Sg = np.diag(g) - np.outer(g, g); SG = np.diag(G) - np.outer(G, G)
    M = Sg / lam + A @ SG @ A.T / (1 - lam)
    return float(d @ np.linalg.pinv(M, rcond=1e-12) @ d)

def I_known_gen(K0, K1, G, pi):
    A, g, d = design_mats(K0, K1, G, pi); k = g > 0
    return float(np.sum(d[k] ** 2 / g[k]))

def sup_lam(K0, K1, G, pi):
    r = minimize_scalar(lambda l: -I_unk_primal(K0, K1, G, pi, l), bounds=(1e-4, 1 - 1e-4), method="bounded",
                        options={"xatol": 1e-7})
    return -r.fun, r.x

def list_K(J):
    K0 = np.zeros((J + 2, J + 1)); K1 = np.zeros((J + 2, J + 1))
    for x in range(J + 1): K0[x, x] = 1; K1[x + 1, x] = 1
    return K0, K1

def rand_stoch(rng, k, m, sparse=False):
    K = rng.exponential(size=(k, m))
    if sparse: K *= rng.random((k, m)) < 0.6
    K[rng.integers(k, size=m), np.arange(m)] += 1e-3
    return K / K.sum(0)

with Run(__file__, seed=20261218, root="/mnt/project-files/list-idea-agents/round6/refute/r1/results") as run:
    rng = np.random.default_rng(20261218)
    out = {"random_designs": {}, "lists": {}, "or_design": {}, "sharpness": {}, "dim_dependent": {}}
    # 1. random general designs
    n = 0; worst = dict(primal_dual=0.0, low_half=np.inf, sup_over_known=0.0, lam_bound=0.0)
    for it in range(3000):
        m = rng.integers(2, 6); k = rng.integers(2, 7)
        K0 = rand_stoch(rng, k, m, sparse=it % 2 == 0); K1 = rand_stoch(rng, k, m, sparse=it % 3 == 0)
        G = rng.dirichlet(np.ones(m) * rng.choice([0.3, 1, 3])) + 1e-9; G /= G.sum()
        pi = rng.uniform(0.001, 0.999); lam = rng.uniform(0.02, 0.98)
        Ik = I_known_gen(K0, K1, G, pi)
        if Ik < 1e-8: continue
        p = I_unk_primal(K0, K1, G, pi, lam); dd = I_unk_dual(K0, K1, G, pi, lam)
        h = I_unk_primal(K0, K1, G, pi, 0.5)
        worst["primal_dual"] = max(worst["primal_dual"], abs(p - dd) / Ik)
        worst["low_half"] = min(worst["low_half"], h / Ik)
        worst["lam_bound"] = max(worst["lam_bound"], p / (lam * Ik))
        if it % 10 == 0:
            s, _ = sup_lam(K0, K1, G, pi); worst["sup_over_known"] = max(worst["sup_over_known"], s / Ik)
        n += 1
    out["random_designs"] = dict(n_designs=n, **worst)
    # 2. lists: geometric and random f, grid of pi
    rows = []
    for J in range(1, 9):
        for trial in range(12):
            f = geom(J, rng.uniform(0.15, 0.95)) if trial < 6 else rng.dirichlet(np.ones(J + 1))
            K0, K1 = list_K(J)
            for pi in [1e-3, 0.02, 0.1, 0.3, 0.5, 0.8, 0.97]:
                Ik = I_known_gen(K0, K1, f, pi); h = I_unk_primal(K0, K1, f, pi, 0.5); s, ls = sup_lam(K0, K1, f, pi)
                rows.append(dict(J=J, geometric=trial < 6, pi=pi, half_ratio=h / Ik, sup_ratio=s / Ik, lam_opt=ls))
    out["lists"] = dict(n_cases=len(rows), min_half_ratio=min(r["half_ratio"] for r in rows),
                        min_sup_ratio=min(r["sup_ratio"] for r in rows), max_sup_ratio=max(r["sup_ratio"] for r in rows))
    # 3. OR design closed form: Y = W or T, W~Bern(theta); K0 = identity on {0,1}, K1 = all to 1
    K0 = np.eye(2); K1 = np.array([[0, 0], [1, 1.0]]); errs = []
    for theta in [0.1, 0.3, 0.6, 0.9]:
        for pi in [1e-4, 0.05, 0.3, 0.7]:
            G = np.array([1 - theta, theta]); q = theta + pi * (1 - theta)
            s, _ = sup_lam(K0, K1, G, pi)
            cf = (1 - theta) / ((1 - pi) * (np.sqrt(q) + np.sqrt((1 - pi) * theta)) ** 2)
            ratio_cf = 1 / (1 + np.sqrt((1 - pi) * theta / q)) ** 2
            errs.append(dict(theta=theta, pi=pi, sup=s, closed_form=cf, rel_err=abs(s - cf) / cf,
                             ratio=s / I_known_gen(K0, K1, G, pi), ratio_closed_form=ratio_cf,
                             known_equals_Istar=abs(I_known_gen(K0, K1, G, pi) - I_star(-np.log(theta), 0.0, pi))))
    out["or_design"] = dict(cases=errs, max_rel_err=max(e["rel_err"] for e in errs),
                            max_known_vs_Istar=max(e["known_equals_Istar"] for e in errs))
    # 4. sharpness: ratio -> 1/4 (OR design, pi -> 0); ratio -> 1 (list with revealing mass, pi -> 0)
    G = np.array([0.5, 0.5])
    out["sharpness"]["or_pi_to_0"] = [(pi, sup_lam(K0, K1, G, pi)[0] / I_known_gen(K0, K1, G, pi)) for pi in [1e-2, 1e-4, 1e-6]]
    K0l, K1l = list_K(3); f = geom(3, 0.5)
    out["sharpness"]["list_pi_to_0"] = [(pi, sup_lam(K0l, K1l, f, pi)[0] / I_known_gen(K0l, K1l, f, pi)) for pi in [1e-2, 1e-4, 1e-6]]
    out["sharpness"]["geom_list_J_large_pi_small"] = [(J, pi, sup_lam(*list_K(J), geom(J, 0.3), pi)[0] /
                                                       I_known_gen(*list_K(J), geom(J, 0.3), pi)) for J, pi in [(6, 1e-3), (12, 1e-4), (20, 1e-5)]]
    # 5. difference in means (efficient if X,T jointly unrestricted) vs I_known (independence, known f)
    dm = []
    for J in [2, 4, 8]:
        for r in [0.3, 0.6, 0.9]:
            f = geom(J, r); x = np.arange(J + 1)
            for pi in [0.01, 0.1, 0.3]:
                g = np.r_[f, 0] * (1 - pi) + np.r_[0, f] * pi; y = np.arange(J + 2)
                vg = g @ y ** 2 - (g @ y) ** 2; vf = f @ x ** 2 - (f @ x) ** 2
                Idm = 1 / (np.sqrt(vg) + np.sqrt(vf)) ** 2
                K0, K1 = list_K(J)
                dm.append(dict(J=J, r=r, pi=pi, dim_over_known=Idm / I_known_gen(K0, K1, f, pi),
                               dim_over_unk_sup=Idm / sup_lam(K0, K1, f, pi)[0]))
    out["dim_dependent"] = dict(cases=dm, min_dim_over_known=min(c["dim_over_known"] for c in dm))
    run.save("results.json", out)
    print(json.dumps({k: (v if k != "lists" else v) for k, v in out.items() if k not in ("or_design", "dim_dependent")}, indent=1, default=float))
    print("or max_rel_err", out["or_design"]["max_rel_err"], "known==I*", out["or_design"]["max_known_vs_Istar"])
    print("dim min over known", out["dim_dependent"]["min_dim_over_known"])
    print(run.stamp)
