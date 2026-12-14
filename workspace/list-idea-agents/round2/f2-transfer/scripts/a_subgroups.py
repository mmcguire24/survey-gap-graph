"""Idea F2T-A: subgroup prevalence, subgroup contrasts (OLS interaction) and the trait as a predictor, under a
design-effect and liar budget stated for the population (global) vs for every cell (local).

Cells g with known shares s_g; in each cell the engine's types (y0, y1, z, w), no false confessions.
  local : P(y1 != y0 | g) <= eps and P(w=1 | z=1, g) <= delta in every cell
  global: sum_g s_g P(y1 != y0 | g) <= eps and sum_g s_g P(z=1,w=1|g) <= delta * sum_g s_g P(z=1|g)
Global is what a pooled design-effect test or a pooled sensitivity analysis speaks to; local is what a subgroup
estimate silently assumes. Estimands: pi_g, pi_a - pi_b, overall pi, and P(G=1|Z=1) - P(G=1|Z=0).

Real data: London 2017 turnout list (validated truth by cell), KCG97_1/2 (race, affirm: south), mexico.
Simulation: a design effect that sits in a small cell (no local/global assumption built into the DGP).
    python3 -I a_subgroups.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

rng = np.random.default_rng(7)


def cell_lp(cells, eps, delta, scope, extra=None):
    """cells: list of (s_g, J, q0, q1). Returns LP and blocks."""
    blocks = [Block(["y0", "y1", "z", "w"], [range(J + 1), range(J + 1), (0, 1), (0, 1)], s, f"g{i}")
              for i, (s, J, q0, q1) in enumerate(cells)]
    lp = LP(blocks)
    for i, (s, J, q0, q1) in enumerate(cells):
        b = blocks[i]
        lp.observe(i, b["y0"], q0)
        lp.observe(i, b["y1"] + (b["z"] ^ b["w"]), q1)
        lp.kill(i, (b["z"] == 0) & (b["w"] == 1))
    moved = {i: (b["y0"] != b["y1"]) for i, b in enumerate(blocks)}
    liar = {i: ((b["z"] == 1) & (b["w"] == 1)) for i, b in enumerate(blocks)}
    z = {i: b["z"] for i, b in enumerate(blocks)}
    if scope == "local":
        for i in range(len(blocks)):
            if eps is not None:
                lp.le({i: moved[i]}, eps)
            if delta is not None:
                lp.le({i: liar[i] - delta * z[i]}, 0.0)
    else:
        if eps is not None:
            lp.le({i: b.w * moved[i] for i, b in enumerate(blocks)}, eps)
        if delta is not None:
            lp.le({i: b.w * (liar[i] - delta * z[i]) for i, b in enumerate(blocks)}, 0.0)
    if extra:
        extra(lp, blocks)
    return lp, blocks


def pi_vec(lp, blocks, i, coef=1.0):
    return lp.vec({i: coef * blocks[i]["z"]})


def cell_bounds(cells, eps, delta, scope):
    if scope == "local":   # cells decouple: one refuted cell does not refute the others
        out = []
        for c in cells:
            lp1, B1 = cell_lp([c], eps, delta, "local")
            out.append(lp1.range(lp1.vec({0: B1[0]["z"]})))
        lp, B = cell_lp(cells, eps, delta, scope)
        tot = lp.range(lp.vec({i: b.w * b["z"] for i, b in enumerate(B)}))
        return out, tot
    lp, B = cell_lp(cells, eps, delta, scope)
    out = []
    for i in range(len(cells)):
        out.append(lp.range(pi_vec(lp, B, i)))
    tot = lp.range(lp.vec({i: b.w * b["z"] for i, b in enumerate(B)}))
    return out, tot


def contrast(cells, eps, delta, scope, a, b):
    lp, B = cell_lp(cells, eps, delta, scope)
    return lp.range(lp.vec({a: B[a]["z"], b: -B[b]["z"]}))


def predictor_range(cells, eps, delta, scope, grid=161):
    """Binary G (cells 0 = G0, 1 = G1): range of P(G=1|Z=1) - P(G=1|Z=0) over the feasible (pi0, pi1) set.
    The functional increases in pi1 and decreases in pi0, so the extremes lie on the frontier
    max pi1 - t pi0 / min pi1 - t pi0; traced over a grid of directions (inner approximation, tight on a fine grid)."""
    s0, s1 = cells[0][0], cells[1][0]
    lp, B = cell_lp(cells, eps, delta, scope)
    if lp.solve(lp.vec({0: B[0]["z"]}))[0] is None:
        return None

    def f(p0, p1):
        a = s1 * p1 / (s1 * p1 + s0 * p0) if s1 * p1 + s0 * p0 > 0 else np.nan
        c = s1 * (1 - p1) / (s1 * (1 - p1) + s0 * (1 - p0))
        return a - c
    vals = []
    for th in np.linspace(0, 2 * np.pi, grid, endpoint=False):
        c = lp.vec({0: np.cos(th) * B[0]["z"], 1: np.sin(th) * B[1]["z"]})
        _, x = lp.solve(c, maximize=True)
        p0 = float(B[0]["z"] @ x[B[0].off:B[0].off + B[0].n]); p1 = float(B[1]["z"] @ x[B[1].off:B[1].off + B[1].n])
        vals.append(f(p0, p1))
    vals = np.array([v for v in vals if v == v])
    return float(vals.min()), float(vals.max())


def cells_from(y, t, g, J, mirror, labels=None):
    out, labs = [], []
    ok = ~np.isnan(y) & ~np.isnan(t)
    levels = labels or sorted({x for x in g[ok] if x is not None and x == x})
    tot = sum(((g == lv) & ok).sum() for lv in levels)
    for lv in levels:
        m = (g == lv) & ok
        n0, n1 = counts(y[m], t[m], J, mirror)
        out.append((m.sum() / tot, J, n0 / n0.sum(), n1 / n1.sum()))
        labs.append(str(lv))
    return out, labs


def eps_to_truth(cell, truth, delta):
    """Smallest design-effect share in the cell consistent with its counts and prevalence = truth (liar cap delta)."""
    s, J, q0, q1 = cell
    d = L.ListData(J, q0, q1, True)
    ex = [L.NoFalseConfessions(), L.PrevalenceAtMost(truth), L.PrevalenceAtLeast(truth)]
    if delta is not None:
        ex.append(L.LiarCap(delta))
    else:
        ex.append(L.NoLiars())
    return L.min_share(d, ex, lambda m: m.moved)


def eps_min_cell(cell):
    s, J, q0, q1 = cell
    return L.min_design_effect(L.ListData(J, q0, q1, True), [L.NoFalseConfessions(), L.NoLiars()])


def fmt(r):
    return "refuted" if r is None else f"[{r[0]:.3f}, {r[1]:.3f}]"


def london_part(res):
    d = london(); J = 4
    v = ~np.isnan(d["truth"])
    sat = np.where((d["recall1"] != "Correct") & (d["recall2"] != "Correct") &
                   (d["qtime"] <= np.nanpercentile(d["qtime"], 25)), "satisficer", "other").astype(object)
    groupings = {"satisficer": sat, "agegrp": d["agegrp"], "grade": d["grade"], "gender": d["gender"]}
    res["london"] = {}
    pc, _ = cells_from(d["y"][v], d["t"][v], np.array(["all"] * v.sum(), dtype=object), J, True)
    pt = float(np.nanmean(d["truth"][v]))
    res["london"]["pooled"] = {"truth": pt, "dim": float(np.arange(J + 2) @ pc[0][3] - np.arange(J + 1) @ pc[0][2]),
                               "eps_to_truth_noliars": eps_to_truth(pc[0], pt, None)}
    print("London pooled (validated):", res["london"]["pooled"])
    for gname, g in groupings.items():
        cells, labs = cells_from(d["y"][v], d["t"][v], g[v], J, True)
        truth = [float(np.nanmean(d["truth"][v][g[v] == lab])) for lab in labs]
        dims = [float(np.arange(J + 2) @ c[3] - np.arange(J + 1) @ c[2]) for c in cells]
        # bootstrap SE of DiM - truth per cell (resample within the validated cell)
        bse = []
        for lab in labs:
            m = v & (g == lab) & ~np.isnan(d["y"]) & ~np.isnan(d["t"])
            yy, tt, zz = d["y"][m], d["t"][m], d["truth"][m]
            bs = []
            for _ in range(300):
                k = rng.integers(0, m.sum(), m.sum())
                y_, t_, z_ = J + (tt[k] == 1) - yy[k], tt[k], zz[k]
                bs.append(y_[t_ == 1].mean() - y_[t_ == 0].mean() - z_.mean())
            bse.append(float(np.std(bs)))
        row = {"labels": labs, "shares": [c[0] for c in cells], "truth": truth, "dim": dims,
               "dim_minus_truth": [a - b for a, b in zip(dims, truth)], "boot_se_bias": bse,
               "eps_to_truth_noliars": [eps_to_truth(c, t, None) for c, t in zip(cells, truth)],
               "eps_to_truth_delta0.2": [eps_to_truth(c, t, 0.2) for c, t in zip(cells, truth)]}
        for eps in (0.02, 0.05):
            for scope in ("local", "global"):
                cb, tot = cell_bounds(cells, eps, 0.1, scope)
                row[f"{scope}_eps{eps}_delta0.1"] = {"cells": cb, "overall": tot,
                                                     "covers_truth": [None if r is None else bool(r[0] - 1e-9 <= t <= r[1] + 1e-9)
                                                                      for r, t in zip(cb, truth)]}
        b = np.array(row["dim_minus_truth"]); se = np.array(bse); w = 1 / se ** 2
        chi = float(np.sum(w * (b - np.sum(w * b) / np.sum(w)) ** 2))
        from scipy.stats import chi2
        row["equal_bias_chi2"] = chi; row["equal_bias_p"] = float(chi2.sf(chi, len(b) - 1))
        print(f"  test of equal list bias across cells: chi2 {chi:.2f} df {len(b)-1} p {row['equal_bias_p']:.3f}")
        res["london"][gname] = row
        print(f"\nLondon by {gname}: shares {np.round(row['shares'], 3)}")
        for i, lab in enumerate(labs):
            print(f"  {lab:12s} s={row['shares'][i]:.3f} truth {truth[i]:.3f} DiM {dims[i]:.3f} (bias {dims[i]-truth[i]:+.3f} se {bse[i]:.3f}) "
                  f"eps*(no liars) {row['eps_to_truth_noliars'][i]:.3f} | local.05 {fmt(row['local_eps0.05_delta0.1']['cells'][i])} "
                  f"global.05 {fmt(row['global_eps0.05_delta0.1']['cells'][i])}")
        if len(cells) == 2:
            for eps in (0.0, 0.02, 0.05):
                for scope in ("local", "global"):
                    c = contrast(cells, eps, 0.1 if eps else 0.0, scope, 1, 0)
                    pr = predictor_range(cells, eps, 0.1 if eps else 0.0, scope)
                    row[f"contrast_{scope}_eps{eps}"] = c; row[f"predictor_{scope}_eps{eps}"] = pr
                    print(f"  pi[{labs[1]}]-pi[{labs[0]}] {scope} eps {eps}: {fmt(c)}   P(G={labs[1]}|Z=1)-P(G={labs[1]}|Z=0): {fmt(pr)}")
            tz = [truth[1] - truth[0]]
            row["contrast_truth"] = tz[0]
            print(f"  true contrast {tz[0]:+.3f}")


def cran_part(res):
    res["cran"] = {}
    specs = [("race", "south", 3, False), ("affirm", "south", 3, False)]
    for name, cov, J, mir in specs:
        d = cran(name)
        cells, labs = cells_from(d["y"], d["treat"], d[cov], J, mir)
        row = {"labels": labs, "shares": [c[0] for c in cells]}
        print(f"\n{name} by {cov}: shares {np.round(row['shares'], 3)}")
        for eps in (0.02, 0.05):
            for scope in ("local", "global"):
                dl = 0.1
                cb, tot = cell_bounds(cells, eps, dl, scope)
                c = contrast(cells, eps, dl, scope, 1, 0)
                pr = predictor_range(cells, eps, dl, scope)
                row[f"{scope}_eps{eps}"] = {"cells": cb, "overall": tot, "contrast": c, "predictor": pr}
                print(f"  {scope:6s} eps {eps}: cells {[fmt(r) for r in cb]} contrast {fmt(c)} predictor {fmt(pr)}")
        # breakdown of the sign of the contrast: smallest eps (delta 0) at which zero enters, local vs global
        emins = [eps_min_cell(c) for c in cells]
        row["eps_min_cells"] = emins
        row["eps_min_local"] = max(emins); row["eps_min_global"] = float(sum(c[0] * e for c, e in zip(cells, emins)))
        print(f"  cell eps_min {np.round(emins, 4)}; local needs eps >= {max(emins):.4f}, global >= {row['eps_min_global']:.4f}")
        for scope in ("local", "global"):
            lo = row[f"eps_min_{scope}"] + 1e-6; hi = 0.5
            c0 = contrast(cells, lo, 0.0, scope, 1, 0)
            sign = np.sign(c0[0]) if c0[0] > 0 else (-1 if c0[1] < 0 else 0)
            for _ in range(30):
                mid = (lo + hi) / 2
                c = contrast(cells, mid, 0.0, scope, 1, 0)
                ok = c is not None and (c[0] > 0 if sign > 0 else c[1] < 0)
                lo, hi = (mid, hi) if ok else (lo, mid)
            row[f"sign_breakdown_{scope}"] = lo
            print(f"  sign of contrast survives eps < {lo:.4f} ({scope}, no liars)")
        res["cran"][f"{name}_{cov}"] = row


def items(p):
    from itertools import product
    out = np.zeros(len(p) + 1)
    for bits in product((0, 1), repeat=len(p)):
        out[sum(bits)] += np.prod([pk if b else 1 - pk for pk, b in zip(p, bits)])
    return out


def sim_part(res):
    """Two cells: small cell s, large cell 1-s; trait prevalence pi_g; independent control items; a share d of the
    SMALL cell deflates by one when the sensitive item is present; no liars. Population (no sampling) data."""
    res["sim"] = []
    p = (0.3, 0.5, 0.6, 0.7); J = 4
    base = items(p)
    print("\nSimulation: deflation inside a small cell")
    for s, d_small, pis in [(0.12, 0.25, (0.30, 0.15)), (0.25, 0.15, (0.30, 0.15)), (0.5, 0.06, (0.30, 0.15))]:
        cells = []
        for g, (sg, pig, dg) in enumerate([(s, pis[0], d_small), (1 - s, pis[1], 0.0)]):
            q0 = base.copy()
            q1 = np.zeros(J + 2)
            for y, py in enumerate(base):
                for dd, pd in ((1, dg), (0, 1 - dg)):
                    y1 = max(y - dd, 0)
                    q1[y1 + 1] += py * pd * pig; q1[y1] += py * pd * (1 - pig)
            cells.append((sg, J, q0, q1))
        eps_pop = s * d_small * (1 - base[0])
        row = {"s": s, "deflate_share_in_small": d_small, "pi": pis, "pooled_eps_true": eps_pop,
               "dim": [float(np.arange(J + 2) @ c[3] - np.arange(J + 1) @ c[2]) for c in cells]}
        for eps in (eps_pop, 0.05):
            for scope in ("local", "global"):
                cb, tot = cell_bounds(cells, eps, 0.0, scope)
                c = contrast(cells, eps, 0.0, scope, 0, 1)
                row[f"{scope}_eps{eps:.3f}"] = {"cells": cb, "contrast": c, "overall": tot,
                                                 "covers": [None if r is None else bool(r[0] - 1e-9 <= t <= r[1] + 1e-9) for r, t in zip(cb, pis)]}
                print(f"  s={s} d={d_small} pooled eps={eps_pop:.3f} | {scope} eps {eps:.3f}: small {fmt(cb[0])} large {fmt(cb[1])} "
                      f"contrast {fmt(c)} (true {pis[0]-pis[1]:+.2f}, DiM contrast {row['dim'][0]-row['dim'][1]:+.3f})")
        res["sim"].append(row)


if __name__ == "__main__":
    res = {}
    london_part(res)
    cran_part(res)
    sim_part(res)
    dumpjson(res, "a_subgroups.json")
