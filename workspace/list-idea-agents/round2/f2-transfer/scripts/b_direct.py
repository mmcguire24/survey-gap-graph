"""Idea F2T-B: list experiment combined with a direct question asked of everyone (Aronow, Coppock, Crawford and Green
2015 design; Kuhn and Vivyan 2021 open question): sharp bounds on prevalence when the list has a design effect
and nonstrategic misreporting of either sign, and the direct question only conceals.

Types (y0, y1, z, w, d): d = 1 if the respondent admits the trait on the direct question (DQ).
Observed: control arm joint (d, y0); treated arm joint (d, y1 + (z XOR w)).
Assumptions (menu):
  DQ one-sided       d = 1 => z = 1 (no false admissions on the DQ)
  list misreport cap P(w = 1) <= lam (liars and false confessors together; lam = 0: none)
  liars only         false confessions ruled out (strategic concealment only)
  design effect      P(y1 != y0) <= eps
  admitter-truthful  d = 1 => w = 0 and y1 = y0 (Aronow et al.'s extra assumption; its placebo test checks it)
Compared: list only (d not observed), DQ only, the intersection of the two, and the joint LP.

Real data: London 2017 (validated truth; DQ = post-election panel question asked in both arms), mexico 2012
(vote buying; DQ in both arms). Simulation: a population whose list errors and design effect differ between DQ
admitters and deniers (the joint LP is not told so).
    python3 -I b_direct.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa


def joint_tables(y, t, d, J, mirror):
    ok = ~np.isnan(y) & ~np.isnan(t) & ~np.isnan(d)
    y, t, d = y[ok], t[ok], d[ok].astype(int)
    if mirror:
        y = np.where(t == 1, J + 1 - y, J - y)
    y = y.astype(int)
    P0 = np.zeros((2, J + 1)); P1 = np.zeros((2, J + 2))
    for dd in (0, 1):
        P0[dd] = np.bincount(y[(t == 0) & (d == dd)], minlength=J + 1)[:J + 1]
        P1[dd] = np.bincount(y[(t == 1) & (d == dd)], minlength=J + 2)[:J + 2]
    # plug-in: P(y | d, arm) times the pooled P(d) (d is pre-treatment or unaffected by the arm; arms differ in
    # P(d) only by sampling noise, which would otherwise refute every model)
    pd = (P0.sum(1) + P1.sum(1)) / (P0.sum() + P1.sum())
    P0 = P0 / P0.sum(1, keepdims=True) * pd[:, None]
    P1 = P1 / P1.sum(1, keepdims=True) * pd[:, None]
    return P0, P1, ok.sum()


def build(J, P0, P1, eps, lam, use_dq=True, dq_onesided=True, liars_only=False, admitter_truth=False):
    b = Block(["y0", "y1", "z", "w", "d"], [range(J + 1), range(J + 1), (0, 1), (0, 1), (0, 1)])
    lp = LP([b])
    obs1 = b["y1"] + (b["z"] ^ b["w"])
    if use_dq:
        for dd in (0, 1):
            for y in range(J + 1):
                lp.eq({0: (b["d"] == dd) & (b["y0"] == y)}, P0[dd, y])
            for y in range(J + 2):
                lp.eq({0: (b["d"] == dd) & (obs1 == y)}, P1[dd, y])
    else:
        q0, q1 = P0.sum(0), P1.sum(0)
        lp.observe(0, b["y0"], q0); lp.observe(0, obs1, q1)
        lp.kill(0, b["d"] == 1)
    if dq_onesided:
        lp.kill(0, (b["d"] == 1) & (b["z"] == 0))
    if liars_only:
        lp.kill(0, (b["z"] == 0) & (b["w"] == 1))
    if admitter_truth:
        lp.kill(0, (b["d"] == 1) & ((b["w"] == 1) | (b["y1"] != b["y0"])))
    if lam is not None:
        lp.le({0: b["w"]}, lam)
    if eps is not None:
        lp.le({0: b["y1"] != b["y0"]}, eps)
    return lp, b


def rng_pi(J, P0, P1, eps, lam, **kw):
    lp, b = build(J, P0, P1, eps, lam, **kw)
    return lp.range(lp.vec({0: b["z"]}))


def combined_estimator(P0, P1, J):
    """Aronow et al. (2015): pi = P(d=1) + P(d=0) * DiM among deniers; plus the admitters' DiM (placebo: should be 1)."""
    pd0 = P0.sum(1); pd1 = P1.sum(1)
    pd = 0.5 * (pd0 + pd1)
    dim = lambda dd: (np.arange(J + 2) @ P1[dd] / P1[dd].sum()) - (np.arange(J + 1) @ P0[dd] / P0[dd].sum())
    return float(pd[1] + pd[0] * dim(0)), float(dim(1)), float(dim(0)), float(pd[1])


