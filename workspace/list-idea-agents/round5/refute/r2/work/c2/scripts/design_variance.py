"""c2-1 design claim: at a fixed total N, the 3-arm two-point (impossible k1=0, certain k2=1) calibration under
optimal allocation has the same first-order SD as the 2-arm additive placebo correction when the holder gap is 0;
interior known-prevalence pairs (independent Bernoulli(k) items, e.g. birth-month halves) cost more.
Closed form: V* = (sigma_S + |1-rho| sigma_1 + |rho| sigma_2)^2 / (N (1+gamma)^2), rho = (pi-k1)/(k2-k1)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/sandbox/fields/list_experiments/pipeline")
from runstamp import Run
import calib_common as G

NTOT, REPS, DGM, B1 = 3000, 4000, 1, 0.0


def sds(rng, b0, k):
    big = 400000
    return float(G.arm_counts(rng, big, b0, B1, DGM, "K", k=k).std()) if k not in (0,) else float(G.arm_counts(rng, big, b0, B1, DGM, "P").std())


def alloc(weights):
    w = np.array(weights, float); n = np.maximum(np.round(NTOT * w / w.sum()).astype(int), 30)
    n[0] += NTOT - n.sum(); return n


def run_design(rng, b0, pi, k1, k2, n):
    est = []
    for _ in range(REPS):
        S = G.arm_counts(rng, n[0], b0, B1, DGM, "S").mean()
        K1 = (G.arm_counts(rng, n[1], b0, B1, DGM, "P") if k1 == 0 else G.arm_counts(rng, n[1], b0, B1, DGM, "K", k=k1)).mean()
        if k2 is None:
            est.append(S - K1)
        else:
            K2 = G.arm_counts(rng, n[2], b0, B1, DGM, "K", k=k2).mean()
            est.append(k1 + (k2 - k1) * (S - K1) / (K2 - K1))
    e = np.array(est)
    return float(e.mean() - pi), float(e.std())


if __name__ == "__main__":
    with Run(__file__, seed=7, root=os.path.join(HERE, "..", "results")) as run:
        rng = np.random.default_rng(7)
        out = []
        for pi in (0.1, 0.3):
            b0 = G.b0_for(pi, B1)
            sS = float(G.arm_counts(rng, 400000, b0, B1, DGM, "S").std())
            sig = {k: sds(rng, b0, k) for k in (0, 0.25, 0.5, 0.75, 1)}
            rows = []
            # additive 2-arm, optimal allocation
            n = alloc([sS, sig[0]]); b, sd = run_design(rng, b0, pi, 0, None, n)
            th = (sS + sig[0]) / np.sqrt(NTOT)
            rows.append(dict(design="additive S,P (optimal alloc)", n=n.tolist(), bias=b, sd=sd, sd_closed_form=th))
            for (k1, k2) in ((0, 1), (0, 0.5), (0.25, 0.75), (0.5, 1)):
                rho = (pi - k1) / (k2 - k1)
                n = alloc([sS, abs(1 - rho) * sig[k1], abs(rho) * sig[k2]])
                b, sd = run_design(rng, b0, pi, k1, k2, n)
                th = (sS + abs(1 - rho) * sig[k1] + abs(rho) * sig[k2]) / np.sqrt(NTOT)
                rows.append(dict(design=f"ratio k=({k1},{k2}) (optimal alloc)", n=n.tolist(), bias=b, sd=sd, sd_closed_form=float(th)))
            n = np.array([1000, 1000, 1000]); b, sd = run_design(rng, b0, pi, 0, 1, n)
            rho = pi; th = np.sqrt(sS**2 / 1000 + (1 - rho)**2 * sig[0]**2 / 1000 + rho**2 * sig[1]**2 / 1000)
            rows.append(dict(design="ratio k=(0,1) equal alloc", n=n.tolist(), bias=b, sd=sd, sd_closed_form=float(th)))
            for r in rows:
                print(pi, r, flush=True)
            out.append(dict(pi=pi, sigma_S=sS, sigma_k=sig, rows=rows))
        run.save("design_variance.json", dict(N_total=NTOT, reps=REPS, dgm=DGM, b1=B1, results=out))
