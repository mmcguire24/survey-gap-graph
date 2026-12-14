"""A4-1 on the 31 datasets: plug-in eps_min, CLR 95% lower bound, CLR half-median-unbiased estimate, CC p value of
eps <= 0, BI-GMS reconstruction p value; placebo null rates (artefact_check) for 'LCB > 0' and 'plug-in > 0'."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a4core as C
sys.path.insert(0, C.PIPE)
from runstamp import Run
import artefact_check as AC

with Run(__file__, data=[C.LISTS], seed=5, root=os.path.join(C.HERE, "results")) as run:
    rng = np.random.default_rng(5)
    rows = []
    for k in C.D.datasets():
        J, c0, c1 = C.counts(k)
        m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
        n = c0.sum() + c1.sum()
        Lm, cst, _ = C.gap_functionals(J)
        a = C.clr_lcb(m, S, Lm, cst, 0.95, ndraw=50000, rng=rng, n_total=n)
        h = C.clr_lcb(m, S, Lm, cst, 0.5, ndraw=50000, rng=rng, n_total=n)
        cc = C.cc_eps(c0, c1, 0.0)
        bi = C.bi_gms_test(m, S, J, n, ndraw=20000, rng=rng)
        rows.append(dict(key=k, J=J, n=int(n), plug=a["plug_in"], lcb95=a["value"], hmu=h["value"],
                         cc_p=cc["p"], cc_df=cc["df"], bi_p=bi["p"]))
        print(rows[-1], flush=True)

    def lcb_pos(d):
        J = d.J
        c0, c1 = np.asarray(d.n0, float), np.asarray(d.n1, float)
        Lm, cst, _ = C.gap_functionals(J)
        return C.clr_lcb(C.cdf_moments(c0, c1), C.cdf_cov(c0, c1), Lm, cst, 0.95, ndraw=5000,
                         n_total=c0.sum() + c1.sum())["value"] > 1e-9

    def plug_pos(d):
        return C.eps_min_cf(d.q0, d.q1) > 1e-9

    def cc_rej(d):
        return C.cc_eps(np.asarray(d.n0, float), np.asarray(d.n1, float), 0.0)["reject"]

    keys = C.D.datasets()
    null = {nm: AC.null_rate(f, keys, reps=5, seed=100) for nm, f in
            (("lcb95_pos", lcb_pos), ("plug_pos", plug_pos), ("cc_reject", cc_rej))}
    summ = dict(n_datasets=len(rows),
                plug_pos=sum(r["plug"] > 1e-9 for r in rows),
                lcb95_pos=sum(r["lcb95"] > 1e-9 for r in rows),
                cc_reject=sum(r["cc_p"] < 0.05 for r in rows),
                bi_reject=sum(r["bi_p"] < 0.05 for r in rows),
                hmu_pos=sum(r["hmu"] > 1e-9 for r in rows),
                median_plug_among_pos=float(np.median([r["plug"] for r in rows if r["plug"] > 1e-9])),
                median_hmu_among_plugpos=float(np.median([r["hmu"] for r in rows if r["plug"] > 1e-9])),
                sum_plug=float(sum(r["plug"] for r in rows)), sum_hmu=float(sum(r["hmu"] for r in rows)),
                placebo_null_rates=null)
    print(summ)
    run.save("idea1_real.json", dict(rows=rows, summary=summ))
