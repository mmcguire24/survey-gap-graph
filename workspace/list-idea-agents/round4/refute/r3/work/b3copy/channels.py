"""Idea B3-1: reporting channels for a list (group testing view).

A respondent's 'pool' is X (control-item answers) plus the sensitive answer Z. A design reports R = g(X, Z) in the
treated arm and R0 = g0(X) in the control arm. Count list: g = sum. Group test: g = OR. Top-coding, binning,
crosswise (XOR) and weighted sums are other channels. Under randomization, no design effect and no liars/false
confessions, with the joint law of (X, Z) unrestricted (control items may depend on the trait):

Part A (exhaustive check of the theorem on small alphabets):
  (i)  pi is identified at every interior law  <=>  1{z=1} = a(g0(x)) + b(g(x,z)) for some a, b
  (ii) identified  =>  some treated report is given only by holders (a holder-only report: full revelation)
Part B (31 datasets): sharp prevalence bounds for every coarsening (set partition) of the treated count
  {0..J+1}; width of the cheapest coarsening that reveals no holder vs the control ceiling share q0[J];
  the OR (group test) channel; and a check that the uncoarsened LP reproduces the engine.
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
R4 = "/mnt/project-files/list-idea-agents/round4"
PIPE = os.path.join(R4, "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE); sys.path.insert(0, os.path.join(R4, "sandbox", "bounds"))
import listdata as D, runstamp, listlp as L  # noqa: E402


def identified(M, e):
    return np.linalg.matrix_rank(np.vstack([M, e]), tol=1e-9) == np.linalg.matrix_rank(M, tol=1e-9)


def part_a():
    xs = list(itertools.product((0, 1), repeat=2))           # J = 2 control items, X in {0,1}^2
    cells = [(x, z) for x in xs for z in (0, 1)]
    e = np.array([z for _, z in cells], float)
    g0s = {"identity(LISTIT-like)": lambda x: xs.index(x), "count": lambda x: sum(x)}
    out = {}
    for name, g0 in g0s.items():
        c_rows = {}
        for i, (x, z) in enumerate(cells):
            c_rows.setdefault(g0(x), np.zeros(len(cells)))[i] = 1
        C = np.array(list(c_rows.values()))
        n_id = n_id_reveal = n_notid = n_notid_noreveal = 0
        n_total = 0
        for g in itertools.product(range(4), repeat=len(cells)):
            n_total += 1
            T = np.zeros((4, len(cells)))
            for i, r in enumerate(g):
                T[r, i] = 1
            T = T[T.sum(1) > 0]
            M = np.vstack([C, T])
            holder_only = any(all(cells[i][1] == 1 for i in np.where(row)[0]) for row in T)
            if identified(M, e):
                n_id += 1; n_id_reveal += holder_only
            else:
                n_notid += 1; n_notid_noreveal += (not holder_only)
        out[name] = dict(channels=n_total, identified=n_id, identified_with_holder_only_report=n_id_reveal,
                         not_identified=n_notid, not_identified_without_holder_only_report=n_notid_noreveal)
    # named channels with J = 3 count, control reports the count
    J = 3
    named = {"count (standard list)": lambda y, z: y + z, "OR (group test)": lambda y, z: int(y + z >= 1),
             "top-coded at J": lambda y, z: min(y + z, J), "crosswise-like parity": lambda y, z: (y + z) % 2,
             "weighted 2z+y": lambda y, z: y + 2 * z}
    cells3 = [(y, z) for y in range(J + 1) for z in (0, 1)]
    e3 = np.array([z for _, z in cells3], float)
    C3 = np.array([[1.0 if c[0] == y else 0.0 for c in cells3] for y in range(J + 1)])
    named_out = {}
    for nm, g in named.items():
        reps = sorted(set(g(y, z) for y, z in cells3))
        T3 = np.array([[1.0 if g(*c) == r else 0.0 for c in cells3] for r in reps])
        ho = any(all(cells3[i][1] == 1 for i in np.where(row)[0]) for row in T3)
        named_out[nm] = dict(identified=bool(identified(np.vstack([C3, T3]), e3)), holder_only_report=bool(ho))
    out["named_channels_J3"] = named_out
    return out


def partitions(s):
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def coarse_bounds(q0, q1, blocks):
    """Sharp bounds on pi = sum_y s_y with s_y = P(Y0=y, Z=1), n_y = P(Y0=y, Z=0), when treated counts are only
    seen through the partition `blocks` of {0..J+1}. Returns (lo, hi) or None if infeasible."""
    J = len(q0) - 1
    nv = 2 * (J + 1)                       # x = [s_0..s_J, n_0..n_J]
    A, b = [], []
    for y in range(J + 1):
        row = np.zeros(nv); row[y] = 1; row[J + 1 + y] = 1; A.append(row); b.append(q0[y])
    for B in blocks:
        row = np.zeros(nv)
        for y in range(J + 1):
            if y in B: row[J + 1 + y] += 1          # non-holder with Y0=y reports y
            if y + 1 in B: row[y] += 1              # holder with Y0=y reports y+1
        A.append(row); b.append(sum(q1[v] for v in B))
    A, b = np.array(A), np.array(b)
    c = np.r_[np.ones(J + 1), np.zeros(J + 1)]
    out = []
    for sgn in (1, -1):
        r = linprog(sgn * c, A_eq=A, b_eq=b, bounds=[(0, None)] * nv, method="highs")
        if r.status == 2:
            return None
        if r.status != 0:
            raise RuntimeError(r.message)
        out.append(sgn * r.fun)
    return tuple(out)


def closed_width(q0, blocks):
    """Population width at interior points: sum of q0[y] over y with y and y+1 in the same block."""
    where = {v: i for i, B in enumerate(blocks) for v in B}
    J = len(q0) - 1
    return float(sum(q0[y] for y in range(J + 1) if where[y] == where[y + 1]))


def population_check(J=3, ndraw=200, seed=7):
    """Draw interior joint laws P(Y0=y, Z=z), compute the true q0, q1, and compare LP width with closed form for
    every partition (population identification, no sampling)."""
    rng = np.random.default_rng(seed)
    parts = list(partitions(list(range(J + 2))))
    worst = 0.0; n = 0; contains = True
    for _ in range(ndraw):
        P = rng.dirichlet(np.ones(2 * (J + 1))).reshape(J + 1, 2)    # P[y, z]
        q0 = P.sum(1); q1 = np.zeros(J + 2)
        for y in range(J + 1):
            q1[y] += P[y, 0]; q1[y + 1] += P[y, 1]
        pi = P[:, 1].sum()
        for B in parts:
            lo, hi = coarse_bounds(q0, q1, B)
            contains &= (lo - 1e-9 <= pi <= hi + 1e-9)
            # closed form is a lower bound on the width; equal when no bound constraint binds
            worst = max(worst, closed_width(q0, B) - (hi - lo)); n += 1
    return dict(draws=ndraw, partitions=len(parts), checks=n, truth_always_inside=bool(contains),
                max_closed_minus_lp=worst)


def part_b():
    rows = []
    for key in D.datasets():
        d = D.load(key, coordinate="engine")
        q0, q1, J = np.asarray(d.q0), np.asarray(d.q1), d.J
        eng = L.bounds(d, [L.NoDesignEffect(), L.NoLiars(), L.NoFalseConfessions()])
        full = coarse_bounds(q0, q1, [[v] for v in range(J + 2)])
        top = [[v] for v in range(J)] + [[J, J + 1]]
        tb = coarse_bounds(q0, q1, top)
        orb = coarse_bounds(q0, q1, [[0], list(range(1, J + 2))])
        # cheapest coarsening with no holder-only report (J+1 not alone), by closed-form width and by LP
        best_cf, best_lp = None, None
        for B in partitions(list(range(J + 2))):
            if [J + 1] in B:
                continue
            cw = closed_width(q0, B)
            if best_cf is None or cw < best_cf[0]:
                best_cf = (cw, B)
            lb = coarse_bounds(q0, q1, B)
            if lb is not None and (best_lp is None or lb[1] - lb[0] < best_lp[0]):
                best_lp = (lb[1] - lb[0], B)
        rows.append(dict(key=key, J=J, dim=d.dim, q0_ceiling=float(q0[J]), q0_floor=float(q0[0]),
                         treated_revealed_share=float(q1[J + 1]),
                         engine_feasible=bool(eng.feasible), engine_lo=eng.lower if eng.feasible else None,
                         engine_hi=eng.upper if eng.feasible else None, my_full=full,
                         topcoded=tb, topcoded_width=None if tb is None else tb[1] - tb[0],
                         OR=orb, OR_width=None if orb is None else orb[1] - orb[0], OR_closed=float(1 - q0[0]),
                         min_nonrevealing_closed=best_cf[0], min_nonrevealing_closed_partition=best_cf[1],
                         min_nonrevealing_lp=None if best_lp is None else best_lp[0],
                         min_nonrevealing_lp_partition=None if best_lp is None else best_lp[1]))
    return rows


def eps_indep(m, blocks):
    """Largest holder log likelihood ratio over reports when the control count is independent of the trait with
    law m (pi cancels). inf if some report is holder-only."""
    J = len(m) - 1; e = 0.0
    for B in blocks:
        h = sum(m[v - 1] for v in B if 1 <= v <= J + 1)
        nh = sum(m[v] for v in B if v <= J)
        if h > 0:
            e = max(e, np.inf if nh <= 0 else np.log(h / nh))
    return e


def width_indep(m, blocks, pi=0.3):
    J = len(m) - 1
    P = np.c_[m * (1 - pi), m * pi]
    q1 = np.zeros(J + 2)
    for y in range(J + 1):
        q1[y] += P[y, 0]; q1[y + 1] += P[y, 1]
    b = coarse_bounds(m, q1, blocks)
    return None if b is None else b[1] - b[0]


def frontier_search(J, starts=6, seed=11):
    """Adversarial search: for every partition with no holder-only report, minimise log W + J*eps over control laws
    m (softmax parametrised, Nelder-Mead from random starts), at independent laws. The conjecture W >= exp(-J eps)
    holds if the minimum stays >= 0."""
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed)
    parts = [B for B in partitions(list(range(J + 2))) if [J + 1] not in B]
    worst = (np.inf, None, None)
    for B in parts:
        def f(th):
            m = np.exp(np.clip(th - th.max(), -20, 0)); m /= m.sum()
            e = eps_indep(m, B)
            if not np.isfinite(e):
                return 50.0
            w = width_indep(m, B)
            if w is None:          # LP numerically infeasible at an extreme law: skip the point
                return 50.0
            return np.log(max(w, 1e-300)) + J * e
        for _ in range(starts):
            th0 = rng.normal(0, 2, J + 1)
            r = minimize(f, th0, method="Nelder-Mead", options=dict(maxiter=600, xatol=1e-6, fatol=1e-9))
            if r.fun < worst[0]:
                m = np.exp(r.x - r.x.max()); m /= m.sum()
                worst = (float(r.fun), B, m.tolist())
    return dict(J=J, partitions=len(parts), starts=starts, min_logW_plus_Jeps=worst[0], argmin_partition=worst[1],
                argmin_m=worst[2])


def dataset_channels(nboot=400, seed=5):
    """Per dataset: width (sharp, no independence) and eps (at the independent law with the observed control
    distribution) for the three canonical non-revealing channels; bootstrap percentile interval for the widths."""
    rng = np.random.default_rng(seed)
    out = []
    for key in D.datasets():
        d = D.load(key, coordinate="engine"); J = d.J
        q0, q1 = np.asarray(d.q0), np.asarray(d.q1)
        raw = D.load(key, coordinate="raw"); n0, n1 = int(sum(raw["n0"])), int(sum(raw["n1"]))
        chans = {"top_merge": [[v] for v in range(J)] + [[J, J + 1]],
                 "cyclic": [[0, J + 1]] + [[v] for v in range(1, J + 1)],
                 "OR_group_test": [[0], list(range(1, J + 2))]}
        rec = dict(key=key, J=J, n0=n0, n1=n1, treated_revealed_share=float(q1[J + 1]))
        for nm, B in chans.items():
            b = coarse_bounds(q0, q1, B)
            w = None if b is None else b[1] - b[0]
            bw = []
            for _ in range(nboot):
                a0 = rng.multinomial(n0, q0) / n0; a1 = rng.multinomial(n1, q1) / n1
                bb = coarse_bounds(a0, a1, B)
                if bb is not None:
                    bw.append(bb[1] - bb[0])
            e = eps_indep(q0, B)
            rec[nm] = dict(width=w, bounds=b, eps=e, frontier=float(np.exp(-J * e)),
                           boot_feasible=len(bw), boot_q025=float(np.quantile(bw, .025)) if bw else None,
                           boot_q975=float(np.quantile(bw, .975)) if bw else None)
        out.append(rec)
    return out


if __name__ == "__main__":
    root = os.path.join(R4, "refute", "r3", "work", "results")
    with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=7, root=root) as run:
        a = part_a(); run.save("partA_theorem_check.json", a)
        pc = population_check(); run.save("population_check.json", pc)
        b = part_b(); run.save("partB_datasets.json", b)
        def med(v):
            v = [x for x in v if x is not None]; return dict(n=len(v), median=float(np.median(v)), min=float(min(v)), max=float(max(v)))
        summ = dict(
            n_datasets=len(b),
            engine_match=sum(1 for r in b if r["engine_feasible"] and r["my_full"] and abs(r["engine_lo"] - r["my_full"][0]) < 1e-6 and abs(r["engine_hi"] - r["my_full"][1]) < 1e-6),
            engine_feasible=sum(r["engine_feasible"] for r in b),
            my_full_feasible=sum(r["my_full"] is not None for r in b),
            topcoded_feasible=sum(r["topcoded"] is not None for r in b),
            q0_ceiling=med([r["q0_ceiling"] for r in b]),
            treated_revealed_share=med([r["treated_revealed_share"] for r in b]),
            topcoded_width=med([r["topcoded_width"] for r in b]),
            topcoded_width_equals_q0J=sum(1 for r in b if r["topcoded_width"] is not None and abs(r["topcoded_width"] - r["q0_ceiling"]) < 1e-6),
            OR_width=med([r["OR_width"] for r in b]),
            min_nonrevealing_closed_is_topmerge=sum(1 for r in b if abs(r["min_nonrevealing_closed"] - r["q0_ceiling"]) < 1e-12),
            min_nonrevealing_lp=med([r["min_nonrevealing_lp"] for r in b]),
            min_nonrevealing_lp_lt_q0J=[(r["key"], r["min_nonrevealing_lp"], r["q0_ceiling"], r["min_nonrevealing_lp_partition"]) for r in b if r["min_nonrevealing_lp"] is not None and r["min_nonrevealing_lp"] < r["q0_ceiling"] - 1e-6])
        run.save("summary.json", summ)
        fr = [frontier_search(J, starts=(6 if J < 4 else 3)) for J in (2, 3, 4)]; run.save("frontier_search.json", fr)
        dc = dataset_channels(); run.save("dataset_channels.json", dc)
        print(json.dumps(fr, indent=1))
        print(json.dumps(a, indent=1)); print(json.dumps(pc, indent=1)); print(json.dumps(summ, indent=1, default=str))
