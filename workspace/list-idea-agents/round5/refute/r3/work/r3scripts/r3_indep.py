"""r3 independent checks for c4-1, c4-2, c4-3 (own code; only the data files and listdata control distributions shared).
Every model keeps no liars, no false confessions and no within-list design effect; only cross-list spillover varies."""
import os, sys, json, math, itertools
import numpy as np, pandas as pd
R5 = "/mnt/project-files/list-idea-agents/round5"
sys.path.insert(0, os.path.join(R5, "sandbox/fields/list_experiments/pipeline"))
from runstamp import Run
import listdata
W = "/mnt/project-files/list-idea-agents/round5/refute/r3/work"
DATA = os.path.join(R5, "seed/data")
p2 = lambda z: math.erfc(abs(z) / math.sqrt(2))

def holm(p):
    p = np.asarray(p, float); o = np.argsort(p); n = len(p); a = np.empty(n); m = 0
    for i, k in enumerate(o):
        m = max(m, min(1, (n - i) * p[k])); a[k] = m
    return a

CELLS = [(1, 1, 1), (1, 0, -1), (0, 1, -1), (0, 0, 1)]
def cellstats(V, za, zb):
    """V: n x m matrix. Returns IC vector (m) and its covariance (m x m), cell-wise."""
    ic = 0; cov = 0
    for a, b, s in CELLS:
        g = (za == a) & (zb == b); X = V[g]
        ic = ic + s * X.mean(0); cov = cov + np.atleast_2d(np.cov(X, rowvar=False)) / g.sum()
    return ic, cov

def estimators(ya, yb, za, zb):
    ya = ya.astype(float); yb = yb.astype(float)
    V = np.column_stack([ya * yb, ya, yb])
    ic, cov = cellstats(V, za, zb)
    raw, raw_se = ic[0], math.sqrt(cov[0, 0])
    mA = ya[za == 1].mean(); mB = yb.mean()
    cen = ((ya - mA) * (yb - mB)); icc, covc = cellstats(cen[:, None], za, zb)
    cen_est = icc[0]
    cv_fixed = raw - mA * ic[2] - mB * ic[1]           # algebraic identity check
    # control variate with plug-in optimal coefficients (IC[Y_A] and IC[Y_B] have mean zero under the assumptions)
    Sxx = cov[1:, 1:]; Sxp = cov[1:, 0]; b = np.linalg.solve(Sxx, Sxp)
    cv_opt = raw - b @ ic[1:]; cv_opt_se = math.sqrt(max(cov[0, 0] - Sxp @ b, 0))
    # fixed-coefficient SE ignoring estimation of mA, mB
    c = np.array([1, -mB, -mA]); cen_se_fixed = math.sqrt(c @ cov @ c)
    return dict(raw=raw, raw_se=raw_se, cen=cen_est, cen_identity_err=abs(cen_est - cv_fixed), cen_se_fixedcoef=cen_se_fixed,
                cvopt=cv_opt, cvopt_se=cv_opt_se, b_opt=b.tolist(), mA=mA, mB=mB)

def dim(y, z, w=None):
    y = np.asarray(y, float); z = np.asarray(z)
    if w is None:
        a, b = y[z == 1], y[z == 0]; return a.mean() - b.mean(), math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    w = np.asarray(w, float); e = 0; v = 0
    for s, g in ((1, z == 1), (-1, z == 0)):
        ww = w[g] / w[g].sum(); m = (ww * y[g]).sum(); e += s * m; v += (ww ** 2 * (y[g] - m) ** 2).sum()
    return e, math.sqrt(v)

cA = np.array(listdata.load("ACCG15_3", coordinate="raw")["n0"], float); cA /= cA.sum()
cB = np.array(listdata.load("ACCG15_4", coordinate="raw")["n0"], float); cB /= cB.sum()

def gen(n, rng, dgm, P11=0.06, PA=0.10, PB=0.12):
    u = rng.random(n); sA = (u < PA).astype(int); sB = ((u < P11) | ((u >= PA) & (u < PA + PB - P11))).astype(int)
    a = rng.choice(5, n, p=cA); b0 = rng.choice(4, n, p=cB); b10 = b0.copy(); b11 = b0.copy(); a1 = a.copy()
    if dgm == "D2":
        mv = ((a + sA) >= 4) & (rng.random(n) < 0.3); b11 = np.where(mv, np.maximum(b0 - 1, 0), b0)
    if dgm == "D3":
        mv = rng.random(n) < 0.03; b11 = np.where(mv, np.maximum(b0 - 1, 0), b0)
    if dgm == "D1":
        mv = (sA == 1) | (a >= 3); b10 = np.where(mv, np.maximum(b0 - 1, 0), b0); b11 = b10.copy()
    za = rng.integers(0, 2, n); zb = rng.integers(0, 2, n)
    ya = a + za * sA
    yb = np.where(za == 1, np.where(zb == 1, b11, b10), b0) + zb * sB
    return ya, yb, za, zb

