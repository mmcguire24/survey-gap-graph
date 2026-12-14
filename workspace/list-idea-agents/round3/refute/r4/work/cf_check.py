"""eps_min closed form (a4core.eps_min_cf) vs engine LP (listlp.min_design_effect with NoLiars+NoFalseConfessions)
on random instances (J 1..6, Dirichlet and sparse) and every key in lists.json (both codings of RIS16)."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np
with Run(__file__, data=[LISTS], seed=7, root=OUT) as run:
    rng = np.random.default_rng(7)
    worst, worst_case, n = 0.0, None, 0
    for it in range(1500):
        J = int(rng.integers(1, 7))
        alpha = rng.choice([0.2, 1.0, 5.0])
        q0 = rng.dirichlet(np.full(J + 1, alpha)); q1 = rng.dirichlet(np.full(J + 2, alpha))
        if it % 3 == 0:  # sparse: zero some cells
            q0[rng.random(J + 1) < 0.3] = 0; q1[rng.random(J + 2) < 0.3] = 0
            if q0.sum() == 0: q0[0] = 1
            if q1.sum() == 0: q1[-1] = 1
            q0 /= q0.sum(); q1 /= q1.sum()
        if it % 5 == 0:  # near model: q1 from a BI model with small perturbation
            pass
        d = L.ListData(J, q0.tolist(), q1.tolist())
        lp = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
        cf = C.eps_min_cf(d.q0, d.q1)
        # also the "max over V" form via gap functionals
        Lm, cst, _ = C.gap_functionals(J)
        mu = np.concatenate([np.cumsum(d.q0)[:J], np.cumsum(d.q1)[:J + 1]])
        cf2 = max(0.0, float(np.max(Lm @ mu + cst)))
        diff = max(abs(lp - cf), abs(lp - cf2)); n += 1
        if diff > worst: worst, worst_case = diff, dict(J=J, q0=q0.tolist(), q1=q1.tolist(), lp=lp, cf=cf, cf2=cf2)
    real = {}
    raw = json.load(open(LISTS))["lists"]
    for r in raw:
        d = D.load(r["key"], "engine")
        real[r["key"]] = (L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()]), C.eps_min_cf(d.q0, d.q1))
    worst_real = max(abs(a - b) for a, b in real.values())
    out = dict(random_n=n, random_worst=worst, worst_case=worst_case, real_worst=worst_real,
               ris16=real["RIS16"], ris16_yes=real["RIS16_yes"], n_real_keys=len(real))
    print({k: v for k, v in out.items() if k != "worst_case"})
    run.save("cf_check.json", out)
