"""A4-1 simulation (ADEMP plan in NOTES.md): CLR lower bound and half-median-unbiased estimate for eps_min vs the
plug-in; tests of eps_min = 0 by CLR (LCB > 0), CC and the BI-GMS reconstruction."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a4core as C, dgm
sys.path.insert(0, C.PIPE)
from runstamp import Run
sys.path.insert(0, os.path.join(C.D.ROOT, "bounds"))
import listlp as L

REPS, N = int(os.environ.get("REPS", 1000)), 600
with Run(__file__, data=[C.LISTS], seed=11, root=os.path.join(C.HERE, "results")) as run:
    rng = np.random.default_rng(11)
    Lm, cst, _ = C.gap_functionals(dgm.J)
    out = {}
    for name, f in dgm.DGMS.items():
        q0, q1, pi = f()
        truth = L.min_design_effect(L.ListData(dgm.J, q0.tolist(), q1.tolist()), [L.NoLiars(), L.NoFalseConfessions()])
        R = dict(plug=[], lcb=[], hmu=[], cc=[], bi=[])
        for r in range(REPS):
            c0, c1 = dgm.sample(q0, q1, N, N, rng)
            m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
            a = C.clr_lcb(m, S, Lm, cst, 0.95, ndraw=5000, rng=rng, n_total=2 * N)
            h = C.clr_lcb(m, S, Lm, cst, 0.5, ndraw=5000, rng=rng, n_total=2 * N)
            R["plug"].append(a["plug_in"]); R["lcb"].append(a["value"]); R["hmu"].append(h["value"])
            R["cc"].append(C.cc_eps(c0, c1, 0.0)["p"])
            R["bi"].append(C.bi_gms_test(m, S, dgm.J, 2 * N, ndraw=1000, rng=rng)["p"])
        R = {k: np.array(v) for k, v in R.items()}
        se = lambda p: float(np.sqrt(p * (1 - p) / REPS))
        over = float(np.mean(R["lcb"] > truth + 1e-9))
        res = dict(pi=pi, eps_min_true=truth, reps=REPS,
                   lcb_exceeds_truth=over, lcb_exceeds_truth_mcse=se(over),
                   plug_mean_minus_truth=float(R["plug"].mean() - truth), plug_mcse=float(R["plug"].std() / np.sqrt(REPS)),
                   plug_overstates_share=float(np.mean(R["plug"] > truth + 1e-9)),
                   hmu_mean_minus_truth=float(R["hmu"].mean() - truth), hmu_mcse=float(R["hmu"].std() / np.sqrt(REPS)),
                   hmu_overstates_share=float(np.mean(R["hmu"] > truth + 1e-9)),
                   reject_rate=dict(clr_lcb_pos=float(np.mean(R["lcb"] > 1e-9)), cc=float(np.mean(R["cc"] < 0.05)),
                                    bi_gms=float(np.mean(R["bi"] < 0.05)), plug_pos=float(np.mean(R["plug"] > 1e-9))))
        res["reject_rate_mcse_max"] = max(se(v) for v in res["reject_rate"].values())
        out[name] = res
        print(name, res, flush=True)
    run.save("idea1_sim.json", out)
