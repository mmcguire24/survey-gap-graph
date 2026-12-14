"""Idea B1-PRIV: Newton's inequalities bound the interior privacy of any list of independent control items.

Theorem (proved in NOTES.md): if the control count is a sum of J independent binary items (Poisson-binomial),
eps_int(q) = max_{1<=y<=J} |log q(y-1)/q(y)| >= log J, with equality iff Binomial(J, 1/2).

This script (all numbers in ideas.json come from one run of it):
 A. checks the bound on random Poisson-binomial draws (J = 2..8);
 B. computes the privacy frontier eps*(delta) = min eps_int s.t. max(q(0), q(J)) <= delta, over (i) all
    control-count distributions (dependent items allowed; LP + bisection) and (ii) Poisson-binomial ones
    (independent items; multistart SLSQP), J = 3, 4, 5;
 C. audits the distinct control arms of listdata.datasets(): point estimate of (eps_int, delta) and a bootstrap
    check of whether the arm lies in the region no independent-item list can reach (eps_int < eps_PB(delta));
 D. size check of C's rule under nulls on the Poisson-binomial frontier.
"""
import os, sys, json
import numpy as np
from scipy.optimize import linprog, minimize

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "..", "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE); sys.path.insert(0, HERE)
import listdata as D  # noqa
from runstamp import Run  # noqa
import shapes as S  # noqa

ROOT = os.path.abspath(os.path.join(HERE, "..", "results"))
LISTS = os.path.join(PIPE, "..", "..", "..", "bounds", "data", "lists.json")


def eps_all(J, delta, lo=0.0, hi=20.0):
    """min eps_int over all distributions on 0..J with q(0), q(J) <= delta (bisection on LP feasibility)."""
    def feas(e):
        k = np.exp(e)
        A, b = [], []
        for y in range(1, J + 1):
            r = np.zeros(J + 1); r[y - 1] = 1; r[y] = -k; A.append(r); b.append(0)
            r = np.zeros(J + 1); r[y] = 1; r[y - 1] = -k; A.append(r); b.append(0)
        for y in (0, J):
            r = np.zeros(J + 1); r[y] = 1; A.append(r); b.append(delta)
        res = linprog(np.zeros(J + 1), A_ub=np.array(A), b_ub=b, A_eq=np.ones((1, J + 1)), b_eq=[1],
                      bounds=[(1e-12, None)] * (J + 1), method="highs")
        return res.status == 0
    if feas(lo):
        return 0.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if feas(mid) else (mid, hi)
    return hi


def eps_pb(J, delta, starts=40, seed=0):
    """min eps_int over Poisson-binomial(J) with q(0), q(J) <= delta; returns (eps, p)."""
    if delta >= 2.0 ** -J:
        return float(np.log(J)), np.full(J, 0.5)
    rng = np.random.default_rng(seed)
    def lq(x):
        return np.log(np.clip(S.pb_pmf(x[:J]), 1e-300, None))
    cons = []
    for y in range(1, J + 1):
        cons.append({"type": "ineq", "fun": lambda x, y=y: x[J] - (lq(x)[y - 1] - lq(x)[y])})
        cons.append({"type": "ineq", "fun": lambda x, y=y: x[J] + (lq(x)[y - 1] - lq(x)[y])})
    cons.append({"type": "ineq", "fun": lambda x: np.log(delta) - lq(x)[0]})
    cons.append({"type": "ineq", "fun": lambda x: np.log(delta) - lq(x)[J]})
    best = (np.inf, None)
    for s in range(starts):
        p0 = rng.uniform(0.05, 0.95, J)
        x0 = np.r_[p0, S.eps_int(S.pb_pmf(p0)) + 1]
        r = minimize(lambda x: x[J], x0, method="SLSQP", constraints=cons,
                     bounds=[(1e-6, 1 - 1e-6)] * J + [(0, 50)], options={"maxiter": 500, "ftol": 1e-10})
        p = r.x[:J]; q = S.pb_pmf(p)
        if r.success and q[0] <= delta * (1 + 1e-6) and q[J] <= delta * (1 + 1e-6):
            e = S.eps_int(q)
            if e < best[0]:
                best = (e, p)
    return best


