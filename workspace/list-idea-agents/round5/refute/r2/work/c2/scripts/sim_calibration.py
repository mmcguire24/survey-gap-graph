"""c2-1 simulation: additive vs two-point (certain + impossible) calibration; CT test; support checks."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/sandbox/fields/list_experiments/pipeline")
from runstamp import Run
import calib_common as G

REPS, N = 2000, 1000
Z975 = 1.959963984540054


def one(rng, b0, b1, dgm, pi):
    S = G.arm_counts(rng, N, b0, b1, dgm, "S")
    P = G.arm_counts(rng, N, b0, b1, dgm, "P")
    K = G.arm_counts(rng, N, b0, b1, dgm, "K")
    s, p, k = S.mean(), P.mean(), K.mean()
    vs, vp, vk = S.var(ddof=1) / N, P.var(ddof=1) / N, K.var(ddof=1) / N
    add = s - p; se_add = np.sqrt(vs + vp)
    A, B = s - p, k - p
    rat = A / B
    # delta method, Cov(A,B) = vp
    se_rat = np.sqrt((vs + vp) / B**2 - 2 * A * vp / B**3 + A**2 * (vk + vp) / B**4)
    zct = (B - 1) / np.sqrt(vk + vp)
    return dict(add=add, add_cov=abs(add - pi) <= Z975 * se_add, add_w=2 * Z975 * se_add,
                rat=rat, rat_cov=abs(rat - pi) <= Z975 * se_rat, rat_w=2 * Z975 * se_rat,
                ct_rej=abs(zct) > Z975, supP=(P > G.J).any(), supK=(K == 0).any())


def summarize(rows, pi):
    out = {}
    for m in ("add", "rat"):
        e = np.array([r[m] for r in rows]); c = np.array([r[m + "_cov"] for r in rows], float)
        w = np.array([r[m + "_w"] for r in rows])
        out[m] = dict(bias=float(e.mean() - pi), bias_mcse=float(e.std() / np.sqrt(len(e))),
                      rmse=float(np.sqrt(((e - pi) ** 2).mean())), coverage=float(c.mean()),
                      cov_mcse=float(np.sqrt(c.mean() * (1 - c.mean()) / len(c))), width=float(w.mean()))
    for t in ("ct_rej", "supP", "supK"):
        r = np.array([x[t] for x in rows], float)
        out[t] = dict(rate=float(r.mean()), mcse=float(np.sqrt(r.mean() * (1 - r.mean()) / len(r))))
    return out


if __name__ == "__main__":
    with Run(__file__, seed=20261213, root=os.path.join(HERE, "..", "results")) as run:
        rng = np.random.default_rng(20261213)
        res = []
        for dgm in (0, 1, 2, 3, 4):
            for b1 in (0.0, 1.0):
                for pi in (0.0, 0.1, 0.3):
                    b0 = G.b0_for(pi, b1)
                    rows = [one(rng, b0, b1, dgm, pi) for _ in range(REPS)]
                    s = summarize(rows, pi)
                    res.append(dict(dgm=dgm, b1=b1, pi=pi, **s))
                    print(dgm, b1, pi, "add bias %.4f cov %.3f | rat bias %.4f cov %.3f w %.3f/%.3f | ct %.3f supP %.3f supK %.3f" % (
                        s['add']['bias'], s['add']['coverage'], s['rat']['bias'], s['rat']['coverage'],
                        s['add']['width'], s['rat']['width'], s['ct_rej']['rate'], s['supP']['rate'], s['supK']['rate']), flush=True)
        run.save("sim_calibration.json", dict(reps=REPS, n_per_arm=N, results=res))
