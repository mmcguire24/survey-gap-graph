"""Refuter r3: independent tests of B3-1 headlines.
Every LP here keeps NoDesignEffect, NoLiars and NoFalseConfessions (nothing relaxed).

T1  re-enumerate the 65,536 single-arm channels with a null-space test (not the idea's rank test).
T2  implication 'identified => some holder-only report' for MULTI-ARM designs: control arm + two treated arms
    with non-revealing count coarsenings; exhaustive over pairs of partitions, J = 2..5.
T3  price of the escape: efficient asymptotic variance of the 3-arm design (control, top-merge, cyclic) vs the
    standard 2-arm count list, at an independent population law (control law of KCG97_1, pi = 0.3).
T4  own adversarial search of W >= exp(-J eps) over single-arm coarsenings (J = 2..5), own LP + random laws +
    local refinement, no clipping at -20, infeasible points re-solved instead of skipped.
T5  dataset medians over listdata.datasets() (0.110, 0.043, 0.87) recomputed, with the feasible-only variants.
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import linprog, minimize
from scipy.linalg import null_space

R4 = "/mnt/project-files/list-idea-agents/round4"
sys.path.insert(0, os.path.join(R4, "sandbox/fields/list_experiments/pipeline")); sys.path.insert(0, os.path.join(R4, "sandbox/bounds"))
import listdata as D, listlp as L, runstamp  # noqa


def ident_null(M, e):
    N = null_space(M)
    return N.shape[1] == 0 or np.max(np.abs(e @ N)) < 1e-9


# ---------------- T1
def t1():
    xs = list(itertools.product((0, 1), repeat=2)); cells = [(x, z) for x in xs for z in (0, 1)]
    e = np.array([z for _, z in cells], float)
    out = {}
    for name, g0 in {"item_vector": lambda x: xs.index(x), "count": lambda x: sum(x)}.items():
        C = np.zeros((len(set(g0(x) for x in xs)), 8))
        for i, (x, z) in enumerate(cells): C[g0(x), i] = 1
        ni = nir = nni = nninr = 0
        for g in itertools.product(range(4), repeat=8):
            T = np.zeros((4, 8)); T[list(g), range(8)] = 1; T = T[T.sum(1) > 0]
            ho = any(all(cells[i][1] == 1 for i in np.nonzero(r)[0]) for r in T)
            if ident_null(np.vstack([C, T]), e):
                ni += 1; nir += ho
            else:
                nni += 1; nninr += (not ho)
        out[name] = dict(identified=ni, identified_with_holder_only=nir, not_identified=nni,
                         not_identified_no_holder_only=nninr)
    return out


# ---------------- count-coarsening helpers (cells s_0..s_J, n_0..n_J)
def partitions(s):
    if not s:
        yield []; return
    f, r = s[0], s[1:]
    for p in partitions(r):
        for i in range(len(p)):
            yield p[:i] + [[f] + p[i]] + p[i + 1:]
        yield [[f]] + p


def rows_ctrl(J):
    M = np.zeros((J + 1, 2 * (J + 1)))
    for y in range(J + 1): M[y, y] = M[y, J + 1 + y] = 1
    return M


def rows_treat(J, blocks):
    M = np.zeros((len(blocks), 2 * (J + 1)))
    for b, B in enumerate(blocks):
        for y in range(J + 1):
            if y in B: M[b, J + 1 + y] = 1      # non-holder at y reports y
            if y + 1 in B: M[b, y] = 1          # holder at y reports y+1
    return M


def _ho_block(J, B):
    """block reachable by some holder and by no non-holder: non-holders report 0..J, holders 1..J+1."""
    reach_h = any(1 <= v <= J + 1 for v in B); reach_n = any(v <= J for v in B)
    return reach_h and not reach_n


def eps_indep(m, blocks):
    J = len(m) - 1; e = 0.0
    for B in blocks:
        h = sum(m[v - 1] for v in B if 1 <= v <= J + 1); nh = sum(m[v] for v in B if v <= J)
        if h > 0: e = max(e, np.inf if nh <= 0 else np.log(h / nh))
    return e


# ---------------- T2
def t2():
    out = []
    for J in (2, 3, 4, 5):
        e = np.r_[np.ones(J + 1), np.zeros(J + 1)]
        parts = [B for B in partitions(list(range(J + 2))) if not _any_ho(J, B)]
        single_ident = sum(ident_null(np.vstack([rows_ctrl(J), rows_treat(J, B)]), e) for B in parts)
        n_pairs = n_id = 0; example = None
        for i in range(len(parts)):
            for j in range(i + 1, len(parts)):
                n_pairs += 1
                M = np.vstack([rows_ctrl(J), rows_treat(J, parts[i]), rows_treat(J, parts[j])])
                if ident_null(M, e):
                    n_id += 1
                    if example is None: example = (parts[i], parts[j])
        top = [[v] for v in range(J)] + [[J, J + 1]]; cyc = [[0, J + 1]] + [[v] for v in range(1, J + 1)]
        tc = ident_null(np.vstack([rows_ctrl(J), rows_treat(J, top), rows_treat(J, cyc)]), e)
        out.append(dict(J=J, nonrevealing_partitions=len(parts), single_arm_identified=int(single_ident),
                        pairs=n_pairs, pairs_identified=n_id, first_example=example,
                        top_merge_plus_cyclic_identified=bool(tc),
                        top_merge_holder_only=_any_ho(J, top), cyclic_holder_only=_any_ho(J, cyc)))
    return out


def _any_ho(J, B):
    return any(_ho_block(J, b) for b in B)


# ---------------- T3: efficient variance of linear designs (multinomial arms)
def eff_var(theta, arms, J):
    """theta = [s_0..s_J, n_0..n_J] (sums to 1). arms: list of (share, matrix A_a mapping theta to cell probs).
    Minimum asymptotic n*Var over linear estimators sum_a c_a' p_a unbiased for pi on the simplex
    (c' A theta = e' theta + lambda 1' theta).  Solved as an equality-constrained QP via KKT."""
    e = np.r_[np.ones(J + 1), np.zeros(J + 1)]
    Sig, As = [], []
    for w, A in arms:
        p = A @ theta; S = (np.diag(p) - np.outer(p, p)) / w
        Sig.append(S); As.append(A)
    from scipy.linalg import block_diag
    S = block_diag(*Sig); A = np.vstack(As)                    # c has len = total cells
    one = np.ones(len(theta))
    # constraints: A' c - lambda*one = e   (unknowns c, lambda)
    k = A.shape[0]; d = len(theta)
    G = np.hstack([A.T, -one[:, None]])                         # d x (k+1)
    H = np.zeros((k + 1, k + 1)); H[:k, :k] = 2 * S
    KKT = np.block([[H, G.T], [G, np.zeros((d, d))]])
    rhs = np.r_[np.zeros(k + 1), e]
    sol = np.linalg.lstsq(KKT, rhs, rcond=None)[0]
    c = sol[:k]
    assert np.allclose(G @ sol[:k + 1], e, atol=1e-8)
    return float(c @ S @ c)


def t3():
    q0 = np.asarray(D.load("KCG97_1", "engine").q0); J = len(q0) - 1; pi = 0.3
    theta = np.r_[pi * q0, (1 - pi) * q0]
    C = rows_ctrl(J); full = rows_treat(J, [[v] for v in range(J + 2)])
    top = rows_treat(J, [[v] for v in range(J)] + [[J, J + 1]]); cyc = rows_treat(J, [[0, J + 1]] + [[v] for v in range(1, J + 1)])
    std = eff_var(theta, [(0.5, C), (0.5, full)], J)
    best3 = None
    for wc in np.linspace(0.1, 0.8, 71):
        for wt in np.linspace(0.05, 0.85, 81):
            wy = 1 - wc - wt
            if wy < 0.05: continue
            v = eff_var(theta, [(wc, C), (wt, top), (wy, cyc)], J)
            if best3 is None or v < best3[0]: best3 = (v, wc, wt, wy)
    thirds = eff_var(theta, [(1 / 3, C), (1 / 3, top), (1 / 3, cyc)], J)
    tb = [[v] for v in range(J)] + [[J, J + 1]]; cb = [[0, J + 1]] + [[v] for v in range(1, J + 1)]
    return dict(law="independent, control law of KCG97_1 (engine), pi=0.3", J=J,
                nvar_standard_5050_efficient=std, nvar_3arm_thirds=thirds, nvar_3arm_best=best3[0], best_shares=best3[1:],
                variance_ratio_best3_over_standard=best3[0] / std,
                eps_top=eps_indep(q0, tb), eps_cyclic=eps_indep(q0, cb),
                eps_3arm=max(eps_indep(q0, tb), eps_indep(q0, cb)), width_3arm=0.0,
                standard_eps="inf (ceiling holders revealed)")


# ---------------- T4: own frontier search, single-arm coarsenings
def width_lp(J, blocks, P):
    """P[y, z] joint law. Sharp width of pi under the coarsening, with control law known, NoDE/NoLiars/NoFC."""
    th = np.r_[P[:, 1], P[:, 0]]
    A = np.vstack([rows_ctrl(J), rows_treat(J, blocks)]); b = A @ th
    c = np.r_[np.ones(J + 1), np.zeros(J + 1)]
    v = []
    for s in (1, -1):
        r = linprog(s * c, A_eq=A, b_eq=b, bounds=[(0, None)] * len(th), method="highs")
        if r.status != 0:   # truth is feasible by construction: fall back to an interior-point solve
            r = linprog(s * c, A_eq=A, b_eq=b, bounds=[(0, None)] * len(th), method="highs-ipm")
        if r.status != 0:
            return None
        v.append(s * r.fun)
    return v[1] - v[0]


def t4(seed=3):
    rng = np.random.default_rng(seed); out = []
    for J, ndraw in ((2, 3000), (3, 1500), (4, 300), (5, 40)):
        parts = [B for B in partitions(list(range(J + 2))) if not _any_ho(J, B)]
        worst = (np.inf, None, None); fails = 0; npts = 0
        def score(m, B, pi):
            m = m / m.sum(); e = eps_indep(m, B)
            if not np.isfinite(e): return 50.0
            w = width_lp(J, B, np.c_[(1 - pi) * m, pi * m])
            if w is None: return np.nan
            return float(np.log(max(w, 1e-300)) + J * e)
        for B in parts:
            for _ in range(max(2, ndraw // len(parts))):
                kind = rng.integers(3)
                if kind == 0: m = rng.dirichlet(np.full(J + 1, rng.choice([0.05, 0.3, 1, 5])))
                elif kind == 1: m = rng.uniform(0.2, 5) ** np.arange(J + 1)
                else: m = np.exp(rng.normal(0, 4, J + 1))
                m = np.maximum(m / m.sum(), 1e-12); pi = rng.choice([0.05, 0.3, 0.7])
                s = score(m, B, pi); npts += 1
                if np.isnan(s): fails += 1; continue
                if s < worst[0]: worst = (s, B, m.tolist(), pi)
        # local refinement of the 5 worst-type starts around the current worst
        if worst[1] is not None:
            B, m0, pi = worst[1], np.array(worst[2]), worst[3]
            f = lambda t: (lambda v: 50.0 if np.isnan(v) else v)(score(np.exp(t - t.max()), B, pi))
            r = minimize(f, np.log(m0), method="Nelder-Mead", options=dict(maxiter=2000, xatol=1e-10, fatol=1e-12))
            if r.fun < worst[0]:
                mm = np.exp(r.x - r.x.max()); worst = (float(r.fun), B, (mm / mm.sum()).tolist(), pi)
        out.append(dict(J=J, partitions=len(parts), points=npts, lp_failures=fails, min_logW_plus_Jeps=worst[0],
                        argmin_partition=worst[1], argmin_m=worst[2], pi=worst[3]))
    return out


# ---------------- T5
def t5():
    rows = []
    for k in D.datasets():
        d = D.load(k, "engine"); q0, q1, J = np.asarray(d.q0), np.asarray(d.q1), d.J
        top = [[v] for v in range(J)] + [[J, J + 1]]; orb = [[0], list(range(1, J + 2))]
        def w(B):
            A = np.vstack([rows_ctrl(J), rows_treat(J, B)]); b = np.r_[q0, [sum(q1[v] for v in BB) for BB in B]]
            c = np.r_[np.ones(J + 1), np.zeros(J + 1)]; v = []
            for s in (1, -1):
                r = linprog(s * c, A_eq=A, b_eq=b, bounds=[(0, None)] * (2 * J + 2), method="highs")
                if r.status != 0: return None
                v.append(s * r.fun)
            return v[1] - v[0]
        rows.append(dict(key=k, q0J=float(q0[J]), q1top=float(q1[J + 1]), top_w=w(top), or_w=w(orb),
                         or_closed=float(1 - q0[0]),
                         bi_feasible=bool(L.bounds(d, L.blair_imai()).feasible)))
    med = lambda v: dict(n=len(v), median=float(np.median(v)), min=float(min(v)), max=float(max(v)))
    return dict(rows=rows,
                q0J_all=med([r["q0J"] for r in rows]),
                q0J_bi_feasible=med([r["q0J"] for r in rows if r["bi_feasible"]]),
                q1top_all=med([r["q1top"] for r in rows]),
                top_w_feasible=med([r["top_w"] for r in rows if r["top_w"] is not None]),
                or_w_feasible=med([r["or_w"] for r in rows if r["or_w"] is not None]),
                or_closed_all=med([r["or_closed"] for r in rows]),
                top_w_eq_q0J=sum(1 for r in rows if r["top_w"] is not None and abs(r["top_w"] - r["q0J"]) < 1e-6))


if __name__ == "__main__":
    with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=3, root=os.path.join(R4, "refute/r3/work/results")) as run:
        res = {}
        for nm, f in (("T5_medians", t5), ("T2_multiarm", t2), ("T3_price", t3), ("T4_frontier", t4), ("T1_enum", t1)):
            res[nm] = f(); run.save(nm + ".json", res[nm])
            print(nm, json.dumps(res[nm] if nm != "T5_medians" else {k: v for k, v in res[nm].items() if k != "rows"}, default=str)[:3000], flush=True)
