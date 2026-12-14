"""r4 / b4-RB1 checks, written from the definitions (no b4 code). NoLiars + NoFalseConfessions throughout.
(i) coverage of the true W1-budget set by the GK robust credible region (exact shortest region by a sorted
    scan, prior conditioned on a non-empty set) on the K DGM (Blair-Imai projection), w in {0, 0.02, 0.05};
(ii) false alarms of 'posterior P(W1min > 0) > 0.95' per dataset at w = 0, 1000 reps, vs P(Gamma(m,1) > log 20);
(iii) real data and placebo splits (seeds 100-104): GK rule, Bonferroni type-share test, unadjusted test,
     and both rules calibrated to the same placebo false-alarm rate."""
import os, sys, json, heapq, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, common as C
from scipy.stats import norm, gamma
import listdata as D, artefact_check as A, runstamp

def vb(Q0, Q1, w):
    F0, F1 = np.cumsum(Q0, 1), np.cumsum(Q1, 1); J = Q0.shape[1] - 1
    a = np.abs(F0[:, :J] - F1[:, :J]).sum(1) + Q1[:, J + 1]
    b = np.abs(F0[:, :J] - F1[:, 1:J + 1]).sum(1) + Q1[:, 0]
    return np.maximum(Q1[:, J + 1], a - w), np.minimum(1 - Q1[:, 0], 1 - b + w), (a + b - 1) / 2

def shortest(lo, hi, al=0.95):
    N = len(lo)
    if N == 0:
        return None
    k = math.ceil(al * N); o = np.argsort(lo, kind="stable"); L, H = lo[o], hi[o]
    heap = [-h for h in H[N - k:]]; heapq.heapify(heap)
    best = (L[N - k], -heap[0])
    for j in range(N - k - 1, -1, -1):
        if H[j] < -heap[0]:
            heapq.heapreplace(heap, -H[j])
        if -heap[0] - L[j] < best[1] - best[0]:
            best = (L[j], -heap[0])
    return best

def dirich(rng, c, R):
    g = rng.gamma(np.asarray(c, float) + 0.5, size=(R, len(c))); return g / g.sum(1, keepdims=True)

def project(q0, q1):
    J = len(q0) - 1; h1, h0 = C.bi_shares(q0, q1)
    s1, s0 = np.clip(h1, 0, None), np.clip(h0, 0, None); t = s1.sum() + s0.sum(); s1, s0 = s1 / t, s0 / t
    Q0 = s0 + s1; Q1 = np.zeros(J + 2); Q1[:J + 1] += s0; Q1[1:] += s1
    m = int(sum(s1[:J] < 1e-12) + sum(s0[1:] < 1e-12))           # interior zero shares (kinks)
    m_all = int(sum(s1 < 1e-12) + sum(s0 < 1e-12))
    return Q0, Q1, m, m_all

def bonf_test(q0, q1, n0, n1, alpha=0.05, adjust=True):
    """one-sided tests of the 2J interior shares (+ the 2 edge shares, as b4 counts them) >= 0."""
    J = len(q0) - 1; F0, F1 = np.cumsum(q0), np.cumsum(q1)
    z = norm.ppf(1 - alpha / (2 * J + 2)) if adjust else norm.ppf(1 - alpha)
    for y in range(J):
        d = F0[y] - F1[y]; v = F0[y] * (1 - F0[y]) / n0 + F1[y] * (1 - F1[y]) / n1
        e = F1[y + 1] - F0[y]; ve = F0[y] * (1 - F0[y]) / n0 + F1[y + 1] * (1 - F1[y + 1]) / n1
        if d + z * math.sqrt(max(v, 0)) < -1e-12 or e + z * math.sqrt(max(ve, 0)) < -1e-12:
            return True
    return False

def ptail(m):
    return float(gamma.sf(math.log(20), m)) if m else 0.0

