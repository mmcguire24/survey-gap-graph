"""Theorem 1 check: Cramer-Rao bound for tau in the crossed list x intervention design (A1, A3, per-person
C(1)=C(0)) equals Var_Q1/pi11 + Var_Q0/pi01 and does not depend on pi10, pi00.
Part 1 exact (sympy, rational interior points, symbolic allocations) for J=1,2.
Part 2 numeric over random interior points J=1..6 (incl. near-boundary type shares) and random allocations."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); D4 = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(D4, "..", "sandbox", "fields", "list_experiments", "pipeline"))
from runstamp import Run
import numpy as np, sympy as sp

def model(J, p, q1, q0, lib):
    P = list(p)
    def Q(q):
        return [ (P[y]*(1-q[y]) if y <= J else 0) + (P[y-1]*q[y-1] if y >= 1 else 0) for y in range(J+2)]
    return P, Q(q1), Q(q0)

def exact_case(J, seed):
    rng = np.random.default_rng(seed)
    pv = rng.integers(1, 9, J+1); pv = [sp.Rational(int(x), int(pv.sum())) for x in pv]
    q1v = [sp.Rational(int(rng.integers(1, 9)), 10) for _ in range(J+1)]
    q0v = [sp.Rational(int(rng.integers(1, 9)), 10) for _ in range(J+1)]
    ps = sp.symbols(f"p0:{J}"); a = sp.symbols(f"a0:{J+1}"); c = sp.symbols(f"c0:{J+1}")
    p = list(ps) + [1 - sum(ps)]
    th = list(ps) + list(a) + list(c)
    P, Q1, Q0 = model(J, p, a, c, sp)
    pi11, pi01, pi10, pi00 = sp.symbols("pi11 pi01 pi10 pi00", positive=True)
    at = dict(zip(th, pv[:J] + q1v + q0v))
    def info(r, w):
        M = sp.zeros(len(th))
        for ry in r:
            if ry == 0: continue
            g = sp.Matrix([sp.diff(ry, t) for t in th]).subs(at)
            M += w * g * g.T / ry.subs(at)
        return M
    I = info(Q1, pi11) + info(Q0, pi01) + info(P, pi10 + pi00)   # P1 = P0 = P pooled
    tau = sum(p[j]*(a[j]-c[j]) for j in range(J+1))
    g = sp.Matrix([sp.diff(tau, t) for t in th]).subs(at)
    crb = sp.simplify((g.T * I.inv() * g)[0])
    def var(r):
        r = [x.subs(at) for x in r]; m = sum(y*r[y] for y in range(len(r)))
        return sum((y-m)**2*r[y] for y in range(len(r)))
    target = var(Q1)/pi11 + var(Q0)/pi01
    tauv = tau.subs(at)
    return dict(J=J, tau=str(tauv), crb=str(crb), target=str(sp.simplify(target)),
                equal=bool(sp.simplify(crb - target) == 0),
                free_of_control_arms=not (crb.has(pi10) or crb.has(pi00)))

def num_case(J, rng, near_boundary):
    p = rng.dirichlet(np.ones(J+1)); q1 = rng.uniform(0.05, 0.95, J+1); q0 = rng.uniform(0.05, 0.95, J+1)
    if near_boundary:
        k = rng.integers(0, J+1); q1[k] = 1e-4; q0[(k+1) % (J+1)] = 1 - 1e-4
    th = np.concatenate([p[:J], q1, q0])
    def obs(th):
        pp = np.append(th[:J], 1 - th[:J].sum()); a = th[J:2*J+1]; c = th[2*J+1:]
        P, Q1, Q0 = model(J, pp, a, c, np)
        return np.array(P), np.array(Q1), np.array(Q0), float(pp @ (a - c))
    h = 1e-6; k = len(th)
    jac = {n: np.zeros((len(r), k)) for n, r in zip("PAB", obs(th)[:3])}
    gt = np.zeros(k)
    for i in range(k):
        e = np.zeros(k); e[i] = h
        up, dn = obs(th+e), obs(th-e)
        for n, j in zip("PAB", range(3)):
            jac[n][:, i] = (up[j]-dn[j])/(2*h)
        gt[i] = (up[3]-dn[3])/(2*h)
    P, Q1, Q0, tau = obs(th)
    pis = rng.dirichlet(np.ones(4))
    out = []
    for scale in (1.0, 0.1, 10.0):   # vary control-arm shares, keep treated-list shares
        w = {"A": pis[0], "B": pis[1], "P": scale*(pis[2]+pis[3])}
        I = sum(w[n]*(jac[n].T @ np.diag(1/r) @ jac[n]) for n, r in zip("PAB", (P, Q1, Q0)))
        out.append(float(gt @ np.linalg.solve(I, gt)))
    v = lambda r: float(((np.arange(len(r)) - np.arange(len(r)) @ r)**2) @ r)
    target = v(Q1)/pis[0] + v(Q0)/pis[1]
    return max(abs(x/target - 1) for x in out)

with Run(__file__, seed=20261218, root=os.path.join(D4, "results")) as run:
    ex = [exact_case(1, 1), exact_case(2, 2), exact_case(2, 3)]
    rng = np.random.default_rng(20261218)
    errs = {}
    for J in range(1, 7):
        for nb in (False, True):
            errs[f"J{J}_{'near_boundary' if nb else 'interior'}"] = max(num_case(J, rng, nb) for _ in range(25))
    res = dict(exact=ex, numeric_max_rel_error=errs, n_numeric_cases=6*2*25)
    run.save("thm1_check.json", res)
    print(json.dumps(res, indent=1))
