"""ADEMP simulation for idea B2-RI (design-based: fixed finite population, re-randomized assignment).

Aims: size of the exact cell test vs the Blair-Imai asymptotic test (bi_ict = port of list::ict.test with GMS, as
printed; exact_minp = exact min-p randomization test, B = 400 draws; bi_kict = 2 * min single-inequality z p-value; bi_bonf = 2J * min z p-value) under nulls on the
boundary of 0 <= tau_i <= 1, at small and usual N; power under design-effect alternatives; coverage and size of
the exact lower confidence bound on the number of respondents with tau_i outside {0,1}.
Populations: control-count shapes of 4 datasets (KCG97_1, AMJ14_1, RIS16, GLYNN13), N in {200, 500, 1000},
n0 = N/2, complete randomization, R = 2000 assignments per population.
DGMs (pi = 0.2 unless stated; Z independent of Y(0)):
  N0 tau = 0 for all (pi = 0)            N1 tau = 1 for all (pi = 1, Y(0) <= J)       N2 no design effect, pi = 0.2
  A1(e) deflation: share e of respondents with Y(0) >= 1 lose one control item when treated
  A2(e) floor: share e of respondents report 0 control items when treated
  A3(e) inflation: share e of respondents with Y(0) < J gain one control item when treated
  e in {0.03, 0.06, 0.10}
"""
import json, os, sys
import numpy as np
from scipy.stats import norm, hypergeom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b2lib as B
from runstamp import Run

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "results"))
R = 2000


def make_pop(q0, N, dgm, e, rng):
    J = len(q0) - 1
    y0 = rng.choice(J + 1, size=N, p=q0)
    pi = {"N0": 0.0, "N1": 1.0}.get(dgm, 0.2)
    z = (rng.random(N) < pi).astype(int)
    y1 = y0.copy()
    m = rng.random(N) < e
    if dgm == "A1":
        sel = m & (y0 >= 1); y1[sel] -= 1
    elif dgm == "A2":
        y1[m] = 0
    elif dgm == "A3":
        sel = m & (y0 < J); y1[sel] += 1
    return y0, y1 + z, J, int(np.sum(y1 != y0))


def arm_cum(y0, Y1, J, ctrl):            # ctrl: (R, N) bool
    c0 = np.stack([(ctrl & (y0 <= y)[None]).sum(1) for y in range(J + 1)], 1)
    c1 = np.stack([((~ctrl) & (Y1 <= y)[None]).sum(1) for y in range(J + 2)], 1)
    return c0, c1


def tests_vec(c0, c1, N0, N1, J, alpha=0.05):
    N = N0 + N1
    F0, F1 = c0 / N0, c1 / N1
    pb, pe = [], []
    for y in range(J):
        a = F0[:, y] - F1[:, y]; se = np.sqrt(F0[:, y] * (1 - F0[:, y]) / N0 + F1[:, y] * (1 - F1[:, y]) / N1)
        pb.append(np.where(se > 0, norm.cdf(a / np.where(se > 0, se, 1)), np.where(a < 0, 0.0, 1.0)))
        oc, ot = c0[:, y], c1[:, y]
        pe.append(hypergeom.cdf(oc, N, np.minimum(N, oc + ot), N0))
    for y in range(1, J + 1):
        b = F1[:, y] - F0[:, y - 1]; se = np.sqrt(F0[:, y - 1] * (1 - F0[:, y - 1]) / N0 + F1[:, y] * (1 - F1[:, y]) / N1)
        pb.append(np.where(se > 0, norm.cdf(b / np.where(se > 0, se, 1)), np.where(b < 0, 0.0, 1.0)))
        oc, ot = c0[:, y - 1], c1[:, y]
        pe.append(hypergeom.sf(oc - 1, N, np.minimum(N, oc + ot), N0))
    mb, me = np.min(pb, 0), np.min(pe, 0)
    return dict(bi_kict=np.minimum(1, 2 * mb) <= alpha, bi_bonf=np.minimum(1, 2 * J * mb) <= alpha,
                exact_bonf=np.minimum(1, 2 * J * me) <= alpha)


