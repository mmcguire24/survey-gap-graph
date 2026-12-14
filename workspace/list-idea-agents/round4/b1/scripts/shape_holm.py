"""Multiplicity-safe version of the shape_tests.py counts. The bootstrap p-values (B = 99) cannot pass Holm at
28 tests (smallest p = 0.01). Bound used here: for any true law q* inside the model set, LR(set) <= LR({q*}), which
is asymptotically chi-square with J df, so p_bound = P(chi2_J >= LR) is asymptotically conservative for both the
binomial cone and the Poisson-binomial set. Holm at 0.05 over the 28 control arms (and 31 treated arms). The same
rule is applied to the null-rate draws."""
import os, sys, json
import numpy as np
from scipy.stats import chi2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "sandbox", "fields", "list_experiments", "pipeline"))
from runstamp import Run  # noqa
RUN = os.path.join(HERE, "..", "results", sys.argv[1])
files = [os.path.join(RUN, f) for f in ("control_arm_tests.json", "treated_arm_pb_tests.json", "null_rate.json")]


def holm(ps, a=0.05):
    ps = np.asarray(ps); order = np.argsort(ps); m = len(ps); rej = np.zeros(m, bool)
    for j, i in enumerate(order):
        if ps[i] <= a / (m - j):
            rej[i] = True
        else:
            break
    return rej


with Run(__file__, data=files, root=os.path.join(HERE, "..", "results")) as run:
    C = json.load(open(files[0])); T = json.load(open(files[1])); N = json.load(open(files[2]))
    Jof = {r["key"]: r["J"] for r in C}
    rows = []
    for r in C:
        pc = float(chi2.sf(r["cone"]["lr"], r["J"])); pp = float(chi2.sf(r["pb"]["lr"], r["J"]))
        rows.append(dict(key=r["key"], J=r["J"], n=r["n"], lr_cone=r["cone"]["lr"], p_cone_boot=r["cone"]["p"],
                         p_cone_bound=pc, lr_pb=r["pb"]["lr"], p_pb_boot=r["pb"]["p"], p_pb_bound=pp,
                         var_ratio=r["var_ratio"]["ratio"], var_ratio_ci=r["var_ratio"]["ci95"]))
    hc = holm([x["p_cone_bound"] for x in rows]); hp = holm([x["p_pb_bound"] for x in rows])
    for x, a, b in zip(rows, hc, hp):
        x["cone_holm"] = bool(a); x["pb_holm"] = bool(b)
    import listdata as D  # noqa
    tJ = {k: D.load(k, "raw")["J"] + 1 for k in D.datasets()}
    tp = [float(chi2.sf(t["pb"]["lr"], tJ[t["key"]])) for t in T]
    ht = holm(tp)
    nr = {}
    for kind in ("cone", "pb"):
        ps = [float(chi2.sf(x["lr"], Jof[x["key"]])) for x in N if x["kind"] == kind]
        nr[kind] = dict(n=len(ps), unadjusted_rate_05=float(np.mean(np.array(ps) <= .05)), holm_rejections=int(holm(ps).sum()))
    summ = dict(
        cone_holm=[x["key"] for x in rows if x["cone_holm"]],
        pb_holm=[x["key"] for x in rows if x["pb_holm"]],
        either_holm=[x["key"] for x in rows if x["cone_holm"] or x["pb_holm"]],
        both_holm=[x["key"] for x in rows if x["cone_holm"] and x["pb_holm"]],
        neither_holm=[x["key"] for x in rows if not (x["cone_holm"] or x["pb_holm"])],
        treated_pb_holm=[t["key"] for t, h in zip(T, ht) if h],
        null_rate_bound_rule=nr)
    run.save("holm_rows.json", rows); run.save("summary.json", summ)
    print(json.dumps(summ, indent=1))
    for x in rows:
        print(x["key"], x["J"], x["n"], "cone LR %.1f p %.2g holm %s | pb LR %.1f p %.2g holm %s | vr %.2f" % (
            x["lr_cone"], x["p_cone_bound"], x["cone_holm"], x["lr_pb"], x["p_pb_bound"], x["pb_holm"], x["var_ratio"]))
    print(run.stamp)
