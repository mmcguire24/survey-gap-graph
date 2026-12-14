"""Second-agent re-run, round 4, claims C11-C16 (B1-PRIV, B1-SHAPE, B1-DBL). Own code, from the statements only."""
import os, sys, json, math
import numpy as np
from scipy import integrate, optimize
from scipy.optimize import linprog

SB = "/mnt/project-files/list-idea-agents/round4/sandbox"
sys.path.insert(0, SB + "/fields/list_experiments/pipeline")
import listdata as D
from runstamp import Run

LISTS = SB + "/bounds/data/lists.json"


def eps_int(q):
    q = np.asarray(q, float)
    return float(np.max(np.abs(np.log(q[:-1] / q[1:]))))


# ------------------------------------------------------------------ C11
def c11():
    out = {}
    for J in (3, 4, 5):
        q = [integrate.quad(lambda u, y=y: math.comb(J, y) * u**y * (1 - u)**(J - y), 0, 1)[0] for y in range(J + 1)]
        # item correlation: Cov = Var U, Var X = E U (1 - E U)
        EU = integrate.quad(lambda u: u, 0, 1)[0]; EU2 = integrate.quad(lambda u: u * u, 0, 1)[0]
        corr = (EU2 - EU**2) / (EU * (1 - EU))
        out[J] = dict(q=q, eps_int=eps_int(q), item_corr=corr)
    return out


# ------------------------------------------------------------------ C12
def c12(J=4, delta=0.15):
    y = np.arange(J + 1)

    def polytope(e):
        A, b = [], []
        for k in range(1, J + 1):
            r = np.zeros(J + 1); r[k - 1] = 1; r[k] = -math.exp(e); A.append(r); b.append(0)
            r = np.zeros(J + 1); r[k] = 1; r[k - 1] = -math.exp(e); A.append(r); b.append(0)
        for k in (0, J):
            r = np.zeros(J + 1); r[k] = 1; A.append(r); b.append(delta)
        return np.array(A), np.array(b)

    def excess(q):  # Var(Y) - mu (1 - mu/J): concave in q
        mu = y @ q
        return y**2 @ q - mu**2 - mu * (1 - mu / J)

    def lp_feasible(e):
        A, b = polytope(e)
        r = linprog(np.zeros(J + 1), A_ub=A, b_ub=b, A_eq=np.ones((1, J + 1)), b_eq=[1], bounds=[(0, None)] * (J + 1),
                    method="highs")
        return r.status == 0, (r.x if r.status == 0 else None)

    def max_excess(e):
        ok, x0 = lp_feasible(e)
        if not ok:
            return -np.inf, None
        A, b = polytope(e)
        cons = [dict(type="ineq", fun=lambda q: b - A @ q), dict(type="eq", fun=lambda q: q.sum() - 1)]
        r = optimize.minimize(lambda q: -excess(q), x0, constraints=cons, bounds=[(0, 1)] * (J + 1), method="SLSQP",
                              options=dict(ftol=1e-14, maxiter=500))
        return -r.fun, r.x

    def bisect(pred, lo=0.0, hi=3.0, it=60):
        for _ in range(it):
            m = (lo + hi) / 2
            lo, hi = (lo, m) if pred(m) else (m, hi)
        return hi

    e_lp = bisect(lambda e: lp_feasible(e)[0])
    e_var = bisect(lambda e: max_excess(e)[0] > 1e-12)
    f, q = max_excess(e_var)
    t = -1 + math.sqrt(1 + (1 / delta - 2))  # symmetric geometric law (d, dt, dt^2, dt, d)
    qs = np.array([delta, delta * t, delta * t * t, delta * t, delta])
    return dict(min_eps_with_overdispersion=e_var, min_eps_no_var_constraint=e_lp, closed_form_log_t=math.log(t),
                law_closed_form=qs.tolist(), excess_var_closed_form=float(excess(qs)),
                law_at_optimum=q.tolist(), excess_at_optimum=f, eps_check=eps_int(qs), log_J=math.log(J))


# ------------------------------------------------------------------ C13
def c13(B=4000, seeds=(11, 12, 13, 14, 15)):
    out = {}
    for k in ["AALL1", "AMJ14_2", "BIL14", "FGMR16_2", "RTF10"]:
        r = D.load(k, "raw"); J = r["J"]; n0 = np.array(r["n0"]); N = int(n0.sum()); y = np.arange(J + 1)

        def ratio(c):
            p = c / c.sum(axis=-1, keepdims=True)
            mu = p @ y; var = p @ y**2 - mu**2
            return var / (mu * (1 - mu / J))
        per = []
        for s in seeds:
            rng = np.random.default_rng([s, sum(map(ord, k))])
            R = ratio(rng.multinomial(N, n0 / N, size=B))
            per.append([float(np.quantile(R, 0.025)), float(np.quantile(R, 0.05))])
        per = np.array(per)
        out[k] = dict(J=J, n=N, point=float(ratio(n0.astype(float))), lower_2p5=per[:, 0].tolist(),
                      lower_5=per[:, 1].tolist(), mean_2p5=float(per[:, 0].mean()), sd_2p5_across_seeds=float(per[:, 0].std(ddof=1)),
                      mean_5=float(per[:, 1].mean()), sd_5_across_seeds=float(per[:, 1].std(ddof=1)))
    return out