def lcb_vec(c0, c1, N0, N1, J, alpha=0.05):
    """Vectorised movers LCB (same as b2lib.movers_lcb)."""
    N = N0 + N1
    a = alpha / (2 * J)
    Rr = c0.shape[0]
    def cell(side, y):
        if side == "defl":
            oc, ot = c0[:, y], c1[:, y]
            p = lambda j: hypergeom.cdf(oc, N, np.clip(oc + ot - j, 0, N), N0)
        else:
            oc, ot = c0[:, y - 1], c1[:, y]
            p = lambda j: hypergeom.sf(oc - 1, N, np.minimum(N, oc + ot + j), N0)
        lo, hi = np.zeros(Rr, int), np.full(Rr, N)
        ok0 = p(np.zeros(Rr, int)) > a
        for _ in range(int(np.ceil(np.log2(N))) + 2):
            mid = (lo + hi) // 2
            good = p(mid) > a
            hi = np.where(good, mid, hi); lo = np.where(good, lo, mid)
        return np.where(ok0, 0, hi)
    d = np.max([cell("defl", y) for y in range(J)], 0)
    u = np.max([cell("infl", y) for y in range(1, J + 1)], 0)
    return d + u


with Run(__file__, data=[B.LISTS], seed=2024, root=ROOT) as run:
    rng = np.random.default_rng(2024)
    out = []
    for key in ["KCG97_1", "AMJ14_1", "RIS16", "GLYNN13"]:
        n0, n1, J = B.counts(key)
        q0 = n0 / n0.sum()
        for N in (200, 500, 1000):
            N0 = N // 2; N1 = N - N0
            dgms = [("N0", 0), ("N1", 0), ("N2", 0)] + [(g, e) for g in ("A1", "A2", "A3") for e in (0.03, 0.06, 0.10)]
            for dgm, e in dgms:
                y0, Y1, J_, movers = make_pop(q0, N, dgm, e, rng)
                tau = Y1 - y0
                out_true = int(np.sum((tau < 0) | (tau > 1)))
                ctrl = np.zeros((R, N), bool)
                for r in range(R):
                    ctrl[r, rng.permutation(N)[:N0]] = True
                c0, c1 = arm_cum(y0, Y1, J, ctrl)
                t = tests_vec(c0, c1, N0, N1, J)
                n0c = np.diff(np.concatenate([np.zeros((R, 1), int), c0], 1), axis=1)
                n1c = np.diff(np.concatenate([np.zeros((R, 1), int), c1], 1), axis=1)
                t["bi_ict"] = np.array([B.bi_ict_test(n0c[r], n1c[r])["bonferroni"] <= 0.05 for r in range(R)])
                t["exact_minp"] = np.array([B.exact_minp_test(n0c[r], n1c[r], B=400, rng=rng)["p"] <= 0.05 for r in range(R)])
                row = dict(key=key, J=J, N=N, dgm=dgm, e=e, movers=movers, tau_outside=out_true)
                for m, v in t.items():
                    rate = float(v.mean()); row[m] = rate; row[m + "_mcse"] = float(np.sqrt(rate * (1 - rate) / R))
                if dgm.startswith("A") or dgm == "N0":
                    l = lcb_vec(c0[:500], c1[:500], N0, N1, J)
                    row["lcb_mean"] = float(l.mean()); row["lcb_noncover"] = float(np.mean(l > out_true))
                out.append(row)
                print(key, N, dgm, e, movers, out_true, {m: round(row[m], 3) for m in t}, row.get("lcb_mean"))
    # summaries: worst null size per method, mean power per alternative family
    nulls = [r for r in out if r["dgm"] in ("N0", "N1", "N2")]
    summ = {"max_null_rate": {m: max(r[m] for r in nulls) for m in ("bi_ict", "bi_kict", "bi_bonf", "exact_bonf", "exact_minp")},
            "null_cells_over_0.05_plus_2mcse": {m: sum(r[m] > 0.05 + 2 * r[m + "_mcse"] for r in nulls)
                                                 for m in ("bi_ict", "bi_kict", "bi_bonf", "exact_bonf", "exact_minp")},
            "n_null_cells": len(nulls),
            "lcb_max_noncover": max(r["lcb_noncover"] for r in out if "lcb_noncover" in r)}
    alts = [r for r in out if r["dgm"].startswith("A")]
    summ["mean_power"] = {m: float(np.mean([r[m] for r in alts])) for m in ("bi_ict", "bi_kict", "bi_bonf", "exact_bonf", "exact_minp")}
    summ["mean_power_by_N"] = {N: {m: float(np.mean([r[m] for r in alts if r["N"] == N]))
                                   for m in ("bi_ict", "bi_bonf", "exact_bonf", "exact_minp")} for N in (200, 500, 1000)}
    run.save("sim_ri.json", dict(rows=out, summary=summ, R=R))
    print(json.dumps(summ, indent=1))
