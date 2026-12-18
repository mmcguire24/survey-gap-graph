"""Theorem 2 check (brute-force minimax vs closed form), Monte Carlo design comparison (ADEMP in NOTES.md),
and real-data sample-size ratios over listdata.datasets()."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); D4 = os.path.dirname(HERE)
PIPE = os.path.join(D4, "..", "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE)
from runstamp import Run
import listdata
import numpy as np

def closed(A, B, b, n):
    s = 1.0/n
    if b*b <= A*B*s: return 0.0, b*b + A*A*s
    lam = (b*b - A*B*s)/(b*b + B*B*s)
    return lam, (A+B)**2*b*b/(n*b*b + B*B)

def brute(sig, b, n, rng, K=4000):
    best = (np.inf, None)
    lams = np.linspace(0, 1, 401)
    for _ in range(K):   # random allocations on the simplex plus lambda grid
        pi = rng.dirichlet(np.ones(4)*0.7)
        v = (sig[0]**2/pi[0] + sig[1]**2/pi[1] + lams**2*(sig[2]**2/pi[2] + sig[3]**2/pi[3]))/n
        r = (1-lams)**2*b*b + v
        i = r.argmin()
        if r[i] < best[0]: best = (r[i], lams[i])
    # treated-only designs (pi10=pi00=0) with lambda=0
    for f in np.linspace(0.01, 0.99, 99):
        r = b*b + (sig[0]**2/f + sig[1]**2/(1-f))/n
        if r < best[0]: best = (r, 0.0)
    return best

with Run(__file__, data=[listdata.LISTS_PATH], seed=7, root=os.path.join(D4, "results")) as run:
    rng = np.random.default_rng(7)
    # (a) closed form vs brute force
    grid = []
    for sig in ([1.1, 1.05, 0.98, 0.98], [0.8, 0.75, 0.5, 0.5], [1.2, 1.0, 1.3, 0.9]):
        A, B = sig[0]+sig[1], sig[2]+sig[3]
        for b in (0.0, 0.01, np.sqrt(A*B/2000), 0.05, 0.1, 0.3, 1.0):
            lam, R = closed(A, B, b, 2000)
            Rb, lb = brute(sig, b, 2000, rng)
            grid.append(dict(sig=sig, b=float(b), lam_closed=lam, R_closed=R, R_brute=float(Rb), lam_brute=float(lb),
                             brute_not_better=bool(Rb >= R*(1-1e-9)), gap=float(Rb/R - 1),
                             R_standard=(A+B)**2/2000, excess_standard=float((A+B)**2/2000/R)))
    # (b) Monte Carlo
    n, reps, J = 2000, 4000, 4
    def sim(p0, p1, eps, design, lam=None, alloc=None):
        out = np.empty((reps, 2))
        for r in range(reps):
            if design == "std": cells = rng.multinomial(n, [.25]*4)
            elif design == "tonly": cells = rng.multinomial(n, [.5, .5, 0, 0])
            else: cells = rng.multinomial(n, alloc)
            m, v = [], []
            for k, (t, z) in enumerate([(1,1),(0,1),(1,0),(0,0)]):
                c = cells[k]
                if c < 2: m.append(0.0); v.append(0.0); continue
                C = rng.binomial(J, 0.4, c) + (t == 1)*(rng.random(c) < eps)
                S = rng.random(c) < (p1 if t else p0)
                Y = C + z*S
                m.append(Y.mean()); v.append(Y.var(ddof=1)/c)
            l = {"std": 1.0, "tonly": 0.0}.get(design, lam)
            est = m[0]-m[1] - l*(m[2]-m[3]); se = np.sqrt(v[0]+v[1]+l*l*(v[2]+v[3]))
            out[r] = est, se
        return out
    sd1 = np.sqrt(J*.4*.6 + .2*.8); sd0 = np.sqrt(J*.4*.6)
    A, B = 2*sd1, 2*sd0
    lam_mm, _ = closed(A, B, 0.1, n)
    w = np.array([sd1, sd1, lam_mm*sd0, lam_mm*sd0]); alloc = list(w/w.sum())
    mc = []
    for name, p0, p1, eps in [("G0_null", .2, .2, 0), ("G1_tau.1", .2, .3, 0), ("G2_eps.05", .2, .2, .05),
                              ("G2_eps.1", .2, .2, .1), ("G2_eps.2", .2, .2, .2), ("G3_tau.1_eps.1", .2, .3, .1)]:
        for d in ("std", "tonly", "minimax_b0.1"):
            o = sim(p0, p1, eps, d if d != "minimax_b0.1" else "mm", lam_mm, alloc)
            e = o[:, 0] - (p1-p0)
            rej = np.abs(o[:, 0]/o[:, 1]) > 1.959964
            mc.append(dict(dgm=name, design=d, bias=float(e.mean()), sd=float(o[:, 0].std()), rmse=float(np.sqrt((e**2).mean())),
                           reject_tau0=float(rej.mean()), mcse_reject=float(np.sqrt(rej.mean()*(1-rej.mean())/reps))))
    # (c) real data
    rd = []
    for k in listdata.datasets():
        d = listdata.load(k, coordinate="raw")
        n0, n1 = np.array(d["n0"], float), np.array(d["n1"], float)
        y0, y1 = np.arange(len(n0)), np.arange(len(n1))
        m0, m1 = y0 @ n0/n0.sum(), y1 @ n1/n1.sum()
        s0 = np.sqrt(((y0-m0)**2) @ n0/n0.sum()); s1 = np.sqrt(((y1-m1)**2) @ n1/n1.sum())
        rd.append(dict(key=k, J=d["J"], sd_treated=float(s1), sd_control=float(s0),
                       ratio_balanced=float(2*(1 + s0**2/s1**2)), ratio_neyman=float((1 + s0/s1)**2),
                       b_star_n2000=float(np.sqrt(4*s1*s0/2000))))
    rb = np.array([r["ratio_balanced"] for r in rd]); rn = np.array([r["ratio_neyman"] for r in rd])
    bs = np.array([r["b_star_n2000"] for r in rd])
    summ = dict(n_datasets=len(rd), ratio_balanced_median=float(np.median(rb)), ratio_balanced_min=float(rb.min()),
                ratio_balanced_max=float(rb.max()), ratio_neyman_median=float(np.median(rn)), ratio_neyman_min=float(rn.min()),
                ratio_neyman_max=float(rn.max()), b_star_median=float(np.median(bs)), b_star_min=float(bs.min()), b_star_max=float(bs.max()))
    res = dict(closed_vs_brute=grid, all_brute_not_better=all(g["brute_not_better"] for g in grid),
               max_brute_gap=max(g["gap"] for g in grid), mc=mc, mc_settings=dict(n=n, reps=reps, J=J, lam_minimax_b0p1=lam_mm, alloc=alloc),
               real=rd, real_summary=summ)
    run.save("thm2_check.json", res)
    print(json.dumps(dict(all_brute_not_better=res["all_brute_not_better"], max_gap=res["max_brute_gap"],
        grid=[(round(g["b"],4), round(g["lam_closed"],3), round(g["lam_brute"],3), round(g["excess_standard"],2)) for g in grid],
        mc=[(m["dgm"], m["design"], round(m["bias"],4), round(m["sd"],4), round(m["rmse"],4), round(m["reject_tau0"],3)) for m in mc],
        lam=lam_mm, alloc=alloc, real=summ), indent=0))