def fmt(r):
    return "refuted" if r is None else f"[{r[0]:.3f}, {r[1]:.3f}] w={r[1]-r[0]:.3f}"


def analyse(name, J, P0, P1, truth, res, grid):
    comb, dim_adm, dim_den, pd = combined_estimator(P0, P1, J)
    q0, q1 = P0.sum(0), P1.sum(0)
    dim_all = float(np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0)
    row = {"truth": truth, "dim_list": dim_all, "combined_estimator": comb, "admitters_dim(placebo, should be 1)": dim_adm,
           "deniers_dim": dim_den, "P(admit)": pd, "cells": []}
    print(f"\n{name}: truth {truth}  list DiM {dim_all:.3f}  combined {comb:.3f}  P(admit) {pd:.3f}  "
          f"admitters' DiM {dim_adm:.3f} (Aronow placebo: 1)  deniers' DiM {dim_den:.3f}")
    for eps, lam, lo in grid:
        c = {"eps": eps, "lam": lam, "liars_only": lo}
        c["list_only"] = rng_pi(J, P0, P1, eps, lam, use_dq=False, dq_onesided=False, liars_only=lo)
        c["joint"] = rng_pi(J, P0, P1, eps, lam, liars_only=lo)
        c["joint_admitter_truth"] = rng_pi(J, P0, P1, eps, lam, liars_only=lo, admitter_truth=True)
        lst = c["list_only"]
        c["intersection"] = None if lst is None else (max(lst[0], pd), lst[1]) if lst[1] >= pd else None
        c["dq_only"] = (pd, 1.0)
        if truth is not None:
            c["covers"] = {k: (None if c[k] is None else bool(c[k][0] - 1e-9 <= truth <= c[k][1] + 1e-9))
                           for k in ("list_only", "intersection", "joint", "joint_admitter_truth")}
        row["cells"].append(c)
        print(f"  eps {eps:<5} lam {lam!s:<5} {'liars-only' if lo else 'two-sided '} list {fmt(c['list_only'])} | "
              f"list&DQ intersect {fmt(c['intersection'])} | joint {fmt(c['joint'])} | +admitters truthful {fmt(c['joint_admitter_truth'])}")
    res[name] = row


def london_part(res):
    d = london(); J = 4
    v = ~np.isnan(d["truth"])
    grid = [(0.0, 0.0, True), (0.0, 0.07, False), (0.0, 0.14, False), (0.02, 0.07, False), (0.05, 0.07, False),
            (0.02, 0.14, False), (0.05, 0.1, True)]
    for lab, m in (("london_validated", v), ("london_all", np.ones(len(v), bool))):
        P0, P1, n = joint_tables(d["y"][m], d["t"][m], d["base"][m], J, True)
        truth = float(np.nanmean(d["truth"][m])) if lab == "london_validated" else None
        analyse(f"{lab} (n={n})", J, P0, P1, truth, res, grid)
    # DQ one-sidedness against the validation: share of DQ admitters who validated as voters
    adm = v & (d["base"] == 1)
    res["london_dq_false_admission_share"] = float(np.mean(d["truth"][adm] == 0))
    res["london_dq_concealment_share"] = float(np.mean(d["base"][v & (d["truth"] == 1)] == 0))
    print("London DQ: share of admitters validated as voters", res["london_dq_false_admission_share"],
          "; share of validated nonvoters who deny", res["london_dq_concealment_share"])


def mexico_part(res):
    m = cran("mexico"); J = 3
    P0, P1, n = joint_tables(m["y"], m["treat"], m["direct"], J, False)
    grid = [(0.0, 0.0, True), (0.0, 0.07, False), (0.02, 0.07, False), (0.05, 0.1, True), (0.05, 0.14, False)]
    analyse(f"mexico (n={n})", J, P0, P1, None, res, grid)


