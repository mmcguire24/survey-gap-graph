"""C9 refinement: the placebo threshold and the real-data posterior P(W1min > 0) both with R = 10000 posterior draws,
620 placebo splits with independent seeds per dataset (a fresh seed tree, not the c7_c10 one), and a bootstrap over
splits for the threshold's Monte Carlo error."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

RP = 10000


def p_pos(rng, a0, a1, R):
    return float(np.mean(C.w1min(C.dirichlet(rng, a0, R), C.dirichlet(rng, a1, R)) > 1e-12))


with C.Run(__file__, data=[C.LISTS], seed=9090, root=C.RESULTS) as run:
    ss = np.random.SeedSequence(9090)
    keys = C.D.datasets()
    kids = ss.spawn(len(keys) + 1)
    rng = np.random.default_rng(kids[0])
    P = []
    for k, sq in zip(keys, kids[1:]):
        rk = np.random.default_rng(sq); raw = C.D.load(k, "raw")
        for r in range(20):
            a0, a1 = C.placebo(raw["n0"], rk)
            P.append(p_pos(rk, a0, a1, RP))
    P = np.array(P)
    thr = float(np.quantile(P, 0.95))
    boot = [np.quantile(rng.choice(P, len(P)), 0.95) for _ in range(2000)]
    real = {k: p_pos(rng, *C.engine_counts(k)[:2], R=RP) for k in keys}
    top = sorted(real.items(), key=lambda t: -t[1])[:5]
    out = dict(R=RP, placebo_q95=thr, q95_boot_se=float(np.std(boot)), q95_boot_90ci=[float(np.quantile(boot, .05)), float(np.quantile(boot, .95))],
               share_placebo_above_RIS16=float(np.mean(P >= real["RIS16"])),
               keys_above=[k for k, v in real.items() if v > thr], top=top)
    run.save("c9_refine.json", out)
    print(json.dumps(out, indent=1))
