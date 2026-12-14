"""C5-ADM simulation: size and power of ACCG Placebo Test I (mean) vs permutation mean, chi-square and KS tests of
the full shift-by-one law among direct admitters. Admitter control-count laws are the ACCG main-wave admitter
control-arm laws of list 2 (J=3) and list 5 (J=4). Runs inside runstamp.Run."""
import sys, os, time
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/refute/r4/work/sandbox/fields/list_experiments/pipeline")
import adm as A
import hyb as H
from runstamp import Run

DATA = "/mnt/project-files/list-idea-agents/round5/seed/data/accg15_main.csv"
ROOT = os.path.join(os.path.dirname(HERE), "results")
REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
B = int(sys.argv[2]) if len(sys.argv) > 2 else 500

with Run(__file__, data=[DATA], seed=7, root=ROOT) as run:
    rng = np.random.default_rng(7)
    d = pd.read_csv(DATA).dropna()
    laws = {}
    for j, J in ((2, 3), (5, 4)):
        s = d[(d[f"direct{j}"] == 1) & (d[f"list{j}treat"] == 0)]
        laws[f"list{j}_J{J}"] = (J, np.bincount(s[f"list{j}N"].astype(int), minlength=J + 1)[:J + 1] / len(s))
    dgms = [("S0_null", "none", 0.0), ("S1_spread", "spread", 0.2), ("S1_spread", "spread", 0.4),
            ("S2_shift_down", "down", 0.1), ("S2_shift_down", "down", 0.2), ("S3_polar", "polar", 0.3)]
    pop, rows = {}, []
    t0 = time.time()
    for lk, (J, p0) in laws.items():
        for name, kind, f in dgms:
            K = H.transition(J, kind, f, 1)
            p1 = p0 @ K
            key = f"{lk}|{name}|f{f}"
            pop[key] = dict(J=J, p0=p0.tolist(), p1=p1.tolist(), TV=float(0.5 * np.abs(p1 - p0).sum()),
                            mean_shift=float(np.arange(J + 1) @ (p1 - p0)))
            C0 = np.cumsum(p0); C0[-1] = 1; CK = np.cumsum(K, 1); CK[:, -1] = 1
            for n in (60, 150, 300):
                rej = dict(accg_wald=0, mean_perm=0, chi2_perm=0, ks_perm=0)
                for r in range(REPS):
                    y0 = (rng.random(n)[:, None] > C0[None, :]).sum(1)
                    y1 = (rng.random(n)[:, None] > CK[y0]).sum(1)
                    T = np.zeros(n, int); T[rng.permutation(n)[: n // 2]] = 1
                    Y = np.where(T == 1, y1 + 1, y0)
                    rej["accg_wald"] += A.accg_placebo1(Y[T == 1].astype(float), Y[T == 0].astype(float))[2] < .05
                    pv = A.perm_tests(Y - T, T, B, rng)
                    for k, v in pv.items():
                        rej[k] += v < .05
                for m, v in rej.items():
                    p = v / REPS
                    rows.append(dict(law=lk, dgm=name, f=f, n_admitters=n, method=m, reject=p,
                                     mcse=float(np.sqrt(p * (1 - p) / REPS)), reps=REPS, perms=B))
                print(key, n, {m: round(v / REPS, 3) for m, v in rej.items()}, round(time.time() - t0), flush=True)
    run.save("population.json", pop)
    run.save("rejection_rates.json", rows)
    print(run.dir)
