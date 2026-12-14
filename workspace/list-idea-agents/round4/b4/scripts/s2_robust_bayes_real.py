"""b4 / RB1 on real data: Giacomini-Kitagawa robust-Bayes analysis of the W1-budget list model on the 31 datasets,
plus the posterior probability that some design effect is required, and the same on placebo splits
(artefact_check.placebo_split: no sensitive item, so no design effect and prevalence 0).
Posterior: independent Dirichlet(n + 1/2) for the two arms' count distributions, R = 4000 draws, seed 11."""
import numpy as np, otlib as O, bayeslib as B
import runstamp
import artefact_check as A

R, SEED, WS = 4000, 11, (0.0, 0.02, 0.05)
with runstamp.Run(__file__, data=[O.LISTS], seed=SEED, root=O.RESULTS) as run:
    rng = np.random.default_rng(SEED)
    rows = []
    for key in O.D.datasets():
        raw = O.D.load(key, coordinate="raw"); d = O.D.load(key, coordinate="engine")
        n0 = np.asarray(raw["n0"], float); n1 = np.asarray(raw["n1"], float)
        if not raw.get("affirmative", True):
            n0, n1 = n0[::-1], n1[::-1]
        Q0, Q1 = B.dirichlet(rng, n0, R), B.dirichlet(rng, n1, R)
        _, _, wm = O.vec_bounds(Q0, Q1, 0.0)
        s = O.pieces(d.q0, d.q1)
        _, _, nzero, (s0, s1) = B.bi_projection(d.q0, d.q1)
        row = dict(key=key, J=s["J"], n0=int(n0.sum()), n1=int(n1.sum()), W1min_plugin=s["W1min"],
                   p_post_de_needed=float((wm > 1e-12).mean()), p_post_de_gt_001=float((wm > 0.01).mean()),
                   post_mean_W1min=float(wm.mean()),
                   min_bi_share=float(min(np.min(np.cumsum(d.q0) - np.cumsum(d.q1)[:s["J"] + 1]),
                                          np.min(np.cumsum(d.q1)[:s["J"] + 1] - np.concatenate([[0], np.cumsum(d.q0)[:s["J"]]])))),
                   by_w={})
        for w in WS:
            g = B.gk(Q0, Q1, w)
            row["by_w"][w] = dict(plugin=O.w1_bounds_transport(d.q0, d.q1, w), gk=g,
                                  bonf=B.bonferroni_projection(d.q0, d.q1, n0.sum(), n1.sum(), w))
        rows.append(row)
    # placebo: 5 splits per dataset
    plac = []
    for key in O.D.datasets():
        for r in range(5):
            p = A.placebo_split(key, seed=100 + r)
            raw = O.D.load(key, coordinate="raw")
            cnt0 = np.round(p.q0 * 0 + np.asarray(p.n0, float)); cnt1 = np.asarray(p.n1, float)
            Q0, Q1 = B.dirichlet(rng, cnt0, R), B.dirichlet(rng, cnt1, R)
            _, _, wm = O.vec_bounds(Q0, Q1, 0.0)
            plac.append(dict(key=key, rep=r, W1min_plugin=O.pieces(p.q0, p.q1)["W1min"],
                             p_post_de_needed=float((wm > 1e-12).mean()), p_post_de_gt_001=float((wm > 0.01).mean())))
    pr = np.array([x["p_post_de_needed"] for x in rows]); pp = np.array([x["p_post_de_needed"] for x in plac])
    summ = dict(n_datasets=len(rows),
                real=dict(n_p_de_needed_gt_095=int((pr > 0.95).sum()), n_p_de_needed_gt_050=int((pr > 0.5).sum()),
                          median_p=float(np.median(pr)),
                          n_p_de_gt_001_gt_095=int(sum(x["p_post_de_gt_001"] > 0.95 for x in rows))),
                placebo=dict(n=len(plac), share_p_de_needed_gt_095=float((pp > 0.95).mean()),
                             share_p_gt_050=float((pp > 0.5).mean()), median_p=float(np.median(pp)),
                             share_p_de_gt_001_gt_095=float(np.mean([x["p_post_de_gt_001"] > 0.95 for x in plac]))))
    for w in WS:
        diffs_lo, diffs_hi, inside, empt = [], [], 0, []
        for x in rows:
            g, p = x["by_w"][w]["gk"], x["by_w"][w]["plugin"]
            empt.append(g["p_empty"])
            if g["mean_set"] is not None and p is not None:
                diffs_lo.append(g["mean_set"][0] - p[0]); diffs_hi.append(p[1] - g["mean_set"][1])
                inside += (g["mean_set"][0] >= p[0] - 1e-12) and (g["mean_set"][1] <= p[1] + 1e-12)
        wid = lambda b: None if b is None else b[1] - b[0]
        gkw = [wid(x["by_w"][w]["gk"]["region"]) for x in rows if x["by_w"][w]["gk"]["region"]]
        bfw = [wid(x["by_w"][w]["bonf"]) for x in rows if x["by_w"][w]["bonf"]]
        summ[f"w_{w}"] = dict(n_both=len(diffs_lo), n_gk_mean_set_inside_plugin=int(inside),
                              median_inward_lo=float(np.median(diffs_lo)), median_inward_hi=float(np.median(diffs_hi)),
                              median_p_empty=float(np.median(empt)), n_p_empty_gt_05=int(sum(e > 0.5 for e in empt)),
                              median_gk_region_width=float(np.median(gkw)) if gkw else None,
                              median_bonf_width=float(np.median(bfw)) if bfw else None,
                              n_gk_region=len(gkw), n_bonf=len(bfw))
    run.save("rows.json", rows); run.save("placebo.json", plac); run.save("summary.json", summ)
    print(run.stamp)
    import json; print(json.dumps(summ, indent=1))
