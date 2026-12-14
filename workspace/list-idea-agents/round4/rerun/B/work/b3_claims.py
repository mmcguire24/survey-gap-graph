"""Second-agent re-run, round 4, claims C17-C20 (B3-1 merged-report arms, B3-2 factorial). Own code, statements only.
Assumptions throughout: randomization, no design effect, no liars, no false confessions (nothing relaxed)."""
import os, sys, json, math, itertools
import numpy as np
from scipy.optimize import linprog

SB = "/mnt/project-files/list-idea-agents/round4/sandbox"
sys.path.insert(0, SB + "/fields/list_experiments/pipeline")
import listdata as D
from runstamp import Run

LISTS = SB + "/bounds/data/lists.json"


def treated_map(J):
    """cells x = (s_0..s_J, n_0..n_J), s: Z=1, n: Z=0. Row t of T gives P(T=t), T = Y0 + Z, t = 0..J+1."""
    T = np.zeros((J + 2, 2 * J + 2))
    for y in range(J + 1):
        T[y + 1, y] = 1; T[y, J + 1 + y] = 1
    C = np.zeros((J + 1, 2 * J + 2))
    for y in range(J + 1):
        C[y, y] = 1; C[y, J + 1 + y] = 1
    return C, T


def merge(T, blocks):
    return np.array([T[list(b)].sum(axis=0) for b in blocks])


def top_blocks(J):
    return [[t] for t in range(J)] + [[J, J + 1]]


def cyc_blocks(J):
    return [[0, J + 1]] + [[t] for t in range(1, J + 1)]


# ------------------------------------------------------------------ C17
def c17(nlaw=200, seed=17):
    rng = np.random.default_rng(seed)
    out = {}
    for J in range(2, 6):
        C, T = treated_map(J)
        Atop, Acyc = merge(T, top_blocks(J)), merge(T, cyc_blocks(J))
        A = np.vstack([C, Atop, Acyc])
        g = np.r_[np.ones(J + 1), np.zeros(J + 1)]
        # recovery vector c with c'A = g (pi in the row space)
        c, *_ = np.linalg.lstsq(A.T, g, rcond=None)
        row_resid = float(np.abs(A.T @ c - g).max())
        errs = []
        for _ in range(nlaw):
            x = rng.dirichlet(np.ones(2 * J + 2))
            errs.append(abs(c @ (A @ x) - g @ x))
        # holder-only report: a report row with no non-holder cell
        holder_only = {name: [i for i, r in enumerate(M) if r[J + 1:].sum() == 0 and r[:J + 1].sum() > 0]
                       for name, M in (("top", Atop), ("cyclic", Acyc))}
        # each arm alone: is pi identified?
        alone = {}
        for name, M in (("top", Atop), ("cyclic", Acyc)):
            Aa = np.vstack([C, M]); ca, *_ = np.linalg.lstsq(Aa.T, g, rcond=None)
            alone[name] = bool(np.abs(Aa.T @ ca - g).max() < 1e-9)
        out[J] = dict(rank=int(np.linalg.matrix_rank(A)), ncells=2 * J + 2, rowspace_resid=row_resid,
                      max_abs_err=float(max(errs)), holder_only_reports=holder_only, identified_with_one_arm_alone=alone)
    return out


# ------------------------------------------------------------------ efficient variance
def nvar(arms, w, x, g):
    """n Var of the efficient estimator of g'x: arms = list of report matrices (rows = report probs), shares w."""
    keep = x > 0
    xs, gs = x[keep], g[keep]
    k = keep.sum()
    I = np.zeros((k, k))
    for M, wa in zip(arms, w):
        if wa <= 0:
            continue
        Mk = M[:, keep]; p = Mk @ xs; pos = p > 1e-300
        I += wa * Mk[pos].T @ (Mk[pos] / p[pos, None])
    # tangent space of the simplex (sum-zero directions)
    B = np.linalg.svd(np.ones((1, k)))[2][1:].T
    G = B.T @ I @ B
    h = B.T @ gs
    sol = np.linalg.lstsq(G, h, rcond=None)[0]
    if np.abs(G @ sol - h).max() > 1e-8 * max(1, np.abs(h).max()):
        return np.inf
    return float(h @ sol)


def c18(pi=0.3, step=0.01, coord="engine"):
    rows = {}
    for key in D.datasets():
        d = D.load(key, "engine")
        J = d.J; m = d.q0
        x = np.r_[pi * m, (1 - pi) * m]; g = np.r_[np.ones(J + 1), np.zeros(J + 1)]
        C, T = treated_map(J)
        y = np.arange(J + 1); t = np.arange(J + 2)
        base = nvar([C, T], [.5, .5], x, g)
        dim_var = 2 * ((y**2) @ m - (y @ m)**2) + 2 * ((t**2) @ (T @ x) - (t @ (T @ x))**2)
        Atop, Acyc = merge(T, top_blocks(J)), merge(T, cyc_blocks(J))
        best = (np.inf, None)
        grid = np.arange(step, 1, step)
        for w0 in grid:
            for w1 in grid:
                w2 = 1 - w0 - w1
                if w2 < step - 1e-12:
                    continue
                v = nvar([C, Atop, Acyc], [w0, w1, w2], x, g)
                if v < best[0]:
                    best = (v, (round(w0, 4), round(w1, 4), round(w2, 4)))
        rows[key] = dict(J=J, nvar_count_5050=base, dim_formula=float(dim_var), nvar_three_arm=best[0], alloc=best[1],
                         ratio=best[0] / base, zero_control_cells=int((m == 0).sum()))
    r = np.array([v["ratio"] for v in rows.values()])
    return dict(per_dataset=rows, median=float(np.median(r)), min=float(r.min()), max=float(r.max()),
                n_ratio_gt_1=int((r > 1).sum()), n=len(r))


