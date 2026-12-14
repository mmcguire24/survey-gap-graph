"""A4-2 simulation (ADEMP plan in NOTES.md), one cell per run: python idea2_sim.py <DGM> <eps>.
Coverage of the true prevalence and width: CC confidence set vs DiM t-interval vs percentile bootstrap of the
plug-in sharp-bound endpoints (infeasible resamples dropped) vs plug-in bounds widened by 1.96 SE(DiM)."""
import sys, os, zlib, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a4core as C, dgm
sys.path.insert(0, C.PIPE)
from runstamp import Run

name, eps = sys.argv[1], float(sys.argv[2])
REPS, N, B = int(os.environ.get("REPS", 400)), 600, 200


def dim_se(c0, c1):
    out = []
    for c in (c0, c1):
        y = np.arange(len(c)); n = c.sum(); mu = y @ c / n
        out.append(((y - mu) ** 2 @ c / (n - 1)) / n)
    d = np.arange(len(c1)) @ c1 / c1.sum() - np.arange(len(c0)) @ c0 / c0.sum()
    return d, float(np.sqrt(sum(out)))


with Run(__file__, data=[C.LISTS], seed=zlib.crc32(f"{name}|{eps}".encode()), root=os.path.join(C.HERE, "results")) as run:
    rng = np.random.default_rng(zlib.crc32(f"{name}|{eps}".encode()))
    q0, q1, pi = dgm.DGMS[name]()
    idset = C.reduced_bounds(q0, q1, eps)
    R = {m: [] for m in ("cc", "dim", "boot", "naive")}
    for r in range(REPS):
        c0, c1 = dgm.sample(q0, q1, N, N, rng)
        R["cc"].append(C.cc_ci_fast(c0, c1, eps))
        d, se = dim_se(c0, c1)
        R["dim"].append((d - 1.96 * se, d + 1.96 * se))
        pb = C.reduced_bounds(c0 / N, c1 / N, eps)
        R["naive"].append((pb[0] - 1.96 * se, pb[1] + 1.96 * se) if pb else (None, None))
        lo, hi = [], []
        for b in range(B):
            b0, b1 = rng.multinomial(N, c0 / N), rng.multinomial(N, c1 / N)
            x = C.reduced_bounds(b0 / N, b1 / N, eps)
            if x:
                lo.append(x[0]); hi.append(x[1])
        R["boot"].append((float(np.quantile(lo, 0.025)), float(np.quantile(hi, 0.975))) if len(lo) >= 20 else (None, None))
    out = dict(dgm=name, eps=eps, pi=pi, identified_set=idset, reps=REPS, n_per_arm=N, B=B)
    for m, ivs in R.items():
        cov = np.array([iv[0] is not None and iv[0] - 1e-9 <= pi <= iv[1] + 1e-9 for iv in ivs])
        w = [iv[1] - iv[0] for iv in ivs if iv[0] is not None]
        out[m] = dict(coverage=float(cov.mean()), mcse=float(np.sqrt(cov.mean() * (1 - cov.mean()) / REPS)),
                      median_width=float(np.median(w)) if w else None,
                      empty_share=float(np.mean([iv[0] is None for iv in ivs])))
    print(out)
    run.save(f"idea2_sim_{name}_{eps}.json", out)