def main():
    with Run(__file__, data=[LISTS], seed=20261213, root=ROOT) as run:
        rng = np.random.default_rng(20261213)
        # A. random check of the theorem
        A = {}
        for J in range(2, 9):
            P = rng.uniform(0, 1, (100000, J)) ** rng.choice([0.3, 1, 3], (100000, 1))
            ratios = np.array([S.eps_int(S.pb_pmf(p)) / np.log(J) for p in P])
            A[J] = dict(draws=len(P), min_ratio=float(ratios.min()), share_below_1=float((ratios < 1 - 1e-9).mean()))
        run.save("A_theorem_check.json", A)

        # B. frontiers
        B = {}
        grids = {}
        for J in (3, 4, 5):
            deltas = np.unique(np.r_[np.geomspace(1e-3, 2.0 ** -J, 40), [0.15, 0.2, 0.3]])
            rows = []
            for dl in deltas:
                ea = eps_all(J, dl)
                ep, p = eps_pb(J, dl)
                rows.append(dict(delta=float(dl), eps_all=ea, eps_pb=float(ep),
                                 p_pb=None if p is None else [float(x) for x in p]))
            B[J] = rows
            grids[J] = (np.array([r["delta"] for r in rows]), np.array([r["eps_pb"] for r in rows]))
        run.save("B_frontiers.json", B)

        def eps_pb_interp(J, dl):
            d, e = grids[J]
            if dl >= 2.0 ** -J:
                return float(np.log(J))
            if dl < d[0]:
                return float(eps_pb(J, dl)[0])
            return float(np.interp(np.log(dl), np.log(d), e))   # frontier is decreasing in delta

        # C. audit of distinct control arms
        C = []
        seen = set()
        Bboot = 2000
        for k in D.datasets():
            raw = D.load(k, coordinate="raw")
            cid = raw["meta"]["control_arm_id"]
            if cid in seen:
                continue
            seen.add(cid)
            J = raw["J"]; n = np.array(raw["n0"], int); N = n.sum(); q = n / N
            e, dl = S.eps_int(q), max(q[0], q[J])
            draws = rng.multinomial(N, q, size=Bboot) / N
            gaps = np.array([S.eps_int(x) - eps_pb_interp(J, max(x[0], x[J])) for x in draws])
            gaps = np.where(np.isfinite(gaps), gaps, 50.0)
            C.append(dict(key=k, control_arm_id=cid, J=J, n=int(N), eps_int=e, delta=float(dl),
                          eps_pb_at_delta=eps_pb_interp(J, dl), eps_all_at_delta=eps_all(J, dl), logJ=float(np.log(J)),
                          gap=e - eps_pb_interp(J, dl), gap_q95=float(np.quantile(gaps, 0.95)),
                          share_boot_below_frontier=float((gaps < 0).mean()),
                          beats_independence_95=bool(np.quantile(gaps, 0.95) < 0)))
        run.save("C_audit.json", C)

        # D. size of the C rule under Poisson-binomial nulls on the frontier at each arm's delta
        Dsize = []
        for row in C:
            J, N = row["J"], row["n"]
            dl = min(row["delta"], 0.999)
            ep, p = eps_pb(J, max(dl, 1e-3))
            q0 = S.pb_pmf(p)
            rej = 0; reps = 200
            for r in range(reps):
                x = rng.multinomial(N, q0) / N
                dr = rng.multinomial(N, x, size=400) / N
                g = np.array([S.eps_int(z) - eps_pb_interp(J, max(z[0], z[J])) for z in dr])
                g = np.where(np.isfinite(g), g, 50.0)
                rej += np.quantile(g, 0.95) < 0
            Dsize.append(dict(key=row["key"], null_p=[float(v) for v in p], reps=reps, rejection_rate=rej / reps))
        run.save("D_size.json", Dsize)

        summ = dict(n_control_arms=len(C), n_datasets=len(D.datasets()),
                    beats_independence_95=[r["key"] for r in C if r["beats_independence_95"]],
                    point_below_frontier=[r["key"] for r in C if r["gap"] < 0],
                    max_null_rejection=max(r["rejection_rate"] for r in Dsize),
                    mean_null_rejection=float(np.mean([r["rejection_rate"] for r in Dsize])),
                    theorem_min_ratio=min(v["min_ratio"] for v in A.values()))
        run.save("summary.json", summ)
        print(json.dumps(summ, indent=1)); print(run.stamp)


if __name__ == "__main__":
    main()
