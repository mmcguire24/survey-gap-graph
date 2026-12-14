"""Checks before any headline: (1) the reduced model's sharp bounds equal the engine's (NoLiars,
NoFalseConfessions, DesignEffectTV(eps)) on all 31 datasets at eps in {0, 0.01, 0.02, 0.05}; (2) the eps_min closed
form equals listlp.min_design_effect; (3) the CC statistic from the explicit H-representation (gap functionals
<= e, no nuisance) equals the lifted statistic, with the same degrees of freedom; (4) fast CI = grid CI on 6 lists."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a4core as C
sys.path.insert(0, C.PIPE)
from runstamp import Run
sys.path.insert(0, os.path.join(C.D.ROOT, "bounds"))
import listlp as L

with Run(__file__, data=[C.LISTS], seed=0, root=os.path.join(C.HERE, "results")) as run:
    rows, worst_b, worst_e, worst_T, df_mismatch = [], 0.0, 0.0, 0.0, []
    for k in C.D.datasets():
        d = C.D.load(k, "engine"); J, c0, c1 = C.counts(k)
        em = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
        cf = C.eps_min_cf(d.q0, d.q1); worst_e = max(worst_e, abs(em - cf))
        for e in (0.0, 0.01, 0.02, 0.05):
            eb = L.bounds(d, [L.NoLiars(), L.NoFalseConfessions(), L.DesignEffectTV(e)])
            rb = C.reduced_bounds(d.q0, d.q1, e)
            if eb.feasible != (rb is not None):
                rows.append(dict(key=k, eps=e, problem="feasibility differs"))
            elif rb is not None:
                worst_b = max(worst_b, abs(eb.lower - rb[0]), abs(eb.upper - rb[1]))
        m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
        Lm, cst, _ = C.gap_functionals(J)
        for e in (0.0, 0.02):
            lifted = C.cc_eps(c0, c1, e)
            A0, B0, b0 = C.reduced_constraints(J, e)   # use only its probability rows (B = 0) plus the gaps
            keep = ~np.any(np.abs(B0) > 0, axis=1)
            A = np.vstack([A0[keep], Lm]); b = np.concatenate([b0[keep], e - cst])
            expl = C.cc_test(m, S, A, np.zeros((A.shape[0], 0)), b)
            worst_T = max(worst_T, abs(lifted["T"] - expl["T"]))
            if lifted["df"] != expl["df"] and lifted["T"] > 1e-6:
                df_mismatch.append(dict(key=k, eps=e, lifted=lifted["df"], explicit=expl["df"], T=lifted["T"]))
    ci = []
    for k in ("BIL14", "KCG97_1", "RIS16", "AMJ14_1", "Eady17", "CRAN_mis"):
        J, c0, c1 = C.counts(k)
        for e in (0.0, 0.02):
            g = C.cc_ci(c0, c1, e, step=0.0025)
            f = C.cc_ci_fast(c0, c1, e)
            ci.append(dict(key=k, eps=e, grid=g, fast=f))
    out = dict(bounds_max_abs_diff=worst_b, eps_min_max_abs_diff=worst_e, cc_T_max_abs_diff=worst_T,
               cc_df_mismatch=df_mismatch, feasibility_problems=rows, ci_grid_vs_fast=ci)
    run.save("verify.json", out)
    print({k: v for k, v in out.items() if k != "ci_grid_vs_fast"})
    for r in ci:
        print(r)
