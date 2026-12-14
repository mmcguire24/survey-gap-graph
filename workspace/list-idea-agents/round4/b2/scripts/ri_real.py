"""Idea B2-RI on the 31 datasets: Blair-Imai test (as printed by kict, and with a full Bonferroni), the exact
randomization cell test, the exact lower confidence bound on the number of respondents whose list effect lies
outside {0,1} (minimum movers, under no liars and no false confessions), and the engine's plug-in eps_min.
bi_ict is a port of the R list package's ict.test (GMS, printed Bonferroni p). Also null rates on placebo splits: tau = 0 for everyone (artefact_check.placebo_split) and tau = 1 for everyone
(the same split with the pseudo-treated half shifted up by one count). Both lie in the bounded null.
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b2lib as B
import artefact_check as A
from runstamp import Run

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "results"))


def shift_placebo(key, seed):
    d = A.placebo_split(key, seed)
    n0, n1, J = B.counts_of(d)
    n1s = np.concatenate([[0], n1[:-1]])        # pseudo-treated half moved up by one count (tau = 1)
    return n0, n1s, J


with Run(__file__, data=[B.LISTS], seed=0, root=ROOT) as run:
    rows = []
    for k in B.D.datasets():
        n0, n1, J = B.counts(k)
        N = int(n0.sum() + n1.sum())
        bi = B.bi_test(n0, n1)
        ex = B.exact_test(n0, n1)
        lcb = B.movers_lcb(n0, n1, 0.05)
        eps = B.eps_min_engine(n0, n1, J)
        ict = B.bi_ict_test(n0, n1)
        rows.append(dict(key=k, J=J, N=N, bi_ict=ict["bonferroni"], bi_kict=bi["kict"], bi_bonf=bi["bonf"], exact_bonf=ex["bonf"],
                         exact_kict_style=ex["kict_style"], movers_lcb95=lcb, movers_lcb95_share=lcb["total"] / N,
                         eps_min_plugin=eps, two_gap_plugin=B.two_gap_plugin(n0, n1)))
    reps = 20
    null = {"tau0": {"bi_ict": 0, "bi_kict": 0, "bi_bonf": 0, "exact_bonf": 0, "lcb_pos": 0},
            "tau1": {"bi_ict": 0, "bi_kict": 0, "bi_bonf": 0, "exact_bonf": 0, "lcb_pos": 0}}
    n = 0
    for k in B.D.datasets():
        for r in range(reps):
            n += 1
            for lab, (a0, a1, J) in (("tau0", B.counts_of(A.placebo_split(k, r))), ("tau1", shift_placebo(k, r))):
                bi, ex = B.bi_test(a0, a1), B.exact_test(a0, a1)
                null[lab]["bi_ict"] += B.bi_ict_test(a0, a1)["bonferroni"] <= 0.05
                null[lab]["bi_kict"] += bi["kict"] <= 0.05
                null[lab]["bi_bonf"] += bi["bonf"] <= 0.05
                null[lab]["exact_bonf"] += ex["bonf"] <= 0.05
                null[lab]["lcb_pos"] += B.movers_lcb(a0, a1, 0.05)["total"] > 0
    nullrates = {lab: {m: dict(rate=v / n, mcse=float(np.sqrt((v / n) * (1 - v / n) / n)), hits=int(v), n=n)
                       for m, v in d.items()} for lab, d in null.items()}
    summ = dict(n_datasets=len(rows),
                bi_ict_reject=sum(r["bi_ict"] <= 0.05 for r in rows),
                bi_kict_reject=sum(r["bi_kict"] <= 0.05 for r in rows),
                bi_bonf_reject=sum(r["bi_bonf"] <= 0.05 for r in rows),
                exact_bonf_reject=sum(r["exact_bonf"] <= 0.05 for r in rows),
                movers_lcb_positive=sum(r["movers_lcb95"]["total"] > 0 for r in rows),
                eps_plugin_positive=sum(r["eps_min_plugin"] > 1e-9 for r in rows))
    run.save("ri_real.json", dict(rows=rows, placebo_null=nullrates, summary=summ))
    for r in rows:
        print(f"{r['key']:12s} J={r['J']} N={r['N']:6d} BIict={r['bi_ict']:.4f} BIkict={r['bi_kict']:.4f} BIbonf={r['bi_bonf']:.4f} "
              f"exact={r['exact_bonf']:.4f} LCB={r['movers_lcb95']} eps={r['eps_min_plugin']:.4f}")
    print(json.dumps(summ, default=int), json.dumps(nullrates, indent=1, default=int))