# ------------------------------------------------------------------ C14
def c14(J=4):
    p = np.linspace(0, 1, 200001)
    m2 = math.comb(J, 2) * p**2 * (1 - p)**2
    # any mixture of Binomial(4,p) puts mass sum w_i m2(p_i) <= max_p m2(p) on 2; KL(delta_2 || m) = -log m(2)
    return dict(max_m2=float(m2.max()), argmax_p=float(p[m2.argmax()]), KL=float(-np.log(m2.max())), closed=-math.log(6 / 16))


# ------------------------------------------------------------------ double-list machinery
def dbl_maps(JA, JB):
    """cells x = (u(a,b), v(a,b)) a=0..JA, b=0..JB, u: Z=1, v: Z=0. Returns maps to M1 (T_A, C_B) and M2 (C_A, T_B)."""
    nA, nB = JA + 1, JB + 1
    nc = 2 * nA * nB
    iu = lambda a, b: a * nB + b
    iv = lambda a, b: nA * nB + a * nB + b
    A1 = np.zeros(((JA + 2) * nB, nc)); A2 = np.zeros((nA * (JB + 2), nc))
    for a in range(nA):
        for b in range(nB):
            A1[a * nB + b, iv(a, b)] += 1; A1[(a + 1) * nB + b, iu(a, b)] += 1
            A2[a * (JB + 2) + b, iv(a, b)] += 1; A2[a * (JB + 2) + b + 1, iu(a, b)] += 1
    return A1, A2, iu, iv


def c15():
    JA = JB = 1
    M1 = {(0, 0): .3, (0, 1): .125, (1, 0): .075, (1, 1): .25, (2, 0): .125, (2, 1): .125}
    M2 = {(0, 0): .3, (0, 1): .075, (0, 2): .125, (1, 0): .125, (1, 1): .25, (1, 2): .125}
    tot1 = [sum(v for (t, b), v in M1.items() if t + b == s) for s in range(4)]
    tot2 = [sum(v for (a, t), v in M2.items() if a + t == s) for s in range(4)]
    # recursion of Theorem 4: u(a, JB) = M2(a, JB+1); u(a, t-1) = u(a-1, t) + M2(a, t) - M1(a, t)
    u = {}
    for a in range(JA + 1):
        u[(a, JB)] = M2[(a, JB + 1)]
        for t in range(JB, 0, -1):
            u[(a, t - 1)] = u.get((a - 1, t), 0.0) + M2[(a, t)] - M1[(a, t)]
    v = {(t, b): M1[(t, b)] - u.get((t - 1, b), 0.0) for t in range(JA + 1) for b in range(JB + 1)}
    A1, A2, iu, iv = dbl_maps(JA, JB)
    m1 = np.array([M1[(t, b)] for t in range(JA + 2) for b in range(JB + 1)])
    m2 = np.array([M2[(a, t)] for a in range(JA + 1) for t in range(JB + 2)])
    A = np.vstack([A1, A2]); m = np.concatenate([m1, m2])
    sol, *_ = np.linalg.lstsq(A, m, rcond=None)
    lp = linprog(np.zeros(A.shape[1]), A_eq=A, b_eq=m, bounds=[(0, None)] * A.shape[1], method="highs")
    return dict(totals_group1=tot1, totals_group2=tot2, u={str(k): v_ for k, v_ in u.items()},
                v={str(k): x for k, x in v.items()}, u00=u[(0, 0)], direct_u00=M2[(0, 1)] - M1[(0, 1)],
                lstsq_u00=float(sol[iu(0, 0)]), lstsq_resid=float(np.abs(A @ sol - m).max()), rank=int(np.linalg.matrix_rank(A)),
                ncells=A.shape[1], nonneg_joint_LP_status=int(lp.status), nonneg_joint_LP_message=lp.message)


def c16(N=2000, seed=20261214, Nbig=20000):
    JA = JB = 3
    A1, A2, iu, iv = dbl_maps(JA, JB)
    A = np.vstack([A1, A2]); nc = A.shape[1]

    def run(n, sd):
        rng = np.random.default_rng(sd)
        valid = infeas = neg_cell = 0
        for _ in range(n):
            x = rng.dirichlet(0.7 * np.ones(nc))
            c = rng.integers(nc); x[c] -= rng.uniform(0.005, 0.03); x = x / x.sum()
            m = A @ x
            if m.min() < 0:
                continue
            valid += 1
            neg_cell += x.min() < 0
            lp = linprog(np.zeros(nc), A_eq=A, b_eq=m, bounds=[(0, None)] * nc, method="highs")
            infeas += lp.status == 2
        return valid, infeas, neg_cell
    v, i, nn = run(N, seed)
    vb, ib, nb = run(Nbig, seed + 1)
    p = ib / vb
    return dict(N=N, valid=v, infeasible=i, valid_with_negative_cell=nn, big_N=Nbig, big_valid=vb, big_infeasible=ib,
                big_rate_infeasible_given_valid=p, big_rate_se=math.sqrt(p * (1 - p) / vb), big_rate_valid=vb / Nbig,
                big_rate_valid_se=math.sqrt(vb / Nbig * (1 - vb / Nbig) / Nbig),
                claimed_rate=233 / 1328, claimed_valid_rate=1328 / 2000,
                rank=int(np.linalg.matrix_rank(A)), ncells=nc)


if __name__ == "__main__":
    with Run(__file__, data=[LISTS], seed=20261214) as run:
        res = dict(C11=c11(), C12=c12(), C13=c13(), C14=c14(), C15=c15(), C16=c16())
        run.save("b1_claims.json", res)
        print(json.dumps(res, indent=1, default=str))
        print("RUN", run.stamp)
