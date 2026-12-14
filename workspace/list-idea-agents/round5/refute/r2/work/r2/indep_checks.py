"""Refuter r2 independent checks (own code; real scipy). Reading A and reading B are never combined:
each check below states its single reading."""
import sys, os, json, math
import numpy as np, pandas as pd
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.dirname(HERE)
PIPE = os.path.join(WORK, "sandbox/fields/list_experiments/pipeline")
sys.path.insert(0, PIPE); sys.path.insert(0, os.path.join(WORK, "sandbox/bounds"))
import listdata as Dl, listlp as L
from runstamp import Run
SD = os.path.join(WORK, "seed/data")
FILES = [os.path.join(SD, f) for f in ("amj13_wave2.csv", "accg15_main.csv", "accg15_replication.csv")]

def expit(x): return 1/(1+np.exp(-x))

# ---------- c2-1: exact population means (reading A; no liars, no false confessions) ----------
A = np.array([-1.5, -0.5, 0.3, 1.0]); J = 4
gx, gw = np.polynomial.hermite_e.hermegauss(80); gw = gw / gw.sum()
def xdist(u):  # P(X = x | u), Poisson-binomial
    p = expit(A + u); d = np.array([1.0])
    for pj in p: d = np.convolve(d, [1 - pj, pj])
    return d
def de_mean(xd, w, dgm, arm):
    """exact E[X+D | u, W=w] given P(X|u)=xd, DE of c2's DGMs written independently."""
    # step 1: length inflation +1 w.p. .08 if X<J (DGM1-3)
    d = xd.copy()
    if dgm in (1, 2, 3):
        e = np.zeros(J + 1)
        for x in range(J + 1):
            if x < J: e[x] += .92 * d[x]; e[x + 1] += .08 * d[x]
            else: e[x] += d[x]
        d = e
    if (dgm == 2 and w == 1) or (dgm == 3 and arm == "S" and w == 0):
        pr = .25 if dgm == 2 else .10
        e = np.zeros(J + 1)
        for x in range(J + 1):
            if x > 0: e[x] += (1 - pr) * d[x]; e[x - 1] += pr * d[x]
            else: e[x] += d[x]
        d = e
    return float(np.arange(J + 1) @ d)
def pop(dgm, b1, b0):
    ER = {"P": 0, "K": 0, "S": 0}; pi = 0
    for u, w in zip(gx, gw):
        xd = xdist(u); pz = expit(b0 + b1 * u) if np.isfinite(b0) else 0.0
        ER["P"] += w * de_mean(xd, 0, dgm, "P")
        ER["K"] += w * (de_mean(xd, 1, dgm, "K") + 1)
        ER["S"] += w * ((1 - pz) * de_mean(xd, 0, dgm, "S") + pz * (de_mean(xd, 1, dgm, "S") + 1))
        pi += w * pz
    return ER, pi
def b0_for(pi, b1):
    if pi == 0: return -np.inf
    from scipy.optimize import brentq
    return brentq(lambda b: sum(w * expit(b + b1 * u) for u, w in zip(gx, gw)) - pi, -30, 30)

def c21(out):
    rows = []
    for dgm in (0, 1, 2, 3):
        for b1 in (0.0, 1.0):
            for pi in (0.1, 0.3):
                b0 = b0_for(pi, b1); ER, pit = pop(dgm, b1, b0)
                add = ER["S"] - ER["P"]; gam = ER["K"] - ER["P"] - 1
                rows.append(dict(dgm=dgm, b1=b1, pi=pit, gamma=gam, add_bias=add - pit,
                                 ratio_bias=add / (ER["K"] - ER["P"]) - pit, pi_gamma=pit * gam))
    out["c21_exact_population"] = rows
    # allocation claim: (0,1) pair vs additive, closed form at sigma_0 = sigma_1; plus fairness: K arm size
    return rows

