"""C5/C6: width of the TV(eps) prevalence bounds over the width under TV(eps) with one-item moves only (|Y1-Y0| <= 1),
always with NoLiars + NoFalseConfessions, eps = max(TVmin, W1min) + slack. Engine LP (listlp), my own W1min.
C5: random no-design-effect population laws, type shares (y0, z) ~ Dirichlet(0.3) over 2(J+1) types, J = 3, slack 0.05.
C6: the 31 datasets (engine coordinate), slack 0.01: count with ratio > J."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
L = C.L


class OneItem(L.Assumption):
    def apply(self, m):
        m.zero |= np.abs(m.y1 - m.y0) > 1


def ratio_for(d, slack):
    base = [L.NoLiars(), L.NoFalseConfessions()]
    tvmin = L.min_design_effect(d, base)
    w1 = float(C.w1min(d.q0, d.q1)[0])
    w1_lp = L.min_share(d, base, lambda m: np.abs(m.y1 - m.y0).astype(float))
    eps = max(tvmin, w1) + slack
    tv = L.bounds(d, base + [L.DesignEffectTV(eps)])
    one = L.bounds(d, base + [L.DesignEffectTV(eps), OneItem()])
    out = dict(tvmin=tvmin, w1min=w1, w1min_lp=w1_lp, eps=eps, tv=[tv.lower, tv.upper] if tv.feasible else None,
               one=[one.lower, one.upper] if one.feasible else None)
    if tv.feasible and one.feasible and one.upper - one.lower > 1e-12:
        out["ratio"] = (tv.upper - tv.lower) / (one.upper - one.lower)
    return out


with C.Run(__file__, data=[C.LISTS], seed=5, root=C.RESULTS) as run:
    rng = np.random.default_rng(5)
    J = 3; NL = 400
    c5 = []
    for i in range(NL):
        s = rng.dirichlet(np.full(2 * (J + 1), 0.3))
        s0, s1 = s[:J + 1], s[J + 1:]                 # P(y0 = y, z = 0), P(y0 = y, z = 1)
        q0 = s0 + s1; q1 = np.zeros(J + 2); q1[:J + 1] += s0; q1[1:] += s1
        d = L.ListData(J, q0.tolist(), q1.tolist(), True, f"rand{i}")
        c5.append(ratio_for(d, 0.05))
    rat = np.array([r["ratio"] for r in c5 if "ratio" in r])
    meds = [np.median(rng.choice(rat, len(rat))) for _ in range(2000)]
    c5s = dict(n_laws=NL, n_ratio=int(len(rat)), median=float(np.median(rat)), median_boot_se=float(np.std(meds)),
               q25=float(np.quantile(rat, .25)), q75=float(np.quantile(rat, .75)),
               max_abs_w1_closed_vs_lp=float(max(abs(r["w1min"] - r["w1min_lp"]) for r in c5)),
               max_eps=float(max(r["eps"] for r in c5)))
    print("C5", c5s, flush=True)
    c6 = []
    for k in C.D.datasets():
        d = C.D.load(k, "engine")
        r = ratio_for(d, 0.01); r.update(key=k, J=d.J)
        c6.append(r); print(k, d.J, {a: r.get(a) for a in ("eps", "tv", "one", "ratio")}, flush=True)
    above = [r for r in c6 if r.get("ratio") is not None and r["ratio"] > r["J"]]
    c6s = dict(n=len(c6), n_ratio=sum("ratio" in r for r in c6), n_above_J=len(above),
               keys_above=[r["key"] for r in above], max_ratio=float(max(r["ratio"] for r in c6 if "ratio" in r)),
               n_one_item_infeasible=sum(r["one"] is None for r in c6),
               max_abs_w1_closed_vs_lp=float(max(abs(r["w1min"] - r["w1min_lp"]) for r in c6)))
    print("C6", c6s)
    run.save("c5_c6.json", dict(c5=c5s, c6=c6s, c5_rows=c5, c6_rows=c6))
