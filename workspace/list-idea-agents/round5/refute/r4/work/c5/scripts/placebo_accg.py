"""Placebo splits on real ACCG data (the analogue of artefact_check.placebo_split, which cannot run here because
the engine needs scipy): within the control arm of each list, split respondents at random into pseudo-control and
pseudo-treated halves and add the direct answer D to the pseudo-treated count (no design effect by
construction). Rate at which the full hybrid permutation test and the admitter chi-square test reject at 0.05.
Also counts, per list and wave, the treated cells that no design effect can produce when no liars and no false
confessions are held on list and direct: treated admitters reporting 0 and treated non-admitters reporting J+1."""
import sys, os
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/refute/r4/work/sandbox/fields/list_experiments/pipeline")
import adm as A
from real_accg_lib import strata_perm_chi2
from runstamp import Run

DD = "/mnt/project-files/list-idea-agents/round5/seed/data/"
FILES = {"main": DD + "accg15_main.csv", "replication": DD + "accg15_replication.csv"}
ROOT = os.path.join(os.path.dirname(HERE), "results")
JS = {1: 4, 2: 3, 3: 4, 4: 3, 5: 4}
SPLITS, B = 40, 999

with Run(__file__, data=list(FILES.values()), seed=5, root=ROOT) as run:
    rng = np.random.default_rng(5)
    rows, cells = [], []
    for wave, path in FILES.items():
        d = pd.read_csv(path).dropna()
        for order, col in (("directs_first", "directsfirst"), ("lists_first", "listsfirst")):
            g = d[d[col] == 1]
            for j, J in JS.items():
                D = g[f"direct{j}"].values.astype(int); T = g[f"list{j}treat"].values.astype(int)
                Y = g[f"list{j}N"].values.astype(int)
                cells.append(dict(wave=wave, order=order, item=j, n=len(Y),
                                  treated_admitters_reporting_0=int(((T == 1) & (D == 1) & (Y == 0)).sum()),
                                  treated_nonadmitters_reporting_Jplus1=int(((T == 1) & (D == 0) & (Y == J + 1)).sum())))
                if order != "directs_first":
                    continue
                c = T == 0
                Yc, Dc = Y[c], D[c]
                rf = ra = 0
                for s in range(SPLITS):
                    Tp = np.zeros(len(Yc), int); Tp[rng.permutation(len(Yc))[: len(Yc) // 2]] = 1
                    Yp = Yc + Tp * Dc
                    rf += strata_perm_chi2(Yp - Tp * Dc, Tp, Dc, B, rng)[1] < .05
                    m = Dc == 1
                    ra += A.perm_tests((Yp - Tp)[m], Tp[m], B, rng)["chi2_perm"] < .05
                rows.append(dict(wave=wave, item=j, splits=SPLITS, full_reject=rf / SPLITS, admitter_chi2_reject=ra / SPLITS))
    tot_f = float(np.mean([r["full_reject"] for r in rows])); tot_a = float(np.mean([r["admitter_chi2_reject"] for r in rows]))
    run.save("placebo.json", dict(rows=rows, mean_full_reject=tot_f, mean_admitter_reject=tot_a,
                                  n_placebo_tests=len(rows) * SPLITS, impossible_cells=cells))
    print(pd.DataFrame(rows)); print("mean reject", tot_f, tot_a, "over", len(rows) * SPLITS)
    print(pd.DataFrame(cells).to_string())
    print(run.dir)
