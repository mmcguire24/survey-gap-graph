"""C5-HYB simulation: size and power of the three hybrid tests (mean, trait-resolved mean, full distribution)
for a list crossed within respondent with a known-probability question. Runs inside runstamp.Run."""
import sys, os, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/refute/r4/work/sandbox/fields/list_experiments/pipeline")
import hyb as H
from runstamp import Run

ROOT = os.path.join(os.path.dirname(HERE), "results")
REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
J, PI = 4, 0.3
I = np.eye(J + 1)


def comp(f, pi=PI, t0=.45, dt=.1):
    g = H.DGP(J, pi, t0, dt, I, H.transition(J, "down", f, 1))
    fp = f * pi * (1 - g.P0[1][0]) / ((1 - pi) * (1 - g.P0[0][J]))
    return H.DGP(J, pi, t0, dt, H.transition(J, "up", fp, 0), H.transition(J, "down", f, 1), f"D1_compensating_f{f}")


DGMS = {
    "D0_null": H.DGP(J, PI, .45, .1, I, I, "D0_null"),
    "D0b_null_sparse": H.DGP(J, 0.1, .2, .1, I, I, "D0b_null_sparse"),
    "D1_compensating": comp(0.3),
    "D2_spread_holders": H.DGP(J, PI, .45, .1, I, H.transition(J, "spread", 0.4, 1), "D2_spread_holders"),
    "D3_deflation_holders": H.DGP(J, PI, .45, .1, I, H.transition(J, "down", 0.3, 1), "D3_deflation_holders"),
}
QQ = {"direct_b1": H.rr_params("direct"), "forced_b0.75": H.rr_params("forced", b=.75),
      "crosswise_p0.8": H.rr_params("crosswise", p=.8), "forced_b0.5": H.rr_params("forced", b=.5)}
NS = [1000, 2000, 4000]

with Run(__file__, seed=20261213, root=ROOT) as run:
    rng = np.random.default_rng(20261213)
    pop = {}
    for k, g in DGMS.items():
        q0, q1 = g.list_law()
        inv, mn = H.list_invisible(J, q0, q1)
        pop[k] = dict(eps_hyb=g.eps_hyb(), Delta0=g.deltas()[0], Delta1=g.deltas()[1],
                      dim_bias=float(np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0 - g.pi), pi=g.pi,
                      list_invisible=inv, min_bi_share=mn)
    rows = []
    t0 = time.time()
    for qk, (a, b) in QQ.items():
        A = H.constraint_matrices(J, a, b)
        for k, g in DGMS.items():
            for n in NS:
                rej = {m: 0 for m in ("mean", "trait", "full_s0", "full_s05", "full_null")}
                for r in range(REPS):
                    Y, R, T, Z = g.sample(n, a, b, rng)
                    c = H.cell_counts(Y, R, T, J)
                    rej["mean"] += H.wald(c, A["mean"])[2] < .05
                    rej["trait"] += H.wald(c, A["trait"])[2] < .05
                    rej["full_s0"] += H.wald(c, A["full"])[2] < .05
                    rej["full_s05"] += H.wald(c, A["full"], smooth=.5)[2] < .05
                    rej["full_null"] += H.wald_null(c, A["full"], J, a, b)[2] < .05
                for m, v in rej.items():
                    p = v / REPS
                    rows.append(dict(question=qk, a=a, b=b, dgm=k, n=n, method=m, reject=p,
                                     mcse=float(np.sqrt(p * (1 - p) / REPS)), reps=REPS))
                print(qk, k, n, {m: round(v / REPS, 3) for m, v in rej.items()}, round(time.time() - t0), flush=True)
    run.save("population.json", pop)
    run.save("rejection_rates.json", rows)
    print(run.dir)
