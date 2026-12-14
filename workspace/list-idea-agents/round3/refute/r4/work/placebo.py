"""Placebo splits (artefact_check.placebo_split) over unique control arms, more splits than a4 (REPS per arm):
rate of CLR LCB > 0, CC rejection, plug-in > 0; mean plug-in and mean CLR p=0.5 estimate (to scale the 'sum over
31 datasets' headline at a true eps_min of 0). Also: are a4's 155 placebo lists distinct?"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import artefact_check as AC
import numpy as np, zlib
REPS = int(os.environ.get("REPS", 20))
with Run(__file__, data=[LISTS], seed=100, root=OUT) as run:
    keys = D.datasets()
    # duplicates in a4's design (5 splits, seed 100)
    sigs = [tuple(AC.placebo_split(k, 100 + r).n0) + tuple(AC.placebo_split(k, 100 + r).n1) for k in keys for r in range(5)]
    n_distinct = len(set(sigs))
    M = D.meta()
    arms, seen = [], set()
    for k in keys:
        a = M[k]["control_arm_id"]
        if a not in seen: seen.add(a); arms.append(k)
    rows = []
    rng = np.random.default_rng(100)
    for k in arms:
        for r in range(REPS):
            d = AC.placebo_split(k, (zlib.crc32(k.encode()) % 100000) * 100 + r) if os.environ.get('KEYSEED') else AC.placebo_split(k, 1000 + r)
            c0, c1 = np.asarray(d.n0, float), np.asarray(d.n1, float)
            m, S = C.cdf_moments(c0, c1), C.cdf_cov(c0, c1)
            Lm, cst, _ = C.gap_functionals(d.J)
            n = c0.sum() + c1.sum()
            a = C.clr_lcb(m, S, Lm, cst, 0.95, ndraw=5000, rng=rng, n_total=n)
            h = C.clr_lcb(m, S, Lm, cst, 0.5, ndraw=5000, rng=rng, n_total=n)
            cc = C.cc_eps(c0, c1, 0.0)
            rows.append(dict(key=k, lcb=a["value"], hmu=h["value"], plug=a["plug_in"], cc_p=cc["p"]))
    R = lambda f: float(np.mean([f(x) for x in rows]))
    per_arm_hmu = {k: float(np.mean([x["hmu"] for x in rows if x["key"] == k])) for k in arms}
    per_arm_plug = {k: float(np.mean([x["plug"] for x in rows if x["key"] == k])) for k in arms}
    # expected sum over the 31 datasets at true eps_min = 0 (placebo, each dataset gets its arm's mean)
    arm_of = {k: [a for a in arms if M[a]["control_arm_id"] == M[k]["control_arm_id"]][0] for k in keys}
    out = dict(keyseed=bool(os.environ.get("KEYSEED")), a4_placebo_lists=155, a4_placebo_distinct=n_distinct, n_arms=len(arms), reps_per_arm=REPS, n=len(rows),
               lcb_pos=R(lambda x: x["lcb"] > 1e-9), cc_reject=R(lambda x: x["cc_p"] < 0.05),
               plug_pos=R(lambda x: x["plug"] > 1e-9), hmu_pos=R(lambda x: x["hmu"] > 1e-9),
               mean_hmu=R(lambda x: x["hmu"]), mean_plug=R(lambda x: x["plug"]),
               null_sum_hmu_31=float(sum(per_arm_hmu[arm_of[k]] for k in keys)),
               null_sum_plug_31=float(sum(per_arm_plug[arm_of[k]] for k in keys)))
    out["lcb_pos_mcse"] = float(np.sqrt(out["lcb_pos"] * (1 - out["lcb_pos"]) / len(rows)))
    print(out)
    run.save("placebo.json", dict(summary=out, rows=rows))
