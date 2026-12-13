# Run: python3 core_engine.py (from fields/list_experiments/checks/claims/core/; needs numpy, scipy; ~10 s). Result 2026-12-13: 32 entries (31 lists); plug-in eps_min > 0 on 15 entries = 14 distinct lists; Bonferroni Blair-Imai test rejects at 5% only RIS16 (p 0.0116, next KCG97_1 0.13); ceiling/floor liars and liars anywhere refuted exactly where Blair-Imai is; NoLiars never changes eps_min; BI shares gap 1.5e-16; R8 [DiM, U_BI] gap 5.6e-16 on 17 lists; RIS16 no liars needs eps >= 0.0590 for 0.653; Li model feasible on 17; cell-wise averaging gap 0 (liar cap 0.1), 0.0642 (TV design effect 0.05, MPY14_2+AALL2 upper 0.4614 vs 0.5256); bounds() 3.5-8.5 ms for J=2..10.
"""Checks for the 'core' statement group (big ideas 2 and 4, bounds engine). Engine at ../../../../../bounds."""
import json, os, sys, time
import numpy as np
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__))
BOUNDS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "bounds"))
if not os.path.isdir(BOUNDS):  # staging copy: fall back to the repo's bounds folder given as argv[1]
    BOUNDS = sys.argv[1] if len(sys.argv) > 1 else BOUNDS
sys.path.insert(0, BOUNDS)
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(BOUNDS, "data", "lists.json")))["lists"]}


def data(k):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], k)


def bi_test(d):
    """Blair-Imai (2012) design-effect test, Bonferroni version: one-sided z test of each identified type share
    pi(y,1) = F0(y) - F1(y) and pi(y,0) = F1(y) - F0(y-1) >= 0 (independent arms, binomial variances), min p
    times the number of non-trivial inequalities (2J). (ict.test's default adds generalized moment selection.)"""
    n0, n1 = np.asarray(d["n0"], float), np.asarray(d["n1"], float)
    N0, N1 = n0.sum(), n1.sum()
    F0, F1 = np.cumsum(n0) / N0, np.cumsum(n1) / N1
    J = d["J"]
    ps = []
    for y in range(J):            # pi(y,1), y = 0..J-1 (pi(J,1) = P1(J+1) >= 0 trivially)
        est = F0[y] - F1[y]
        se = np.sqrt(F0[y] * (1 - F0[y]) / N0 + F1[y] * (1 - F1[y]) / N1)
        ps.append(norm.cdf(est / se) if se > 0 else (0.0 if est < 0 else 1.0))
    for y in range(1, J + 1):     # pi(y,0), y = 1..J (pi(0,0) = P1(0) >= 0 trivially)
        est = F1[y] - F0[y - 1]
        se = np.sqrt(F1[y] * (1 - F1[y]) / N1 + F0[y - 1] * (1 - F0[y - 1]) / N0)
        ps.append(norm.cdf(est / se) if se > 0 else (0.0 if est < 0 else 1.0))
    return min(1.0, min(ps) * len(ps))


