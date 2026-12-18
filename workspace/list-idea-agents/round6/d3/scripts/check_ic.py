"""Checks for Theorem 1 / Corollaries 2-4 (d3). Run: python3 check_ic.py"""
import sys, os, json
from fractions import Fraction as Fr
from math import comb
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D3 = os.path.dirname(HERE)
PIPE = os.path.join(os.path.dirname(D3), "sandbox/fields/list_experiments/pipeline")
sys.path.insert(0, PIPE)
from runstamp import Run

def post(q, pi):
    """truthful posterior mu(r) on r=0..len(q); None where R has no mass"""
    K = len(q); out = []
    for r in range(K + 1):
        h = pi * (q[r - 1] if r >= 1 else 0); n = (1 - pi) * (q[r] if r < K else 0)
        out.append(None if h + n == 0 else h / (h + n))
    return out

def dplus(q, pi):
    m = post(q, pi); return max(m[c + 1] - m[c] for c in range(len(q)) if q[c] > 0)

def dminus(q, pi):
    m = post(q, pi); return max(m[c] - m[c + 1] for c in range(len(q)) if q[c] > 0)

def var(q):
    c = np.arange(len(q)); q = np.asarray(q, float); mu = (c * q).sum(); return float(((c - mu) ** 2 * q).sum())

def binom(N1, pi):
    return [comb(N1, k) * pi ** k * (1 - pi) ** (N1 - k) for k in range(N1 + 1)]

with Run(__file__, seed=20261218, root=os.path.join(D3, "results")) as run:
    res = {}
    # 1. exact equality case, rational arithmetic
    ex = []
    for N in range(1, 9):
        for pi in [Fr(1, 10), Fr(1, 3), Fr(1, 2), Fr(7, 9)]:
            q = binom(N - 1, pi)
            m = post(q, pi)
            lin = all(m[r] == Fr(r, N) for r in range(N + 1))
            v = sum(Fr(k) ** 2 * q[k] for k in range(N)) - sum(Fr(k) * q[k] for k in range(N)) ** 2
            bound = pi * (1 - pi) * (1 - Fr(1, N)) / Fr(1, N)
            ex.append(dict(N=N, pi=str(pi), posterior_linear=lin, var_equals_bound=(v == bound), dminus_le0=dminus(q, pi) <= 0))
    res["exact_equality"] = dict(cases=len(ex), all_ok=all(e["posterior_linear"] and e["var_equals_bound"] and e["dminus_le0"] for e in ex))
    # 2. random designs: bound never violated (Dirichlet on {0..J}, sparse supports with gaps, wide/unbounded truncated)
    rng = np.random.default_rng(20261218)
    worst, n, viol, viol_c2 = np.inf, 0, 0, 0
    for it in range(20000):
        J = int(rng.integers(1, 15)); pi = float(rng.uniform(0.01, 0.99))
        q = rng.dirichlet(np.full(J + 1, float(rng.choice([0.2, 1, 5]))))
        if it % 3 == 0:  # random gaps
            q = q * (rng.random(J + 1) < 0.6); q = q if q.sum() > 0 else np.eye(J + 1)[0]; q = q / q.sum()
        dp = dplus(list(q), pi); b = pi * (1 - pi) * (1 - dp) / dp
        slack = var(q) - b; worst = min(worst, slack); n += 1; viol += slack < -1e-9
        viol_c2 += dp < 1 / (J + 1) - 1e-12
    for fam in ["poisson", "negbin", "geom"]:
        for par in np.linspace(0.3, 30, 60):
            for pi in [0.05, 0.2, 0.5, 0.8]:
                k = np.arange(400)
                if fam == "poisson":
                    from scipy.stats import poisson; q = poisson.pmf(k, par)
                elif fam == "negbin":
                    from scipy.stats import nbinom; q = nbinom.pmf(k, 3, 3 / (3 + par))
                else:
                    s = par / (1 + par); q = (1 - s) * s ** k
                q = q / q.sum(); q[q < 1e-300] = 0
                dp = dplus(list(q), pi); b = pi * (1 - pi) * (1 - dp) / dp
                slack = var(q) - b; worst = min(worst, slack); n += 1; viol += slack < -1e-7
    res["random_designs"] = dict(n=n, violations_theorem1=int(viol), violations_cor2=int(viol_c2), min_slack=worst)
    # 3. Corollary 2 by optimisation: minimise D+ over q on {0..J} (softmax param), compare with 1/(J+1)
    from scipy.optimize import minimize
    opt = []
    for J in [1, 2, 3, 4, 6]:
        for pi in [0.1, 0.3, 0.6]:
            best = None
            for s in range(6):
                x0 = rng.normal(size=J + 1)
                f = lambda x: dplus(list(np.exp(x - x.max()) / np.exp(x - x.max()).sum()), pi)
                r = minimize(f, x0, method="Nelder-Mead", options=dict(maxiter=6000, xatol=1e-10, fatol=1e-12))
                best = r if best is None or r.fun < best.fun else best
            qs = np.exp(best.x - best.x.max()); qs /= qs.sum()
            opt.append(dict(J=J, pi=pi, min_Dplus=best.fun, bound=1 / (J + 1),
                            tv_to_binomial=0.5 * float(np.abs(qs - np.array(binom(J, pi))).sum())))
    res["cor2_optimisation"] = opt
    # 4. Corollary 3: correlated C and T, random joint designs
    v3 = 0
    for it in range(5000):
        J = int(rng.integers(1, 10)); pi = float(rng.uniform(0.02, 0.98))
        q0 = rng.dirichlet(np.ones(J + 1)); q1 = rng.dirichlet(np.ones(J + 1))
        h = np.r_[0, pi * q1]; nn = np.r_[(1 - pi) * q0, 0]; m = h / np.where(h + nn > 0, h + nn, 1)
        dp = max(m[c + 1] - m[c] for c in range(J + 1) if q1[c] > 0 or q0[c] > 0)
        c = np.arange(J + 1); EC = pi * (c * q1).sum() + (1 - pi) * (c * q0).sum()
        covTC = pi * ((c * q1).sum() - EC); r = np.arange(J + 2); pr = h + nn
        varR = (r ** 2 * pr).sum() - (r * pr).sum() ** 2; covTR = pi * (1 - pi) + covTC
        v3 += covTR > dp * varR + 1e-9
    res["cor3_correlated"] = dict(n=5000, violations=int(v3))
    # 5. Corollary 4: geometric vs binomial at equal Var(C)
    c4 = []
    for pi in [0.05, 0.1, 0.2, 0.4]:
        for V in [0.5, 1.0, 2.0, 4.0]:
            s = ((2 * V + 1) - np.sqrt(4 * V + 1)) / (2 * V)  # s/(1-s)^2 = V
            m = pi / (pi + (1 - pi) * s)
            c4.append(dict(pi=pi, var=V, geometric_Dplus=m, best_possible_Dplus=pi * (1 - pi) / (V + pi * (1 - pi)),
                           ratio=m / (pi * (1 - pi) / (V + pi * (1 - pi)))))
    res["cor4_geometric_vs_frontier"] = c4
    run.save("check_ic.json", res)
    print(json.dumps({k: (v if k not in ("cor2_optimisation", "cor4_geometric_vs_frontier") else v) for k, v in res.items()}, indent=0, default=float)[:3500])
    print("stamp", run.stamp)
