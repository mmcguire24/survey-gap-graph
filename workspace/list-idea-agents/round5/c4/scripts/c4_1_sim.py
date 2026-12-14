"""c4-1 simulation (ADEMP in ../ademp_plan.md). Two cross-randomized lists, A answered before B.
All DGMs: no liars, no false confessions, no within-list design effect when unexposed. Only spillover varies."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c4common as C
from runstamp import Run

import listdata as _D   # control distributions loaded through listdata (raw coordinate), main wave
cA_dist = np.array(_D.load("ACCG15_3", coordinate="raw")["n0"], float); cA_dist /= cA_dist.sum()   # ACCG list 3 controls
cB_dist = np.array(_D.load("ACCG15_4", coordinate="raw")["n0"], float); cB_dist /= cB_dist.sum()   # ACCG list 4 controls
assert np.allclose(cA_dist * 487, [5, 93, 221, 138, 30]) and np.allclose(cB_dist * 501, [69, 194, 177, 61])
P11, PA, PB = 0.06, 0.10, 0.12


def draw(n, rng, dgm):
    u = rng.random(n)
    sA = (u < PA).astype(int)
    sB = ((u < P11) | ((u >= PA) & (u < PA + PB - P11))).astype(int)
    cA = rng.choice(5, n, p=cA_dist); b0 = rng.choice(4, n, p=cB_dist)
    b10 = b0.copy(); b11 = b0.copy(); cA1 = cA.copy()   # cA1: A's control when B is treated (two-directional only)
    if dgm == "D1_additive":
        mv = (sA == 1) | (cA >= 3)
        b10 = np.where(mv, np.maximum(b0 - 1, 0), b0); b11 = b10.copy()
    elif dgm == "D2_interaction_corr":
        mv = ((cA + sA) >= 4) & (rng.random(n) < 0.3)
        b11 = np.where(mv, np.maximum(b0 - 1, 0), b0)
    elif dgm == "D3_interaction_indep":
        mv = rng.random(n) < 0.03
        b11 = np.where(mv, np.maximum(b0 - 1, 0), b0)
    elif dgm == "D4_two_dir_additive":
        mv = rng.random(n) < 0.20
        b10 = np.where(mv, np.maximum(b0 - 1, 0), b0); b11 = b10.copy()
        cA1 = np.where(mv, np.maximum(cA - 1, 0), cA)
    return sA, sB, cA, cA1, b0, b10, b11


def observe(rng, sA, sB, cA, cA1, b0, b10, b11):
    n = len(sA)
    za = rng.integers(0, 2, n); zb = rng.integers(0, 2, n)
    ya = np.where(zb == 1, cA1, cA) + za * sA
    cb = np.where(za == 1, np.where(zb == 1, b11, b10), b0)
    yb = cb + zb * sB
    return ya, yb, za, zb


def exact_bias(dgm, rng, N=2_000_000):
    sA, sB, cA, cA1, b0, b10, b11 = draw(N, rng, dgm)
    d = b11 - b10
    ya1 = cA + sA
    return dict(pAB=float((sA * sB).mean()),
                bias_M1=float((ya1 * d).mean() + ((cA1 - cA) * (b10 - b0)).mean()),
                bias_M2=float(((ya1 - ya1.mean()) * d).mean() + ((cA1 - cA) * (b10 - b0)).mean()),
                mean_delta=float(d.mean()), main_spill=float((b10 - b0).mean()),
                share_interaction=float((d != 0).mean()), share_moved=float(((b10 != b0) | (b11 != b0)).mean()))


def pnorm2(z):
    return math.erfc(abs(z) / math.sqrt(2))


def main():
    reps = 4000
    with Run(__file__, data=C.HELPERS, seed=2024, root=C.RESULTS) as run:
        rng = np.random.default_rng(2024)
        out = {}
        for n in (2000, 1000):
            for dgm in ("D0_null", "D1_additive", "D2_interaction_corr", "D3_interaction_indep", "D4_two_dir_additive"):
                ex = exact_bias(dgm, rng)
                est = {k: [] for k in ("M1", "M2", "M2b")}; cover = {k: 0 for k in ("M1", "M2", "M2b")}
                rej_int = 0; rej_main = 0
                for r in range(reps):
                    sA, sB, cA, cA1, b0, b10, b11 = draw(n, rng, dgm)
                    ya, yb, za, zb = observe(rng, sA, sB, cA, cA1, b0, b10, b11)
                    m1, s1 = C.interaction_contrast(ya * yb, za, zb)
                    m2, s2 = C.cov_form(ya, yb, za, zb)
                    m3, s3 = C.cov_form2(ya, yb, za, zb)
                    for k, (m, s) in (("M1", (m1, s1)), ("M2", (m2, s2)), ("M2b", (m3, s3))):
                        est[k].append(m); cover[k] += abs(m - P11) <= 1.96 * s
                    ib, sib = C.interaction_contrast(yb, za, zb)
                    rej_int += pnorm2(ib / sib) < 0.05
                    g = zb == 0
                    mm, sm = C.dim(yb[g], za[g])
                    rej_main += pnorm2(mm / sm) < 0.05
                res = dict(exact=ex)
                for k in ("M1", "M2", "M2b"):
                    e = np.array(est[k]); cv = cover[k] / reps
                    res[k] = dict(bias=float(e.mean() - P11), mcse_bias=float(e.std(ddof=1) / math.sqrt(reps)),
                                  emp_se=float(e.std(ddof=1)), coverage=cv, mcse_cov=math.sqrt(cv * (1 - cv) / reps))
                for k, v in (("M3_interaction_test_rejection", rej_int), ("M4_main_spill_test_rejection", rej_main)):
                    p = v / reps; res[k] = dict(rate=p, mcse=math.sqrt(p * (1 - p) / reps))
                out[f"n{n}/{dgm}"] = res
                print(n, dgm, json.dumps({k: (round(v["bias"], 4), round(v["emp_se"], 3), round(v["coverage"], 3)) for k, v in res.items() if k in ("M1", "M2", "M2b")}),
                      round(res["M3_interaction_test_rejection"]["rate"], 3), round(res["M4_main_spill_test_rejection"]["rate"], 3),
                      {k: round(v, 4) for k, v in ex.items()})
        run.save("c4_1_sim.json", dict(reps=reps, truth_pAB=P11, results=out))
        print("stamp", run.stamp)


if __name__ == "__main__":
    main()