def sim_part(res):
    """Population: pi = 0.2; DQ admits half the holders (no false admissions). List misreporting and the design
    effect fall only on DQ deniers (people who conceal on the DQ also shade the list): 10% of denier-holders leave
    the item out, 3% of everyone deflates a control item when the item is present (deniers only). No assumption of
    the LP is used to generate it except DQ one-sidedness."""
    from itertools import product
    J = 4; p = (0.3, 0.5, 0.6, 0.7); pi = 0.2; admit = 0.5; liar_den = 0.10; defl = 0.03 / (1 - pi * admit)
    base = np.zeros(J + 1)
    for bits in product((0, 1), repeat=J):
        base[sum(bits)] += np.prod([pk if bb else 1 - pk for pk, bb in zip(p, bits)])
    P0 = np.zeros((2, J + 1)); P1 = np.zeros((2, J + 2))
    for y, py in enumerate(base):
        for z in (0, 1):
            pz = pi if z else 1 - pi
            for dd in ((0, 1) if z else (0,)):
                pdd = (admit if dd else 1 - admit) if z else 1.0
                for w in ((0, 1) if (z and not dd) else (0,)):
                    pw = (liar_den if w else 1 - liar_den) if (z and not dd) else 1.0
                    for de in ((0, 1) if not dd else (0,)):
                        pde = (defl if de else 1 - defl) if not dd else 1.0
                        mass = py * pz * pdd * pw * pde
                        y1 = max(y - de, 0)
                        P0[dd, y] += mass
                        P1[dd, y1 + (z ^ w)] += mass
    true_eps = float(sum(P0[0, 1:]) * defl)
    true_lam = pi * (1 - admit) * liar_den
    print(f"\nSimulation: true eps {true_eps:.4f}, true misreport share {true_lam:.4f}")
    grid = [(0.0, 0.0, True), (0.03, 0.01, True), (0.03, 0.05, False), (0.05, 0.1, True), (0.05, 0.1, False)]
    analyse("sim_deniers_misreport", J, P0, P1, pi, res, grid)
    res["sim_deniers_misreport"]["true_eps"] = true_eps; res["sim_deniers_misreport"]["true_lam"] = true_lam


if __name__ == "__main__":
    res = {}
    london_part(res)
    mexico_part(res)
    sim_part(res)
    dumpjson(res, "b_direct.json")


def eps_min_joint(J, P0, P1, lam, use_dq, liars_only=False):
    lp, b = build(J, P0, P1, None, lam, use_dq=use_dq, dq_onesided=use_dq, liars_only=liars_only)
    v, _ = lp.solve(lp.vec({0: b["y1"] != b["y0"]}))
    return v


def extra_part(res, B=200):
    """Design-effect detection: eps_min from the list alone vs from the (DQ x list) table, and bootstrap SE of
    the admitters' list difference in means (Aronow et al. placebo)."""
    rng = np.random.default_rng(11)
    d = london(); m = cran("mexico")
    v = ~np.isnan(d["truth"])
    sets = {"london_validated": (d["y"][v], d["t"][v], d["base"][v], 4, True),
            "london_all": (d["y"], d["t"], d["base"], 4, True),
            "mexico": (m["y"], m["treat"], m["direct"], 3, False)}
    res["detection"] = {}
    for k, (y, t, dq, J, mir) in sets.items():
        ok = ~np.isnan(y) & ~np.isnan(t) & ~np.isnan(dq)
        y, t, dq = y[ok], t[ok], dq[ok]
        P0, P1, n = joint_tables(y, t, dq, J, mir)
        row = {}
        for lam, lo in ((0.0, True), (0.07, False), (0.14, False)):
            row[f"eps_min_list_lam{lam}"] = eps_min_joint(J, P0, P1, lam, False, lo)
            row[f"eps_min_joint_lam{lam}"] = eps_min_joint(J, P0, P1, lam, True, lo)
        bs, bse = [], []
        for _ in range(B):
            k_ = rng.integers(0, len(y), len(y))
            Q0, Q1, _n = joint_tables(y[k_], t[k_], dq[k_], J, mir)
            bs.append(combined_estimator(Q0, Q1, J)[1])
            a_, b2 = eps_min_joint(J, Q0, Q1, 0.07, True), eps_min_joint(J, Q0, Q1, 0.07, False)
            if a_ is not None and b2 is not None:
                bse.append(a_ - b2)
        row["admitters_dim"] = combined_estimator(P0, P1, J)[1]
        row["admitters_dim_boot_se"] = float(np.std(bs))
        row["eps_min_gain_lam0.07_boot_mean_sd_n"] = (float(np.mean(bse)), float(np.std(bse)), len(bse))
        res["detection"][k] = row
        print(k, {a: (round(b_, 4) if isinstance(b_, float) else b_) for a, b_ in row.items()})


if __name__ == "__main__":
    extra_part(res)
    dumpjson(res, "b_direct.json")
