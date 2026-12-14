"""Refuter r2 checks of B2-RI.
(a) real data: exact Bonferroni p, movers LCB95 (b2lib) and an independent linear-scan LCB, ict.test port, on every list
    (31 datasets + non-first lists + RIS16_yes coding check).
(b) adversarial composite null (bounded null 0<=tau<=1 tight on J+1 cells at once: holders exactly at Y0>=1,
    non-holders at Y0=0), RIS16 control shape, N=1319, n0=676: rejection rate of exact Bonferroni and ict.test port.
(c) LCB coverage at RIS16-like truths with M movers placed where the cell test is tight.
"""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
from scipy.stats import hypergeom
import listdata as D
import b2lib as B
from runstamp import Run


def my_cell_lcb(n0, n1, side, y, a):
    """Independent: linear scan j = 0,1,... of P(Hyp(N, U*, n0) tail) with U* from first principles."""
    N0 = int(n0.sum()); N = N0 + int(n1.sum())
    C0 = np.cumsum(n0); C1 = np.cumsum(n1)
    for j in range(N + 1):
        if side == "defl":
            oc, ot = C0[y], C1[y]
            p = hypergeom.cdf(oc, N, max(0, oc + ot - j), N0)
        else:
            oc, ot = C0[y - 1], C1[y]
            p = hypergeom.sf(oc - 1, N, min(N, oc + ot + j), N0)
        if p > a:
            return j
    return N


def my_movers(n0, n1, alpha=0.05):
    J = len(n0) - 1; a = alpha / (2 * J)
    d = max(my_cell_lcb(n0, n1, "defl", y, a) for y in range(J))
    u = max(my_cell_lcb(n0, n1, "infl", y, a) for y in range(1, J + 1))
    return d, u


def arm_counts(y0, Y1, ctrl, J):
    return np.bincount(y0[ctrl], minlength=J + 1), np.bincount(Y1[~ctrl], minlength=J + 2)


with Run(__file__, data=[LISTS], seed=5, root=RES) as run:
    out = {}
    keys = sorted(D.meta().keys())
    rows = []
    for k in keys:
        n0, n1, J = B.counts(k)
        N = int(n0.sum() + n1.sum())
        ex = B.exact_test(n0, n1); lcb = B.movers_lcb(n0, n1, 0.05); md, mu = my_movers(n0, n1)
        ict = B.bi_ict_test(n0, n1)["bonferroni"]
        # no-Bonferroni single-cell LCB at 0.05 for the most informative deflation cell (sensitivity, not a valid joint bound)
        single = max(my_cell_lcb(n0, n1, "defl", y, 0.05) for y in range(J))
        rows.append(dict(key=k, first_of_dataset=k in D.datasets(), N=N, exact_bonf=ex["bonf"], ict=ict,
                         lcb_b2=lcb, lcb_mine=dict(deflation=md, inflation=mu), agree=(md, mu) == (lcb["deflation"], lcb["inflation"]),
                         single_cell_defl_lcb_0p05=single))
    out["real"] = rows
    out["real_summary"] = dict(
        datasets=len(D.datasets()),
        exact_reject_datasets=[r["key"] for r in rows if r["first_of_dataset"] and r["exact_bonf"] <= 0.05],
        ict_reject_datasets=[r["key"] for r in rows if r["first_of_dataset"] and r["ict"] <= 0.05],
        lcb_positive_all_lists=[(r["key"], r["lcb_b2"]["total"]) for r in rows if r["lcb_b2"]["total"] > 0],
        all_agree=all(r["agree"] for r in rows))
    rng = np.random.default_rng(5)
    n0r, n1r, J = B.counts("RIS16")
    q0 = n0r / n0r.sum(); N, N0 = 1319, 676
    R = 2000
    # (b) adversarial bounded null
    adv = {}
    for lab, holders_at in (("holders_Y0>=1", lambda y0: y0 >= 1), ("tau0_all", lambda y0: np.zeros_like(y0, bool)),
                            ("tau1_all_Y0<=J", lambda y0: np.ones_like(y0, bool)), ("holders_Y0<=J-1", lambda y0: y0 <= J - 1)):
        y0 = rng.choice(J + 1, size=N, p=q0)
        z = holders_at(y0).astype(int)
        Y1 = y0 + z
        ex_rej = ict_rej = 0
        for r in range(R):
            ctrl = np.zeros(N, bool); ctrl[rng.permutation(N)[:N0]] = True
            a0, a1 = arm_counts(y0, Y1, ctrl, J)
            ex_rej += B.exact_test(a0, a1)["bonf"] <= 0.05
            ict_rej += B.bi_ict_test(a0, a1)["bonferroni"] <= 0.05
        adv[lab] = dict(exact_bonf=ex_rej / R, ict=ict_rej / R, mcse=float(np.sqrt(0.05 * 0.95 / R)))
    out["adversarial_null_RIS16_shape"] = adv
    # (c) LCB coverage: tau=0 for everyone except M units at Y0=1 with Y1=0 (deflation cell 0 tight); no holders at Y0=0
    cov = {}
    for M in (0, 3, 20, 40):
        y0 = rng.choice(J + 1, size=N, p=q0)
        Y1 = y0.copy()
        idx = np.where(y0 == 1)[0][:M]; Y1[idx] = 0
        true = int(np.sum(((Y1 - y0) < 0) | ((Y1 - y0) > 1)))
        nc = []; lc = []
        for r in range(500):
            ctrl = np.zeros(N, bool); ctrl[rng.permutation(N)[:N0]] = True
            a0, a1 = arm_counts(y0, Y1, ctrl, J)
            l = B.movers_lcb(a0, a1, 0.05)["total"]; nc.append(l > true); lc.append(l)
        cov[M] = dict(true=true, noncover=float(np.mean(nc)), mean_lcb=float(np.mean(lc)))
    out["lcb_coverage_tight_deflation"] = cov
    run.save("ri_checks.json", out)
print(json.dumps(out["real_summary"], indent=1)); print(json.dumps(out["adversarial_null_RIS16_shape"], indent=1)); print(json.dumps(out["lcb_coverage_tight_deflation"], indent=1))
for r in out["real"]:
    print(r["key"], r["first_of_dataset"], round(r["exact_bonf"], 4), round(r["ict"], 4), r["lcb_b2"]["total"], r["lcb_mine"], r["single_cell_defl_lcb_0p05"])