with Run(__file__, data=[os.path.join(DATA, f) for f in ("accg15_main.csv", "accg15_replication.csv", "amj13_wave2.csv")],
         seed=31, root=os.path.join(W, "r3/results")) as run:
    rng = np.random.default_rng(31); out = {}
    # A. exact identities on random type distributions (own enumeration)
    errs_i, errs_iii = [], []
    for t in range(500):
        J = 3; K = 60
        # random finite population of K types
        cAv = rng.integers(0, J + 1, K); sAv = rng.integers(0, 2, K); sBv = rng.integers(0, 2, K)
        b00 = rng.integers(0, J + 1, K); b10 = rng.integers(0, J + 1, K); b11 = rng.integers(0, J + 1, K)
        w = rng.dirichlet(np.ones(K))
        def E(v): return float((w * v).sum())
        YA = lambda za, zb: cAv + za * sAv
        YB = lambda za, zb: (b00 if za == 0 else (b11 if zb == 1 else b10)) + zb * sBv
        ic = sum(s * E(YA(a, b) * YB(a, b)) for a, b, s in CELLS)
        errs_i.append(abs(ic - (E(sAv * sBv) + E((cAv + sAv) * (b11 - b10)))))
        # (iii) two-directional additive
        cA1 = rng.integers(0, J + 1, K); bB1 = rng.integers(0, J + 1, K)
        YA2 = lambda za, zb: (cA1 if zb == 1 else cAv) + za * sAv
        YB2 = lambda za, zb: (bB1 if za == 1 else b00) + zb * sBv
        ic2 = sum(s * E(YA2(a, b) * YB2(a, b)) for a, b, s in CELLS)
        errs_iii.append(abs(ic2 - (E(sAv * sBv) + E((cA1 - cAv) * (bB1 - b00)))))
    out["identity_i_maxerr"] = max(errs_i); out["identity_iii_maxerr"] = max(errs_iii)
    # B. power of spillover checks (c4's D2/D3 forms; n=2000)
    pw = {}
    for dgm in ("D0", "D1", "D2", "D3"):
        R = 2000; rej = dict(control_only=0, pooled=0, interaction=0); rawb = []; cenb = []
        for r in range(R):
            ya, yb, za, zb = gen(2000, rng, dgm)
            g = zb == 0; e, s = dim(yb[g], za[g]); rej["control_only"] += p2(e / s) < .05
            # pooled check (r1's 'usual'): effect of z_A on Y_B adjusting for z_B (average of within-arm DiMs)
            e0, s0 = dim(yb[zb == 0], za[zb == 0]); e1, s1 = dim(yb[zb == 1], za[zb == 1])
            rej["pooled"] += p2(((e0 + e1) / 2) / (math.hypot(s0, s1) / 2)) < .05
            ic, cov = cellstats(yb[:, None].astype(float), za, zb); rej["interaction"] += p2(ic[0] / math.sqrt(cov[0, 0])) < .05
        pw[dgm] = {k: v / R for k, v in rej.items()}
    out["check_power_n2000"] = pw
    # C. c4-3 simulation, D0 and D3, n=2000: raw vs centred vs optimal control variate
    sim = {}
    for dgm in ("D0", "D1", "D3"):
        R = 2000; rows = []
        for r in range(R):
            ya, yb, za, zb = gen(2000, rng, dgm); e = estimators(ya, yb, za, zb); rows.append([e["raw"], e["cen"], e["cvopt"], e["raw_se"], e["cvopt_se"], e["cen_se_fixedcoef"], e["cen_identity_err"]])
        A = np.array(rows)
        sim[dgm] = dict(emp_se_raw=A[:, 0].std(ddof=1), emp_se_cen=A[:, 1].std(ddof=1), emp_se_cvopt=A[:, 2].std(ddof=1),
                        bias_raw=A[:, 0].mean() - .06, bias_cen=A[:, 1].mean() - .06, bias_cvopt=A[:, 2].mean() - .06,
                        cov_cvopt=float(np.mean(np.abs(A[:, 2] - .06) <= 1.96 * A[:, 4])),
                        cov_cen_fixedSE=float(np.mean(np.abs(A[:, 1] - .06) <= 1.96 * A[:, 5])),
                        max_identity_err=A[:, 6].max())
    out["c43_sim_n2000"] = sim
    # D. ACCG real data
    acc = {}; ratios = []; ratios_cv = []
    for wave in ("main", "replication"):
        d = pd.read_csv(os.path.join(DATA, f"accg15_{wave}.csv"))
        cols = [f"list{k}{s}" for k in range(1, 6) for s in ("treat", "N")] + [f"direct{k}" for k in range(1, 6)] + ["firstbyone"]
        d = d.dropna(subset=cols)
        acc[f"{wave}_n"] = len(d)
        for j, k in itertools.combinations(range(1, 6), 2):
            ya, yb, za, zb = (d[f"list{j}N"].values, d[f"list{k}N"].values, d[f"list{j}treat"].values.astype(int), d[f"list{k}treat"].values.astype(int))
            e = estimators(ya, yb, za, zb)
            if (j, k) == (3, 4):
                bs = []
                n = len(d)
                for _ in range(1000):
                    ix = rng.integers(0, n, n); bs.append(estimators(ya[ix], yb[ix], za[ix], zb[ix])["cen"])
                pa = dim(ya, za)[0]; pb = dim(yb, zb)[0]
                acc[f"{wave}_34"] = dict(raw=[e["raw"], e["raw_se"]], cen=e["cen"], cen_boot_se=float(np.std(bs, ddof=1)),
                                         cvopt=[e["cvopt"], e["cvopt_se"]], pA=pa, pB=pb)
            # bootstrap-free comparison: estimated SEs
            ratios.append(e["raw_se"] / e["cen_se_fixedcoef"]); ratios_cv.append(e["raw_se"] / e["cvopt_se"])
    acc["se_ratio_raw_over_cen_fixedcoef"] = dict(min=min(ratios), median=float(np.median(ratios)), max=max(ratios))
    acc["se_ratio_raw_over_cvopt"] = dict(min=min(ratios_cv), median=float(np.median(ratios_cv)), max=max(ratios_cv))
    out["accg_joint"] = acc
    # E. ACCG direct-block order (c4-2 H5)
    rows = []
    for wave in ("main", "replication"):
        d = pd.read_csv(os.path.join(DATA, f"accg15_{wave}.csv")).dropna(subset=cols)
        for k in range(1, 6):
            c0 = d[d[f"list{k}treat"] == 0]; e, s = dim(c0[f"list{k}N"], c0.directsfirst)
            a1 = d[d.directsfirst == 1]; a0 = d[d.directsfirst == 0]
            d1, s1 = dim(a1[f"list{k}N"], a1[f"list{k}treat"]); d0, s0 = dim(a0[f"list{k}N"], a0[f"list{k}treat"])
            rows.append(dict(wave=wave, k=k, ctrl=e, ctrl_p=p2(e / s), dd=d1 - d0, dd_p=p2((d1 - d0) / math.hypot(s1, s0))))
    out["accg_direct_order"] = dict(rows=rows, ctrl_nominal=sum(r["ctrl_p"] < .05 for r in rows), dd_nominal=sum(r["dd_p"] < .05 for r in rows),
                                    dd_holm=int((holm([r["dd_p"] for r in rows]) < .05).sum()), ctrl_holm=int((holm([r["ctrl_p"] for r in rows]) < .05).sum()))
    # F. AMJ per-order DiMs and the 6 tests
    m = pd.read_csv(os.path.join(DATA, "amj13_wave2.csv"))
    am = {}
    for wl in (None, "weight"):
        tab = {}
        for k in range(1, 5):
            for o in (1, 2):
                g = m[m.order == o]; tab[(k, o)] = dim(g[f"list{k}N"], g[f"list{k}treat"], None if wl is None else g[wl])
        tests = []
        for k, (a, b) in ((1, (2, 1)), (2, (2, 1)), (3, (1, 2)), (4, (1, 2))):
            e = tab[(k, a)][0] - tab[(k, b)][0]; s = math.hypot(tab[(k, a)][1], tab[(k, b)][1]); tests.append((f"list{k} o{a}-o{b}", e, s, p2(e / s)))
        for o in (1, 2):
            tests.append((f"DiM4(o{o})", tab[(4, o)][0], tab[(4, o)][1], p2(tab[(4, o)][0] / tab[(4, o)][1])))
        h = holm([t[3] for t in tests])
        am["unweighted" if wl is None else "weighted"] = [dict(test=t[0], est=t[1], se=t[2], p=t[3], holm=float(hh)) for t, hh in zip(tests, h)]
    out["amj"] = am
    run.save("r3_indep.json", out)
    print(json.dumps(out, indent=1, default=float)); print("stamp", run.stamp)
