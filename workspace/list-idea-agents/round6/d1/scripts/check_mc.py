"""d1-2 sample-level check (ADEMP in ademp_mc.md)."""
import sys, os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "..", "sandbox", "fields", "list_experiments", "pipeline")); sys.path.insert(0, HERE)
from runstamp import Run
from finfo import geom, I_unknown_list

def ml_indep(cc, ct, J, iters=3000, tol=1e-12):
    f = (cc + ct[:J + 1] + 0.5); f /= f.sum(); pi = 0.1
    for _ in range(iters):
        num1 = pi * np.r_[0, f]; num0 = (1 - pi) * np.r_[f, 0]; w = num1 / np.maximum(num1 + num0, 1e-300)
        t1 = ct * w; t0 = ct * (1 - w)
        pin = t1.sum() / ct.sum()
        fn = cc + t0[:J + 1] + t1[1:]; fn = fn / fn.sum()
        if abs(pin - pi) < tol and np.abs(fn - f).max() < tol: pi, f = pin, fn; break
        pi, f = pin, fn
    return pi

with Run(__file__, seed=99, root=os.path.join(ROOT, "results")) as run:
    rng = np.random.default_rng(99); J = 4; n = 2000; lam = 0.5; reps = 400
    fA = geom(J, 0.5); fB = geom(J, 0.8)
    out = {}
    for name, pi, fhold in [("D0_null", 0.0, fA), ("D1_indep", 0.2, fA), ("D2_dependent", 0.2, fB)]:
        ml, dm = [], []
        for _ in range(reps):
            nt = rng.binomial(n, lam); nc = n - nt
            Tc = rng.random(nc) < pi   # control arm: same joint law of (X,T), T unobserved (no design effect)
            xc = np.where(Tc, rng.choice(J + 1, size=nc, p=fhold), rng.choice(J + 1, size=nc, p=fA))
            T = rng.random(nt) < pi
            xt = np.where(T, rng.choice(J + 1, size=nt, p=fhold), rng.choice(J + 1, size=nt, p=fA))
            yt = xt + T
            cc = np.bincount(xc, minlength=J + 1).astype(float); ct = np.bincount(yt, minlength=J + 2).astype(float)
            ml.append(ml_indep(cc, ct, J)); dm.append(yt.mean() - xc.mean())
        ml, dm = np.array(ml), np.array(dm)
        Iu = I_unknown_list(fA, max(pi, 1e-9), lam) if pi > 0 else None
        def summ(e):
            v = e.var(ddof=1)
            return dict(bias=float(e.mean() - pi), bias_mcse=float(e.std(ddof=1) / np.sqrt(reps)), nVar=float(n * v),
                        nVar_mcse=float(n * v * np.sqrt(2 / (reps - 1))))
        out[name] = dict(pi=pi, ML_indep=summ(ml), DiM=summ(dm), one_over_I_unk=(1 / Iu if Iu else None))
    run.save("results.json", out); print(json.dumps(out, indent=1)); print(run.stamp)