# ------------------------------------------------------------------ C19
def lp_width(q0, q1, blocks):
    J = len(q0) - 1
    C, T = treated_map(J)
    M = merge(T, blocks)
    A = np.vstack([C, M]); b = np.r_[q0, [q1[list(bl)].sum() for bl in blocks]]
    g = np.r_[np.ones(J + 1), np.zeros(J + 1)]
    lo = linprog(g, A_eq=A, b_eq=b, bounds=[(0, None)] * (2 * J + 2), method="highs")
    hi = linprog(-g, A_eq=A, b_eq=b, bounds=[(0, None)] * (2 * J + 2), method="highs")
    if lo.status != 0 or hi.status != 0:
        return None
    return dict(lo=lo.fun, hi=-hi.fun, width=-hi.fun - lo.fun)


def c19():
    rows = {}
    for key in D.datasets():
        d = D.load(key, "engine"); J = d.J
        top = lp_width(d.q0, d.q1, top_blocks(J)); cyc = lp_width(d.q0, d.q1, cyc_blocks(J))
        full = lp_width(d.q0, d.q1, [[t] for t in range(J + 2)])
        rows[key] = dict(top=top, cyclic=cyc, full_count_feasible=full is not None)
    both = [k for k, v in rows.items() if v["top"] and v["cyclic"]]
    cyc_smaller = [k for k in both if rows[k]["cyclic"]["width"] < rows[k]["top"]["width"] - 1e-9]
    return dict(per_dataset=rows, both_feasible=len(both), cyclic_smaller=cyc_smaller, n_cyclic_smaller=len(cyc_smaller),
                top_feasible=sum(1 for v in rows.values() if v["top"]), cyclic_feasible=sum(1 for v in rows.values() if v["cyclic"]))


# ------------------------------------------------------------------ C20
def bi_opt(s0, sk):
    """Blair-Imai: control share w0, item arms wk, minimise sum_k (s0/w0 + sk/wk) (variances s), w0 + sum wk = 1.
    Lagrange: w0 ∝ sqrt(K s0), wk ∝ sqrt(sk)."""
    K = len(sk)
    a = np.r_[math.sqrt(K * s0), np.sqrt(sk)]
    w = a / a.sum()
    per = [s0 / w[0] + sk[k] / w[k + 1] for k in range(K)]
    return w, per


def c20():
    eq = {}
    for K in (2, 3, 4):
        w, per = bi_opt(1.0, np.ones(K))
        fact = 2**K * 2  # control and one-item cells each 1/2^K of n
        # brute check of the allocation on a grid (K=2)
        eq[K] = dict(bi_per_item=per[0], closed=(1 + math.sqrt(K))**2, factorial_per_item=fact, ratio=per[0] / fact,
                     closed_ratio=(1 + math.sqrt(K))**2 / 2**(K + 1))
    # numerical check of the BI optimum for K = 2 on a fine grid
    gw = np.linspace(0.001, 0.998, 998)
    best = min(((1 / a + 1 / b) + (1 / a + 1 / (1 - a - b)), a, b) for a in gw for b in gw if 1 - a - b > 0.0005)
    eq["grid_K2_total"] = best[0] / 2
    real = {}
    pairs = [("AALL1", "AALL2"), ("KCG97_1", "KCG97_2"), ("MPY14_1", "MPY14_2")]
    for a, b in pairs:
        da, db = D.load(a, "engine"), D.load(b, "engine")
        assert np.allclose(da.q0, db.q0)
        J = da.J
        var = lambda q: float(np.arange(len(q))**2 @ q - (np.arange(len(q)) @ q)**2)
        s0, sA, sB = var(da.q0), var(da.q1), var(db.q1)
        w, per = bi_opt(s0, np.array([sA, sB]))
        factA, factB = 4 * (s0 + sA), 4 * (s0 + sB)
        # alternative: allocation optimal for item A alone among 3 arms with the B arm fixed at its BI share? report also
        # the ratio of totals
        real[a] = dict(var_control=s0, var_A=sA, var_B=sB, alloc=w.tolist(), ratio_item_A=per[0] / factA,
                       ratio_item_B=per[1] / factB, ratio_total=(per[0] + per[1]) / (factA + factB))
    return dict(equal_variances=eq, real=real)


if __name__ == "__main__":
    with Run(__file__, data=[LISTS], seed=17) as run:
        res = dict(C17=c17(), C19=c19(), C20=c20(), C18=c18())
        run.save("b3_claims.json", res)
        print(json.dumps({k: v for k, v in res.items() if k != "C18"}, indent=1, default=str)[:12000])
        print(json.dumps({k: res["C18"][k] for k in ("median", "min", "max", "n_ratio_gt_1", "n")}))
        for k, v in res["C18"]["per_dataset"].items():
            print(k, v["J"], round(v["ratio"], 4), v["alloc"], round(v["nvar_count_5050"], 4), round(v["dim_formula"], 4), v["zero_control_cells"])
        print("RUN", run.stamp)
