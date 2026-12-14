"""Refuter r2: decompose B2-RI's 'exactness costs power' (exact Bonferroni vs z Bonferroni vs ict.test port, same
populations and assignments) on a reduced grid (RIS16 and KCG97_1 control shapes, N in {500,1000}, b2's A1/A3 DGMs at
e in {0.06,0.10}, R=1000); placebo false-positive re-run (b2 ri_real design, 20 splits x 31 datasets, tau=0 and tau=1);
RIS16 E2 monitoring power re-run (400 sequences)."""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
import listdata as D
import b2lib as B
import avlib as AV
import artefact_check as A
from runstamp import Run

with Run(__file__, data=[LISTS], seed=21, root=RES) as run:
    rng = np.random.default_rng(21)
    out = {}
    rows = []
    for key in ("RIS16", "KCG97_1"):
        n0, n1, J = B.counts(key); q0 = n0 / n0.sum()
        for N in (500, 1000):
            N0 = N // 2
            for dgm in ("A1", "A3"):
                for e in (0.06, 0.10):
                    y0 = rng.choice(J + 1, size=N, p=q0); z = (rng.random(N) < 0.2).astype(int)
                    y1 = y0.copy(); m = rng.random(N) < e
                    if dgm == "A1": sel = m & (y0 >= 1); y1[sel] -= 1
                    else: sel = m & (y0 < J); y1[sel] += 1
                    Y1 = y1 + z
                    rej = dict(exact_bonf=0, z_bonf=0, ict=0)
                    R = 1000
                    for r in range(R):
                        ctrl = np.zeros(N, bool); ctrl[rng.permutation(N)[:N0]] = True
                        a0 = np.bincount(y0[ctrl], minlength=J + 1); a1 = np.bincount(Y1[~ctrl], minlength=J + 2)
                        rej["exact_bonf"] += B.exact_test(a0, a1)["bonf"] <= 0.05
                        rej["z_bonf"] += B.bi_test(a0, a1)["bonf"] <= 0.05
                        rej["ict"] += B.bi_ict_test(a0, a1)["bonferroni"] <= 0.05
                    rows.append(dict(key=key, N=N, dgm=dgm, e=e, **{k: v / R for k, v in rej.items()}))
                    print(rows[-1], flush=True)
    out["power_rows"] = rows
    out["power_mean"] = {m: float(np.mean([r[m] for r in rows])) for m in ("exact_bonf", "z_bonf", "ict")}
    # placebo
    pl = {"tau0": dict(exact=0, ict=0), "tau1": dict(exact=0, ict=0)}; n = 0
    for k in D.datasets():
        for r in range(20):
            n += 1
            d = A.placebo_split(k, r); a0, a1, J = B.counts_of(d)
            for lab, (x0, x1) in (("tau0", (a0, a1)), ("tau1", (a0, np.concatenate([[0], a1[:-1]])))):
                pl[lab]["exact"] += B.exact_test(x0, x1)["bonf"] <= 0.05
                pl[lab]["ict"] += B.bi_ict_test(x0, x1)["bonferroni"] <= 0.05
    out["placebo"] = {lab: {m: v / n for m, v in d.items()} for lab, d in pl.items()}; out["placebo_n"] = n
    print(out["placebo"], flush=True)
    # E2 RIS16
    n0, n1, J = B.counts("RIS16"); N = int(n0.sum() + n1.sum()); q0, q1 = n0 / n0.sum(), n1 / n1.sum()
    c0, c1 = np.cumsum(q0), np.cumsum(q1)
    def draw(W, rng):
        u = rng.random(len(W))
        return np.where(W == 1, np.searchsorted(c1, u * c1[-1], side="right"), np.searchsorted(c0, u * c0[-1], side="right"))
    r2 = AV.run_sequence(draw, 400, N, J, rng=rng, cells=True)
    ict = ex = 0
    for _ in range(400):
        m1 = rng.binomial(N, 0.5); a0 = rng.multinomial(N - m1, q0); a1 = rng.multinomial(m1, q1)
        ict += B.bi_ict_test(a0, a1)["bonferroni"] <= 0.05; ex += B.exact_test(a0, a1)["bonf"] <= 0.05
    out["RIS16_monitoring"] = dict(e2=float(np.mean(r2["stop2"] <= N)), ict=ict / 400, exact=ex / 400)
    print(out["power_mean"], out["RIS16_monitoring"])
    run.save("ri_power.json", out)
