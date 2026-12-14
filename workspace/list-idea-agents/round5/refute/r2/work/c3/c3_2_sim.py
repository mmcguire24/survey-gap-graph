"""c3-2 simulation (ADEMP in ideas.json): size and power of the three stratum-profile tests for verified
holders, NO design effect built into every DGP; the liar structure is what is tested.
Control law: ACCG list 2 control arm, main wave, all respondents (J = 3), and RIS16 (J = 4, engine coordinate).
Profiles: ceiling-only (lambda_J = 0.4, else 0); uniform (0.15 everywhere); decreasing (0.3,0.2,0.1,0[,0]).
n = number of verified holders (split 50/50): 300, 1000, 3000. 2000 reps."""
import os
import numpy as np
import pandas as pd
from common import D, runstamp, RESULTS, LISTS, SEED_DATA
from profile_tests import profile

ACCG = os.path.join(SEED_DATA, "accg15_main.csv")


def draw(p, lam, n, rng):
    J = len(p) - 1
    y0 = rng.choice(J + 1, size=n, p=p)
    w = rng.random(n) < lam[y0]
    T = rng.permutation(n) < n // 2
    ans = np.where(T, y0 + 1 - w, y0)
    return ans[T], ans[~T]


with runstamp.Run(__file__, data=[LISTS, ACCG, os.path.join(os.path.dirname(os.path.abspath(__file__)), "profile_tests.py")], seed=4, root=RESULTS) as run:
    rng = np.random.default_rng(4)
    a = pd.read_csv(ACCG)
    c2 = a[a.list2treat == 0].list2N.dropna().astype(int)
    p_accg = np.bincount(c2, minlength=4)[:4] / len(c2)
    p_ris = np.asarray(D.load("RIS16", coordinate="engine").q0)
    laws = {"ACCG15_2": p_accg, "RIS16": p_ris}
    rows = []
    for law, p in laws.items():
        J = len(p) - 1
        prof = {"ceiling": np.r_[np.zeros(J), 0.4], "uniform": np.full(J + 1, 0.15),
                "decreasing": np.clip(0.3 - 0.1 * np.arange(J + 1), 0, None)}
        for name, lam in prof.items():
            for n in (300, 1000, 3000):
                rej = {"ceil": 0, "unif": 0, "li": 0}
                for _ in range(2000):
                    t, c = draw(p, lam, n, rng)
                    o = profile(t, c, J, "holders")
                    rej["ceil"] += o["ceil_p"] < 0.05
                    rej["unif"] += o["unif_p"] < 0.05
                    rej["li"] += (o["li_p"] is not None and o["li_p"] < 0.05)
                r = dict(law=law, profile=name, n=n, **{k: v / 2000 for k, v in rej.items()})
                rows.append(r); print(r, flush=True)
    run.save("c3_2_sim.json", dict(reps=2000, p_accg=p_accg.tolist(), p_ris=p_ris.tolist(), rows=rows,
                                   nulls={"ceil": "ceiling", "unif": "uniform", "li": "ceiling, uniform (boundary)"}))
    print(run.stamp)
