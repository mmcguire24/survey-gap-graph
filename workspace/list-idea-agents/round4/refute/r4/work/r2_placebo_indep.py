"""r4: are artefact_check.placebo_split splits independent across datasets? The splitter shuffles each list's
control respondents (sorted by count) with default_rng(seed); the same seed gives related permutations for
similar N, so one seed can skew every list's split the same way. (a) rates by seed on the b4 placebo design
(seeds 100-104); (b) the same statistics on independent splits (SeedSequence per dataset and rep, 20 each).
NoLiars + NoFalseConfessions throughout."""
import os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, common as C
import listdata as D, artefact_check as A, runstamp
import r1_lib as G

def split(key, ss):
    raw = D.load(key, "raw"); n0 = np.asarray(raw["n0"], int)
    people = np.repeat(np.arange(len(n0)), n0); rng = np.random.default_rng(ss); rng.shuffle(people)
    h = len(people) // 2
    a = np.bincount(people[:h], minlength=len(n0)); b = np.bincount(people[h:], minlength=len(n0))
    return raw["J"], a, np.concatenate([b, [0]])

with runstamp.Run(__file__, data=[C.LISTS], seed=2024, root=C.RESULTS) as run:
    rng = np.random.default_rng(2024)
    keys = D.datasets()
    # (a) b4 design, by seed
    by_seed = {}
    for r in range(5):
        g = b = 0; dz = []
        for key in keys:
            p = A.placebo_split(key, seed=100 + r); c0, c1 = np.array(p.n0), np.array(p.n1)
            g += G.post_p(rng, c0, c1) > 0.95; b += G.bonf_test(c0 / c0.sum(), c1 / c1.sum(), c0.sum(), c1.sum())
            dz.append(float(np.arange(len(c0)) @ c0 / c0.sum() - np.arange(len(c1)) @ c1 / c1.sum()))
        by_seed[100 + r] = dict(gk=g / len(keys), bonf=b / len(keys), mean_count_diff=float(np.mean(dz)),
                                n_first_half_higher=int(sum(x > 0 for x in dz)))
    # (b) independent splits
    root = np.random.SeedSequence(777)
    rows = []
    for i, key in enumerate(keys):
        for r, ss in enumerate(root.spawn(20)):
            J, c0, c1 = split(key, ss)
            q0, q1 = c0 / c0.sum(), c1 / c1.sum()
            row = dict(key=key, rep=r, J=J, p=G.post_p(rng, c0, c1),
                       bonf=G.bonf_test(q0, q1, c0.sum(), c1.sum()), unadj=G.bonf_test(q0, q1, c0.sum(), c1.sum(), adjust=False))
            if r < 3:
                tvmin = C.coupling_lp(q0, q1, "tv", objective="mincost"); w1min = C.coupling_lp(q0, q1, "w1", objective="mincost")
                eps = max(tvmin, w1min) + 0.05
                tv = C.coupling_lp(q0, q1, "tv", budget=eps); d1 = C.coupling_lp(q0, q1, "tv", budget=eps, maxdisp=1)
                row["ratio"] = (tv[1] - tv[0]) / (d1[1] - d1[0])
            rows.append(row)
        root = root  # spawn continues the sequence
    pp = np.array([x["p"] for x in rows])
    rat = np.array([x["ratio"] for x in rows if "ratio" in x])
    summ = dict(b4_design_by_seed=by_seed,
                indep=dict(n=len(rows), gk_gt_095=float((pp > 0.95).mean()), bonf=float(np.mean([x["bonf"] for x in rows])),
                           unadj=float(np.mean([x["unadj"] for x in rows])),
                           gk_by_J={J: float(np.mean([x["p"] > 0.95 for x in rows if x["J"] == J])) for J in (3, 4)},
                           gk_threshold_5pct=float(np.quantile(pp, 0.95)),
                           tv_ratio=dict(n=len(rat), median=float(np.median(rat)), min=float(rat.min()), max=float(rat.max()))))
    run.save("rows.json", rows); run.save("summary.json", summ)
    print(run.stamp); print(json.dumps(summ, indent=1))