# ---------- c2-2 ----------
def cp_lo(x, n, a=.05): return 0.0 if x == 0 else float(stats.beta.ppf(a, x, n - x + 1))
def c22(out):
    d = pd.read_csv(FILES[0]); t = d.list4treat == 1; y = d.list4N
    x = int(((y == 5) & t).sum()); n = int(t.sum())
    tt = d[t]; tab = np.array([[((tt.list4sens_pos == p) & (tt.list4N == 5)).sum(), ((tt.list4sens_pos == p) & (tt.list4N != 5)).sum()] for p in range(1, 6)])
    chi = stats.chi2_contingency(tab, correction=False)
    # weighted share at J+1 (sensitivity to weights, reading A support check)
    ws = float((tt.weight * (tt.list4N == 5)).sum() / tt.weight.sum())
    # reading B (separate model, no design effect held): weighted DiM
    wdim = float(np.average(d.list4N[t], weights=d.weight[t]) - np.average(d.list4N[~t], weights=d.weight[~t]))
    out["c22_amj"] = dict(x=x, n=n, share=x / n, cp_lower_scipy=cp_lo(x, n), position_table=tab.tolist(),
                          position_chi2_asym_p=float(chi[1]), weighted_share_J1=ws, readingB_weighted_dim=wdim,
                          readingB_unweighted_dim=float(d.list4N[t].mean() - d.list4N[~t].mean()))
    rows = []
    for wave, f in (("main", FILES[1]), ("replication", FILES[2])):
        a = pd.read_csv(f)
        for l, Jl in ((1, 4), (2, 3), (5, 4)):
            s0 = a[[f"list{l}treat", f"list{l}N", f"direct{l}", "directsfirst"]].dropna()
            r = dict(wave=wave, list=l)
            # W pre-treatment check: among list-first respondents, does the list treatment shift the direct answer?
            lf = s0[s0.directsfirst == 0]
            p1 = lf[lf[f"list{l}treat"] == 1][f"direct{l}"].mean(); p0 = lf[lf[f"list{l}treat"] == 0][f"direct{l}"].mean()
            n1 = (lf[f"list{l}treat"] == 1).sum(); n0 = (lf[f"list{l}treat"] == 0).sum()
            se = math.sqrt(p1 * (1 - p1) / n1 + p0 * (1 - p0) / n0)
            r.update(listfirst_direct_yes_T=p1, listfirst_direct_yes_C=p0, balance_z=(p1 - p0) / se)
            for lab, s in (("pooled", s0), ("directsfirst", s0[s0.directsfirst == 1])):
                T = s[f"list{l}treat"] == 1; Y = s[f"list{l}N"]; W = s[f"direct{l}"] == 1
                g = {}
                for w in (0, 1):
                    for k in (0, 1):
                        v = Y[(W == bool(w)) & (T == bool(k))]; g[w, k] = (v.mean(), v.var(ddof=1) / len(v))
                gam = (g[1, 1][0] - g[1, 0][0] - 1) - (g[0, 1][0] - g[0, 0][0])
                seg = math.sqrt(sum(v[1] for v in g.values()))
                r[lab] = dict(gamma=gam, se=seg, p=float(2 * stats.norm.sf(abs(gam / seg))),
                              forb_J1=int(((Y == Jl + 1) & ~W & T).sum()), forb_0=int(((Y == 0) & W & T).sum()),
                              nN=int((~W & T).sum()), nH=int((W & T).sum()))
            rows.append(r)
    for lab in ("pooled", "directsfirst"):
        ps = [r[lab]["p"] for r in rows]; o = np.argsort(ps); m = len(ps); run = 0; adj = [0] * m
        for i, j in enumerate(o): run = max(run, min(1, (m - i) * ps[j])); adj[j] = run
        for r, h in zip(rows, adj): r[lab]["p_holm"] = h
    out["c22_accg"] = rows

# ---------- c3-2: AMJ uniform-false-confession test, exact/parametric check (reading B only) ----------
def c32(out, rng):
    d = pd.read_csv(FILES[0]); t = d.list4treat == 1
    yc = d.list4N[~t].astype(int).values; yt = d.list4N[t].astype(int).values
    qc = np.bincount(yc, minlength=5) / len(yc); dim = yt.mean() - yc.mean()
    n5 = int((yt == 5).sum())
    # under uniform rate g (any g up to the 99.9% upper bound of the DiM), expected treated at 5 = g * p4 * nT
    g_hi = dim + 3.29 * math.sqrt(yt.var(ddof=1) / len(yt) + yc.var(ddof=1) / len(yc))
    p4_hi = float(stats.beta.ppf(.999, (yc == 4).sum() + 1, len(yc) - (yc == 4).sum()))
    lam = g_hi * p4_hi * len(yt)
    out["c32_amj_uniform"] = dict(n_at5=n5, nT=len(yt), dim=dim, g_hi=g_hi, p4_hi=p4_hi, expected_at5_max=lam,
                                  poisson_p_at5=float(stats.poisson.sf(n5 - 1, lam)))

# ---------- RIS16 difference in means ----------
def ris(out):
    raw = Dl.load("RIS16_yes", "raw"); n0 = np.array(raw["n0"]); n1 = np.array(raw["n1"])
    m0 = np.arange(5) @ n0 / n0.sum(); m1 = np.arange(6) @ n1 / n1.sum()
    out["ris16"] = dict(n_control=int(n0.sum()), n_treat=int(n1.sum()), mean_c=m0, mean_t=m1, dim_yes=m1 - m0,
                        no_share=1 - (m1 - m0), record_table1=dict(mean_t=2.106, mean_c=1.544, n_c=686, n_t=666,
                        no_share=1 - (2.106 - 1.544)))

if __name__ == "__main__":
    with Run(__file__, data=FILES + [Dl.LISTS_PATH], seed=99, root=os.path.join(HERE, "results")) as run:
        rng = np.random.default_rng(99); out = {}
        c21(out); c22(out); c32(out, rng); ris(out)
        run.save("indep_checks.json", out)
        print(json.dumps(out, indent=1, default=float))
