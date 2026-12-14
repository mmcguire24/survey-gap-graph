"""b4 / RB1 simulation (ADEMP plan in ../NOTES.md): coverage of the GK robust credible region, percentile-bootstrap
region and a Bonferroni projection CI for the W1-budget prevalence identified set; false alarms of the posterior
refutation rule vs a Bonferroni Blair-Imai test. DGMs K (kink), I (interior), E (design effect), per dataset."""
import numpy as np, otlib as O, bayeslib as B
import runstamp
from scipy.stats import norm

REPS, R, SEED, ALPHA = 200, 1000, 7, 0.95
WS = {"K": (0.0, 0.02, 0.05), "I": (0.0, 0.02, 0.05), "E": (0.05,)}


def dgms(d):
    q0k, q1k, nzero, _ = B.bi_projection(d.q0, d.q1)
    J = d.J
    s0, s1 = B.bi_projection(d.q0, d.q1)[3]
    s0i, s1i = 0.9 * s0 + 0.1 / (2 * (J + 1)), 0.9 * s1 + 0.1 / (2 * (J + 1))
    q0i = s0i + s1i; q1i = np.zeros(J + 2); q1i[:J + 1] += s0i; q1i[1:] += s1i
    down = np.concatenate([[q1k[0] + q1k[1]], q1k[2:], [0.0]])
    q1e = 0.97 * q1k + 0.03 * down
    return {"K": (q0k, q1k, nzero), "I": (q0i, q1i, 0), "E": (q0k, q1e, nzero)}


def covers(ci, truth):
    return ci is not None and ci[0] <= truth[0] + 1e-12 and ci[1] >= truth[1] - 1e-12


def bi_test_rejects(q0, q1, n0, n1, alpha=0.05):
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    z = norm.ppf(1 - alpha / (2 * J + 2))
    for y in range(J + 1):
        a = F0[y] - F1[y]; va = F0[y] * (1 - F0[y]) / n0 + F1[y] * (1 - F1[y]) / n1
        b = F1[y] - (F0[y - 1] if y else 0.0)
        vb = F1[y] * (1 - F1[y]) / n1 + ((F0[y - 1] * (1 - F0[y - 1]) / n0) if y else 0.0)
        if a + z * np.sqrt(va) < 0 or b + z * np.sqrt(vb) < 0:
            return True
    return False


with runstamp.Run(__file__, data=[O.LISTS], seed=SEED, root=O.RESULTS) as run:
    rng = np.random.default_rng(SEED)
    out = []
    for key in O.D.datasets():
        d = O.D.load(key, coordinate="engine"); raw = O.D.load(key, coordinate="raw")
        n0, n1 = int(sum(raw["n0"])), int(sum(raw["n1"]))
        for kind, (q0, q1, nzero) in dgms(d).items():
            truths = {w: O.w1_bounds_transport(q0, q1, w) for w in WS[kind]}
            acc = {w: dict(gk=0, boot=0, bonf=0, gk_w=[], boot_w=[], bonf_w=[], gk_none=0) for w in WS[kind]}
            fa_post = fa_bi = 0
            for r in range(REPS):
                c0 = rng.multinomial(n0, q0); c1 = rng.multinomial(n1, q1)
                h0, h1 = c0 / n0, c1 / n1
                P0, P1 = B.dirichlet(rng, c0, R), B.dirichlet(rng, c1, R)
                S0, S1 = B.multinom_boot(rng, c0, R), B.multinom_boot(rng, c1, R)
                for w in WS[kind]:
                    t = truths[w]
                    if t is None:
                        continue
                    g = B.gk(P0, P1, w, ALPHA)["region"]
                    lo, hi, _ = O.vec_bounds(S0, S1, w); ne = lo <= hi + 1e-12
                    bt = B.smallest_region(lo[ne], hi[ne], ALPHA) if ne.any() else None
                    bf = B.bonferroni_projection(h0, h1, n0, n1, w, ALPHA)
                    a = acc[w]
                    a["gk"] += covers(g, t); a["boot"] += covers(bt, t); a["bonf"] += covers(bf, t)
                    a["gk_none"] += g is None
                    for nm, ci in (("gk_w", g), ("boot_w", bt), ("bonf_w", bf)):
                        if ci is not None:
                            a[nm].append(ci[1] - ci[0])
                    if w == 0.0:
                        _, _, wm = O.vec_bounds(P0, P1, 0.0)
                        fa_post += (wm > 1e-12).mean() > 0.95
                        fa_bi += bi_test_rejects(h0, h1, n0, n1)
            res = dict(key=key, kind=kind, J=d.J, n0=n0, n1=n1, n_zero_shares=nzero,
                       true_sets={str(w): truths[w] for w in WS[kind]})
            for w in WS[kind]:
                a = acc[w]
                res[f"w_{w}"] = dict(cov_gk=a["gk"] / REPS, cov_boot=a["boot"] / REPS, cov_bonf=a["bonf"] / REPS,
                                     width_gk=float(np.mean(a["gk_w"])) if a["gk_w"] else None,
                                     width_boot=float(np.mean(a["boot_w"])) if a["boot_w"] else None,
                                     width_bonf=float(np.mean(a["bonf_w"])) if a["bonf_w"] else None)
            if 0.0 in WS[kind]:
                res["false_alarm_post"] = fa_post / REPS; res["false_alarm_bi"] = fa_bi / REPS
            out.append(res)
        print(key, flush=True)
    summ = {}
    for kind in WS:
        rs = [x for x in out if x["kind"] == kind]
        for w in WS[kind]:
            k = f"w_{w}"
            vals = lambda f: [x[k][f] for x in rs if x[k][f] is not None]
            summ[f"{kind}_{k}"] = dict(
                pooled_cov_gk=float(np.mean(vals("cov_gk"))), pooled_cov_boot=float(np.mean(vals("cov_boot"))),
                pooled_cov_bonf=float(np.mean(vals("cov_bonf"))),
                n_datasets_gk_below_090=int(sum(v < 0.90 for v in vals("cov_gk"))),
                n_datasets_bonf_below_093=int(sum(v < 0.93 for v in vals("cov_bonf"))),
                min_cov_gk=float(np.min(vals("cov_gk"))), min_cov_bonf=float(np.min(vals("cov_bonf"))),
                mean_width_gk=float(np.mean(vals("width_gk"))), mean_width_boot=float(np.mean(vals("width_boot"))),
                mean_width_bonf=float(np.mean(vals("width_bonf"))), n=len(rs))
        if kind in ("K", "I"):
            byz = {}
            for x in rs:
                byz.setdefault(x["n_zero_shares"], []).append(x)
            summ[f"{kind}_false_alarm"] = dict(
                post_rule_pooled=float(np.mean([x["false_alarm_post"] for x in rs])),
                bi_test_pooled=float(np.mean([x["false_alarm_bi"] for x in rs])),
                post_rule_by_nzero={m: dict(n_datasets=len(v), rate=float(np.mean([x["false_alarm_post"] for x in v])),
                                            indep_approx=float(np.exp(-np.log(20)) * sum(np.log(20) ** j / __import__("math").factorial(j) for j in range(m))) if m else 0.0)
                                    for m, v in sorted(byz.items())})
    run.save("per_dataset.json", out); run.save("summary.json", summ)
    print(run.stamp)
    import json; print(json.dumps(summ, indent=1))
