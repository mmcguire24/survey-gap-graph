"""Refuter r3, B3-1 second batch (the first batch is b31_refute.py, run 20261213T212751452201Z-b2689e4d).
Every LP keeps NoDesignEffect, NoLiars, NoFalseConfessions, except (b), which relaxes liars ALONE (ceiling liars,
NoDesignEffect and NoFalseConfessions kept), as in the idea's own equivalence claim.

(a) closed forms of Theorem 2 vs LP on random interior laws: top merge W = q0[J]; OR W = 1 - q0[0];
    cyclic W = (J+1)(min_y s_y + min_y n_y).  J = 2..5.
(b) 'top merge is observationally equivalent to ceiling liars': engine bounds under
    [NoDesignEffect, NoFalseConfessions, LiarsOnlyAt([J])] on the MERGED counts (q1[J] += q1[J+1]) vs q0[J];
    and the same ceiling-liar bound on the FIELDED counts (the comparator as the headline words it).
(c) 'cyclic is the cheapest non-revealing coarsening in 9 of 31': recount with one valuation rule; placebo null
    with INDEPENDENT seeds per list (artefact_check.placebo_split reuses one seed across lists: known bug).
(d) design level: control arm + two treated arms, each a count coarsening with no holder-only report.
    Constructive recovery of pi for control + top-merge + cyclic at random interior laws, and the smallest
    design eps (max over arms of the holder log likelihood ratio at the independent law) among identified pairs.
(e) does the single-arm width at an independent law depend on pi? (the idea fixed pi = 0.3 in its search)
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b31_refute import (partitions, rows_ctrl, rows_treat, _any_ho, eps_indep, ident_null,  # noqa
                        D, L, runstamp, R4)


def lp_width(A, b, J):
    c = np.r_[np.ones(J + 1), np.zeros(J + 1)]; v = []
    for s in (1, -1):
        r = linprog(s * c, A_eq=A, b_eq=b, bounds=[(0, None)] * (2 * J + 2), method="highs")
        if r.status != 0:
            return None
        v.append(s * r.fun)
    return v[1] - v[0]


def width_data(q0, q1, B):
    J = len(q0) - 1
    A = np.vstack([rows_ctrl(J), rows_treat(J, B)]); b = np.r_[q0, [sum(q1[v] for v in BB) for BB in B]]
    return lp_width(A, b, J)


def top(J): return [[v] for v in range(J)] + [[J, J + 1]]
def cyc(J): return [[0, J + 1]] + [[v] for v in range(1, J + 1)]
def orc(J): return [[0], list(range(1, J + 2))]


def law_to_q(P):
    J = P.shape[0] - 1; q0 = P.sum(1); q1 = np.zeros(J + 2)
    for y in range(J + 1):
        q1[y] += P[y, 0]; q1[y + 1] += P[y, 1]
    return q0, q1


# (a)
def part_a(seed=1, ndraw=300):
    rng = np.random.default_rng(seed); out = []
    for J in (2, 3, 4, 5):
        err = dict(top=0.0, OR=0.0, cyclic=0.0); n = 0
        for _ in range(ndraw):
            P = rng.dirichlet(np.full(2 * (J + 1), rng.choice([0.3, 1.0, 3.0]))).reshape(J + 1, 2)
            P = np.maximum(P, 1e-6); P /= P.sum()
            q0, q1 = law_to_q(P); s, nn = P[:, 1], P[:, 0]
            for nm, B, cf in (("top", top(J), q0[J]), ("OR", orc(J), 1 - q0[0]),
                              ("cyclic", cyc(J), (J + 1) * (s.min() + nn.min()))):
                w = width_data(q0, q1, B)
                err[nm] = max(err[nm], abs(w - cf)); n += 1
        out.append(dict(J=J, laws=ndraw, max_abs_err=err))
    return out


# (b)
def part_b():
    rows = []
    for k in D.datasets():
        d = D.load(k, "engine"); J = d.J
        raw = D.load(k, "raw")
        n0 = np.asarray(raw["n0"], float); n1 = np.asarray(raw["n1"], float)
        if not d.affirmative:      # engine coordinates: mirror the 'no'-coded counts (checked in ka.py)
            n0, n1 = n0[::-1], n1[::-1]
        m1 = n1.copy(); m1[J] += m1[J + 1]; m1[J + 1] = 0
        dm = L.ListData(J, n0.tolist(), m1.tolist(), True, k + "/merged")
        A = [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarsOnlyAt([J])]
        rm = L.bounds(dm, A); rf = L.bounds(d, A)
        q0 = np.asarray(d.q0)
        rows.append(dict(key=k, q0J=float(q0[J]),
                         liar_width_merged=(rm.upper - rm.lower) if rm.feasible else None,
                         liar_width_fielded=(rf.upper - rf.lower) if rf.feasible else None,
                         topmerge_lp=width_data(q0, np.asarray(d.q1), top(J))))
    mer = [r for r in rows if r["liar_width_merged"] is not None]
    fie = [r for r in rows if r["liar_width_fielded"] is not None]
    return dict(rows=rows,
                merged_feasible=len(mer),
                merged_equal_q0J=sum(abs(r["liar_width_merged"] - r["q0J"]) < 1e-6 for r in mer),
                fielded_feasible=len(fie),
                fielded_narrower_than_q0J=sum(r["liar_width_fielded"] < r["q0J"] - 1e-6 for r in fie),
                fielded_median_width=float(np.median([r["liar_width_fielded"] for r in fie])),
                q0J_median_same_sets=float(np.median([r["q0J"] for r in fie])))


# (c)
def cheapest(q0, q1):
    J = len(q0) - 1
    best = None
    for B in partitions(list(range(J + 2))):
        if _any_ho(J, B):
            continue
        w = width_data(q0, q1, B)
        if w is not None and (best is None or w < best[0] - 1e-12):
            best = (w, B)
    return best


def classify(q0, q1):
    J = len(q0) - 1
    wt = width_data(q0, q1, top(J)); wc = width_data(q0, q1, cyc(J))
    best = cheapest(q0, q1)
    cyc_best = best is not None and sorted(map(sorted, best[1])) == sorted(map(sorted, cyc(J)))
    return dict(top_lp=wt, cyc_lp=wc, best=None if best is None else best[0],
                idea_rule=bool(cyc_best and best[0] < q0[J] - 1e-6),          # LP min vs closed form q0[J]
                both_feasible=wt is not None and wc is not None,
                both_rule=bool(wt is not None and wc is not None and wc < wt - 1e-6 and cyc_best))


def indep_placebo(key, ss):
    raw = D.load(key, "raw"); n0 = np.asarray(raw["n0"], int)
    people = np.repeat(np.arange(len(n0)), n0); rng = np.random.default_rng(ss)
    rng.shuffle(people); h = len(people) // 2
    a = np.bincount(people[:h], minlength=len(n0)); b = np.bincount(people[h:], minlength=len(n0))
    return a / a.sum(), np.r_[b, 0] / b.sum()


def part_c(reps=10, seed=2024):
    real = {}
    for k in D.datasets():
        d = D.load(k, "engine"); real[k] = classify(np.asarray(d.q0), np.asarray(d.q1))
    root = np.random.SeedSequence(seed)
    kids = root.spawn(len(D.datasets()))
    pl = dict(n=0, idea_rule=0, both_feasible=0, both_rule=0)
    for i, k in enumerate(D.datasets()):
        for ss in kids[i].spawn(reps):
            q0, q1 = indep_placebo(k, ss)
            c = classify(q0, q1)
            pl["n"] += 1; pl["idea_rule"] += c["idea_rule"]; pl["both_feasible"] += c["both_feasible"]
            pl["both_rule"] += c["both_rule"]
    return dict(real=real,
                real_idea_rule=sum(v["idea_rule"] for v in real.values()),
                real_both_feasible=sum(v["both_feasible"] for v in real.values()),
                real_both_rule=sum(v["both_rule"] for v in real.values()),
                real_idea_rule_but_top_infeasible=[k for k, v in real.items() if v["idea_rule"] and v["top_lp"] is None],
                placebo=pl, placebo_note="independent SeedSequence per dataset and rep; placebo pi = 0")


# (d)
def part_d(seed=4):
    rng = np.random.default_rng(seed); out = {}
    # constructive recovery for control + top-merge + cyclic
    rec = []
    for J in (2, 3, 4, 5):
        worst = 0.0
        for _ in range(200):
            P = rng.dirichlet(np.ones(2 * (J + 1))).reshape(J + 1, 2)
            th = np.r_[P[:, 1], P[:, 0]]
            M = np.vstack([rows_ctrl(J), rows_treat(J, top(J)), rows_treat(J, cyc(J))])
            obs = M @ th
            # pi = e'theta; identified => e = M' c for some c  (with sum-to-one row added)
            e = np.r_[np.ones(J + 1), np.zeros(J + 1)]
            c, *_ = np.linalg.lstsq(M.T, e, rcond=None)
            worst = max(worst, abs(c @ obs - P[:, 1].sum()), float(np.max(np.abs(M.T @ c - e))))
        rec.append(dict(J=J, laws=200, max_abs_err=worst))
    out["recovery_top_plus_cyclic"] = rec
    # smallest design eps among identified pairs, at independent laws
    def scan(J, m):
        e = np.r_[np.ones(J + 1), np.zeros(J + 1)]
        parts = [B for B in partitions(list(range(J + 2))) if not _any_ho(J, B)]
        eps = [eps_indep(m, B) for B in parts]
        best = None; single_min_eps_pos = None
        for i, j in itertools.combinations(range(len(parts)), 2):
            de = max(eps[i], eps[j])
            if best is not None and de >= best[0]:
                continue
            if ident_null(np.vstack([rows_ctrl(J), rows_treat(J, parts[i]), rows_treat(J, parts[j])]), e):
                best = (de, parts[i], parts[j])
        return dict(J=J, m=m.tolist(), min_design_eps=best[0], pair=[best[1], best[2]],
                    eps_top=eps_indep(m, top(J)), eps_cyc=eps_indep(m, cyc(J)),
                    single_arm_frontier_at_that_eps=float(np.exp(-J * best[0])))
    kc = np.asarray(D.load("KCG97_1", "engine").q0)
    out["KCG97_1_law"] = scan(3, kc)
    out["uniform"] = [scan(J, np.full(J + 1, 1 / (J + 1))) for J in (2, 3, 4)]
    out["binomial_half"] = []
    from math import comb
    for J in (2, 3, 4):
        m = np.array([comb(J, y) for y in range(J + 1)], float); m /= m.sum()
        out["binomial_half"].append(scan(J, m))
    # data laws: every dataset's control law (engine), J as fielded
    dl = []
    for k in D.datasets():
        d = D.load(k, "engine"); r = scan(d.J, np.asarray(d.q0)); r["key"] = k; dl.append(r)
    out["dataset_control_laws"] = dict(rows=dl, median_min_design_eps=float(np.median([r["min_design_eps"] for r in dl])),
                                       max_min_design_eps=float(max(r["min_design_eps"] for r in dl)))
    return out


# (e)
def part_e(seed=6, ndraw=100):
    rng = np.random.default_rng(seed); out = []
    for J in (2, 3, 4):
        parts = [B for B in partitions(list(range(J + 2))) if not _any_ho(J, B)]
        mx = 0.0; arg = None
        for _ in range(ndraw):
            m = rng.dirichlet(np.ones(J + 1))
            for B in parts:
                ws = []
                for pi in (0.05, 0.3, 0.7):
                    q0, q1 = law_to_q(np.c_[(1 - pi) * m, pi * m]); ws.append(width_data(q0, q1, B))
                if None in ws:
                    continue
                if max(ws) - min(ws) > mx:
                    mx = max(ws) - min(ws); arg = (B, m.tolist(), ws)
        out.append(dict(J=J, laws=ndraw, partitions=len(parts), max_width_range_over_pi=mx, example=arg))
    return out


if __name__ == "__main__":
    with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=1,
                      root=os.path.join(R4, "refute/r3/work/results")) as run:
        for nm, f in (("a_closed_forms", part_a), ("b_equivalence", part_b), ("c_cyclic_count", part_c),
                      ("d_design_level", part_d), ("e_pi_dependence", part_e)):
            r = f(); run.save(nm + ".json", r)
            short = {k: v for k, v in r.items() if k not in ("rows", "real")} if isinstance(r, dict) else r
            print(nm, json.dumps(short, default=str)[:2500], flush=True)