with runstamp.Run(__file__, data=[C.LISTS], seed=97, root=C.RESULTS) as run:
    rng = np.random.default_rng(97)
    REPS, R, WS = 200, 1000, (0.0, 0.02, 0.05)
    cov, fa = {}, {}
    for key in D.datasets():
        d = D.load(key, "engine"); raw = D.load(key, "raw"); n0, n1 = sum(raw["n0"]), sum(raw["n1"])
        q0, q1, m, m_all = project(d.q0, d.q1)
        truth = {w: C.coupling_lp(q0, q1, "w1", budget=w + 1e-12) for w in WS}
        hits = {w: 0 for w in WS}; widths = {w: [] for w in WS}; none = {w: 0 for w in WS}
        for r in range(REPS):
            c0, c1 = rng.multinomial(n0, q0), rng.multinomial(n1, q1)
            P0, P1 = dirich(rng, c0, R), dirich(rng, c1, R)
            for w in WS:
                lo, hi, _ = vb(P0, P1, w); ne = lo <= hi + 1e-12
                g = shortest(lo[ne], hi[ne])
                t = truth[w]
                if g is None:
                    none[w] += 1
                else:
                    widths[w].append(g[1] - g[0])
                hits[w] += g is not None and g[0] <= t[0] + 1e-12 and g[1] >= t[1] - 1e-12
        cov[key] = dict(J=d.J, m=m, m_all=m_all, cov={w: hits[w] / REPS for w in WS}, none={w: none[w] for w in WS},
                        width={w: float(np.mean(widths[w])) for w in WS}, truth={w: truth[w] for w in WS})
        # false alarms with 1000 reps, R = 1000
        k = kb = 0; FR = 1000
        for r in range(FR):
            c0, c1 = rng.multinomial(n0, q0), rng.multinomial(n1, q1)
            P0, P1 = dirich(rng, c0, R), dirich(rng, c1, R)
            _, _, wm = vb(P0, P1, 0.0)
            k += (wm > 1e-12).mean() > 0.95
            kb += bonf_test(c0 / n0, c1 / n1, n0, n1)
        fa[key] = dict(m=m, rate=k / FR, se=math.sqrt(max(k / FR * (1 - k / FR), 1e-9) / FR), formula=ptail(m), bonf=kb / FR,
                       min_true_share=float(min(min(C.bi_shares(q0, q1)[0][:d.J]), min(C.bi_shares(q0, q1)[1][1:]))),
                       smallest_nonzero_share=float(min([s for s in C.bi_shares(q0, q1)[0][:d.J] + C.bi_shares(q0, q1)[1][1:] if s > 1e-12], default=1)))
        print(key, cov[key]["cov"], fa[key], flush=True)
    summ = {}
    for w in WS:
        v = [c["cov"][w] for c in cov.values()]
        summ[f"K_w_{w}"] = dict(pooled=float(np.mean(v)), min=float(min(v)), argmin=min(cov, key=lambda k: cov[k]["cov"][w]),
                                n_below_090=int(sum(x < 0.90 for x in v)), n_none=int(sum(c["none"][w] for c in cov.values())),
                                mean_width=float(np.mean([c["width"][w] for c in cov.values()])))
    byz = {}
    for k_, f in fa.items():
        byz.setdefault(f["m"], []).append(f)
    summ["false_alarm_by_m"] = {m: dict(n=len(v), pooled=float(np.mean([x["rate"] for x in v])), formula=ptail(m),
                                       per_dataset=sorted([round(x["rate"], 3) for x in v]),
                                       n_off_by_3se=int(sum(abs(x["rate"] - ptail(m)) > 3 * max(x["se"], 0.007) for x in v)))
                                for m, v in sorted(byz.items())}
    summ["false_alarm_pooled"] = dict(gk=float(np.mean([f["rate"] for f in fa.values()])), bonf=float(np.mean([f["bonf"] for f in fa.values()])))
    # (iii) real data and placebo splits
    R = 4000
    def post_p(c0, c1):
        P0, P1 = dirich(rng, c0, R), dirich(rng, c1, R); _, _, wm = vb(P0, P1, 0.0); return float((wm > 1e-12).mean())
    real = {}
    for key in D.datasets():
        raw = D.load(key, "raw"); c0, c1 = np.array(raw["n0"]), np.array(raw["n1"])
        if not raw.get("affirmative", True):
            c0, c1 = c0[::-1], c1[::-1]
        real[key] = dict(p=post_p(c0, c1), bonf=bonf_test(c0 / c0.sum(), c1 / c1.sum(), c0.sum(), c1.sum()),
                         unadj=bonf_test(c0 / c0.sum(), c1 / c1.sum(), c0.sum(), c1.sum(), adjust=False))
    plac = []
    for key in D.datasets():
        for r in range(5):
            p = A.placebo_split(key, seed=100 + r); c0, c1 = np.array(p.n0), np.array(p.n1)
            plac.append(dict(key=key, J=p.J, p=post_p(c0, c1), bonf=bonf_test(c0 / c0.sum(), c1 / c1.sum(), c0.sum(), c1.sum()),
                             unadj=bonf_test(c0 / c0.sum(), c1 / c1.sum(), c0.sum(), c1.sum(), adjust=False)))
    pp = np.array([x["p"] for x in plac]); pr = np.array([x["p"] for x in real.values()])
    bon_rate = float(np.mean([x["bonf"] for x in plac]))
    thr = float(np.quantile(pp, 1 - bon_rate))                    # GK threshold with the Bonferroni placebo rate
    thr5 = float(np.quantile(pp, 0.95))
    summ["real_placebo"] = dict(
        real_gk_gt_095=int((pr > 0.95).sum()), real_median_p=float(np.median(pr)),
        real_bonf=[k for k, v in real.items() if v["bonf"]], real_unadj=[k for k, v in real.items() if v["unadj"]],
        placebo_n=len(plac), placebo_gk_gt_095=float((pp > 0.95).mean()), placebo_bonf=bon_rate,
        placebo_unadj=float(np.mean([x["unadj"] for x in plac])),
        placebo_gk_by_J={J: dict(n=int(sum(x["J"] == J for x in plac)), rate=float(np.mean([x["p"] > 0.95 for x in plac if x["J"] == J])),
                                 gamma_formula_m_eq_J=ptail(J)) for J in (3, 4)},
        gk_threshold_at_bonf_placebo_rate=thr, real_gk_rejections_at_that_threshold=int((pr > thr).sum()),
        gk_threshold_at_5pct_placebo=thr5, real_gk_rejections_at_5pct_threshold=int((pr > thr5).sum()),
        real_gk_gt_095_keys=[k for k, v in real.items() if v["p"] > 0.95])
    run.save("coverage.json", cov); run.save("false_alarm.json", fa); run.save("real.json", real); run.save("placebo.json", plac)
    run.save("summary.json", summ)
    print(run.stamp); print(json.dumps(summ, indent=1))
