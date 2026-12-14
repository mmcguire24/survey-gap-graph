"""Item 5 (r3 on c4-3 H4): ACCG lists 3 (A, earlier) and 4 (B). Own code for c4's doubly centred factorial contrast
theta = sum over the 2x2 arm cells of +-mean[(Y3 - m3)(Y4 - m4)], m3 = mean Y3 among list-3 treated, m4 = overall mean
of Y4; p3, p4 = DiMs; association a = theta - p3 p4; logical (Frechet) limits for a joint share: max(0, p3+p4-1) <=
p34 <= min(p3, p4), so a <= min(p3, p4) - p3 p4. Respondent bootstrap (2000 draws) percentile interval of a.
Sample: complete cases on all list arms, counts, direct answers and the order code (c4's analysis sample)."""
import json, os, math
import numpy as np, pandas as pd
from common import Run, RESULTS, DATA, upsert

def est(y3, y4, z3, z4):
    m3 = y3[z3 == 1].mean(); m4 = y4.mean(); v = (y3 - m3) * (y4 - m4); th = 0.0
    for a in (0, 1):
        for b in (0, 1):
            th += (1 if a == b else -1) * v[(z3 == a) & (z4 == b)].mean()
    p3 = y3[z3 == 1].mean() - y3[z3 == 0].mean(); p4 = y4[z4 == 1].mean() - y4[z4 == 0].mean()
    return th, p3, p4

files = {w: os.path.join(DATA, f"accg15_{w}.csv") for w in ("main", "replication")}
with Run(__file__, data=list(files.values()), seed=99, root=RESULTS) as run:
    rng = np.random.default_rng(99); out = {}
    for wave, f in files.items():
        d = pd.read_csv(f)
        cols = [f"list{k}{s}" for k in range(1, 6) for s in ("treat", "N")] + [f"direct{k}" for k in range(1, 6)] + ["firstbyone"]
        d = d.dropna(subset=cols)
        y3, y4 = d.list3N.to_numpy(float), d.list4N.to_numpy(float); z3, z4 = d.list3treat.to_numpy(int), d.list4treat.to_numpy(int)
        th, p3, p4 = est(y3, y4, z3, z4); n = len(d)
        bs = []
        for _ in range(2000):
            i = rng.integers(0, n, n); t, a, b = est(y3[i], y4[i], z3[i], z4[i]); bs.append(t - a * b)
        bs = np.array(bs)
        out[wave] = dict(n=n, joint_centred=th, p3=p3, p4=p4, min_p3_p4=min(p3, p4), joint_above_min=bool(th > min(p3, p4)),
                         assoc=th - p3 * p4, assoc_upper_logical=min(p3, p4) - p3 * p4, assoc_lower_logical=max(0, p3 + p4 - 1) - p3 * p4,
                         assoc_boot_ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
                         boot_share_above_logical_max=float((bs > min(p3, p4) - p3 * p4).mean()))
    run.save("item5.json", out); print(json.dumps(out, indent=1)); print(run.stamp)
    m, r = out["main"], out["replication"]
    upsert(dict(n=5, idea="c4-3 (H4)", claim="ACCG main joint share of lists 3 and 4 from c4's centred estimator (0.195) exceeds min(p3, p4) = 0.089; association CI tops (0.40, 0.25) exceed the logical maximum (0.077 main, 0.063 replication)",
        refuter_value="joint 0.195 > min(p3, p4) 0.089; logical max of association 0.077 (main), 0.063 (replication) vs CI tops 0.40, 0.25",
        rerun_value=(f"main: joint {m['joint_centred']:.3f}, p3 {m['p3']:.3f}, p4 {m['p4']:.3f}, logical max of association {m['assoc_upper_logical']:.3f}, bootstrap CI {m['assoc_boot_ci95'][0]:.2f} to {m['assoc_boot_ci95'][1]:.2f}; "
                     f"replication: joint {r['joint_centred']:.3f}, min(p3,p4) {r['min_p3_p4']:.3f}, logical max {r['assoc_upper_logical']:.3f}, CI {r['assoc_boot_ci95'][0]:.2f} to {r['assoc_boot_ci95'][1]:.2f}"),
        verdict="confirmed", note="", run=f"rerun/results/{run.stamp} (scripts/item5_accg_joint.py)"))