def main():
    print("RESULTS")
    keys = list(LISTS)
    print("entries", len(keys), "distinct lists", len([k for k in keys if k != "RIS16_yes"]))
    pos, rej = [], []
    for k in keys:
        dt = data(k)
        e = L.min_design_effect(dt)
        p = bi_test(LISTS[k])
        bi = L.bounds(dt, L.blair_imai()).feasible
        cf = L.bounds(dt, [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarsOnlyAt([0, dt.J])]).feasible
        anyl = L.bounds(dt, [L.NoDesignEffect(), L.NoFalseConfessions()]).feasible
        e_nl = L.min_design_effect(dt, [L.NoLiars()])
        assert abs(e - e_nl) < 1e-7, (k, e, e_nl)
        assert bi == cf == anyl == (e < 1e-9), (k, bi, cf, anyl, e)
        if e > 1e-9:
            pos.append(k)
        if p < 0.05:
            rej.append(k)
        print(f"  {k:12s} eps_min {e:.4f}  BI-model {'fits' if bi else 'refuted'}  Bonferroni BI test p {p:.4f}")
    print("eps_min > 0 entries:", len(pos), pos)
    print("Bonferroni BI test rejects at 5%:", rej)
    print("ceiling/floor liars (and liars anywhere) refuted exactly where Blair-Imai is refuted: yes (asserted above)")
    print("NoLiars never changes eps_min on these lists: yes (asserted above)")

    # Blair-Imai identified shares on consistent lists
    worst = 0.0
    for k in keys:
        dt = data(k)
        tr = L.type_ranges(dt, L.blair_imai())
        if tr is None:
            continue
        cf = L.blair_imai_shares(dt)
        worst = max(worst, max(max(abs(tr[c][0] - cf[c]), abs(tr[c][1] - cf[c])) for c in cf))
    print(f"Blair-Imai type shares, LP range vs closed form, worst gap over consistent lists: {worst:.2e}")

    # Mississippi, design effect only (no liars, no false confessions): eps needed to reach the official NO share
    dt = data("RIS16")
    need = L.min_share(dt, [L.NoFalseConfessions(), L.NoLiars(), L.PrevalenceAtLeast(0.653)], lambda m: m.moved)
    up = L.bounds(dt, [L.NoFalseConfessions(), L.NoLiars(), L.DesignEffectTV(L.min_design_effect(dt) + 1e-9)]).upper
    print(f"RIS16 no liars: upper bound at eps_min {up:.4f}; 0.653 reachable once eps >= {need:.4f}")
    sg = {s: L.min_design_effect(dt, [L.DesignEffectSign(s)]) for s in ("down", "up")}
    print(f"RIS16 eps_min {L.min_design_effect(dt):.4f}; one-signed (mirrored coordinates): {sg} (None = refuted)")


    # Blair-Imai 2012 R8: sharp ceiling/floor-liar bounds (no design effect, no false confessions) = [DiM, U_BI]
    worst, n = 0.0, 0
    for k in keys:
        dt = data(k)
        r = L.bounds(dt, [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarsOnlyAt([0, dt.J])])
        if not r.feasible:
            continue
        q0, q1, J = dt.q0, dt.q1, dt.J
        F0, F1 = np.cumsum(q0), np.cumsum(q1)
        U = q0[0] + sum(F0[y] - F1[y] for y in range(1, J)) + q0[J]
        worst = max(worst, abs(r.lower - dt.dim), abs(r.upper - U)); n += 1
    print(f"Blair-Imai R8 ceiling/floor bounds [DiM, U_BI] vs engine on {n} consistent entries: worst gap {worst:.1e}")

    # Conditional randomization / cell-wise composition: averaging per-cell bounds at a per-cell cap vs one LP with
    # the same cap on the pooled population. Every pair of distinct lists taken as two covariate cells of weight 1/2.
    import itertools
    import scipy.optimize as so

    def stacked(cells, w, kind, cap, side):
        base = [L.NoDesignEffect(), L.NoFalseConfessions()] if kind == "liar" else [L.NoFalseConfessions(), L.NoLiars()]
        ms = [L.build(c, base) for c in cells]
        sizes = [len(m.T) for m in ms]; N = sum(sizes); off = np.cumsum([0] + sizes)
        Aeq, beq = [], []
        for i, m in enumerate(ms):
            for row, b in zip(m.A_eq, m.b_eq):
                r = np.zeros(N); r[off[i]:off[i + 1]] = row; Aeq.append(r); beq.append(b)
        g = np.zeros(N)
        for i, m in enumerate(ms):
            g[off[i]:off[i + 1]] = w[i] * ((m.liar - cap * m.z) if kind == "liar" else m.moved)
        c = np.concatenate([w[i] * m.z for i, m in enumerate(ms)])
        bnds = [(0, 0) if zf else (0, None) for m in ms for zf in m.zero]
        res = so.linprog(side * c, A_ub=[g], b_ub=[0.0 if kind == "liar" else cap], A_eq=np.array(Aeq), b_eq=beq,
                         bounds=bnds, method="highs")
        return side * res.fun if res.status == 0 else None

    specs = {"liar": (0.10, lambda: [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarCap(0.10)]),
             "de": (0.05, lambda: [L.NoFalseConfessions(), L.NoLiars(), L.DesignEffectTV(0.05)])}
    for kind, (cap, ass) in specs.items():
        best = (0.0, None)
        for a, b in itertools.combinations([k for k in keys if k != "RIS16_yes"], 2):
            cells = [data(a), data(b)]
            rs = [L.bounds(c, ass()) for c in cells]
            if not all(r.feasible for r in rs):
                continue
            for side, nm in ((1, "lower"), (-1, "upper")):
                avg = 0.5 * sum(getattr(r, nm) for r in rs)
                gl = stacked(cells, [0.5, 0.5], kind, cap, side)
                if gl is not None and abs(gl - avg) > best[0]:
                    best = (abs(gl - avg), (a, b, nm, round(avg, 4), round(gl, 4)))
        print(f"cell-wise averaging, {kind} cap {cap}: largest gap over list pairs {best[0]:.4f} at {best[1]} "
              "(cells, side, average of per-cell bounds, sharp bound with the cap on the pooled population)")

    # Li (2019) bounds feasible lists
    feas = [k for k in keys if L.li2019(data(k))[0].feasible]
    print("Li 2019 model feasible on", len(feas), "entries")

    # timing: types (J+1)^2*4, one bounds() call = 2 LPs, random data from the model
    rng = np.random.default_rng(1)
    for J in range(2, 11):
        pi = rng.dirichlet(np.ones(2 * (J + 1))).reshape(J + 1, 2)
        q0 = pi.sum(1)
        q1 = np.zeros(J + 2)
        q1[:J + 1] += pi[:, 0]; q1[1:] += pi[:, 1]
        dd = L.ListData(J, q0, q1)
        t = time.perf_counter(); reps = 5
        for _ in range(reps):
            L.bounds(dd, [L.NoFalseConfessions(), L.DesignEffectTV(0.05)])
        dt_ = (time.perf_counter() - t) / reps
        print(f"  J={J:2d} types {(J+1)**2*4:4d}  bounds() (2 LPs) {dt_*1000:.1f} ms")


if __name__ == "__main__":
    main()
