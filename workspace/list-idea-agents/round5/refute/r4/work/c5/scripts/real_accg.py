"""Real-data analysis on ACCG (2015) respondent files (loaded with pandas; not in listdata).
Part A (C5-ADM): reproduce the 10 published Placebo Test I numbers (main wave, Tables 4 and 7), then run the
  mean (ACCG Wald), permutation mean, permutation chi-square and permutation KS admitter tests on 5 items x
  2 orders x 2 waves = 20 cells, with Holm and BH within method.
Part B (C5-HYB): directs-first half (direct answered before the list arm can act on it), direct question as the
  b = 1 known-probability component (held truthful: no liars, no false confessions on list and direct). Hybrid
  mean test (DiM - direct share), trait-resolved mean test (Delta_0, Delta_1), and the full within-trait test
  (exact permutation of T within direct strata of W = Y - T*D). Primary family: items 1, 2, 5 x 2 waves (6);
  secondary: items 3, 4 x 2 waves (4). Holm within method and family.
Complete cases on all columns (this reproduces ACCG's n = 500 / 514)."""
import sys, os, math
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round5/refute/r4/work/sandbox/fields/list_experiments/pipeline")
import adm as A
import hyb as H
import mstats
from runstamp import Run

DD = "/mnt/project-files/list-idea-agents/round5/seed/data/"
FILES = {"main": DD + "accg15_main.csv", "replication": DD + "accg15_replication.csv"}
ROOT = os.path.join(os.path.dirname(HERE), "results")
JS = {1: 4, 2: 3, 3: 4, 4: 3, 5: 4}
PUBLISHED = {  # ACCG 2015 Tables 4 (directs first, Study A) and 7 (lists first, Study B): beta, SE, p, n
    ("directs_first", 1): (1.054, .095, .568, 328), ("directs_first", 2): (.790, .091, .021, 269),
    ("directs_first", 3): (.848, .279, .585, 51), ("directs_first", 4): (1.008, .237, .973, 55),
    ("directs_first", 5): (.696, .143, .034, 222),
    ("lists_first", 1): (.881, .113, .294, 310), ("lists_first", 2): (.913, .091, .339, 277),
    ("lists_first", 3): (.767, .229, .309, 58), ("lists_first", 4): (.700, .285, .293, 53),
    ("lists_first", 5): (.847, .135, .256, 255)}
B = 9999


def holm(p):
    p = np.asarray(p); o = np.argsort(p); m = len(p); adj = np.empty(m); run = 0
    for i, k in enumerate(o):
        run = max(run, (m - i) * p[k]); adj[k] = min(1, run)
    return adj


def bh(p):
    p = np.asarray(p); o = np.argsort(p)[::-1]; m = len(p); adj = np.empty(m); run = 1
    for i, k in enumerate(o):
        run = min(run, p[k] * m / (m - i)); adj[k] = run
    return adj


def strata_perm_chi2(W, T, D, Bp, rng):
    """Exact permutation of T within each D stratum; statistic = sum over strata of the W x T chi-square."""
    obs, perm = 0.0, np.zeros(Bp)
    for s in (0, 1):
        m = D == s
        w, t = W[m], T[m]
        cats = np.unique(w); oh = (w[:, None] == cats[None, :]).astype(float)
        obs += A._stats(t[None, :].astype(float), oh, w.astype(float))[1][0]
        P = np.array([rng.permutation(t) for _ in range(Bp)], float)
        perm += A._stats(P, oh, w.astype(float))[1]
    return obs, float((1 + (perm >= obs - 1e-9).sum()) / (Bp + 1))


with Run(__file__, data=list(FILES.values()), seed=11, root=ROOT) as run:
    rng = np.random.default_rng(11)
    out = dict(reproduction=[], admitter=[], hybrid=[])
    for wave, path in FILES.items():
        d = pd.read_csv(path).dropna()
        for order, col in (("directs_first", "directsfirst"), ("lists_first", "listsfirst")):
            g = d[d[col] == 1]
            for j, J in JS.items():
                D = g[f"direct{j}"].values.astype(int); T = g[f"list{j}treat"].values.astype(int)
                Y = g[f"list{j}N"].values.astype(int)
                adm = D == 1
                y1, y0 = Y[adm & (T == 1)].astype(float), Y[adm & (T == 0)].astype(float)
                b, se, p = A.accg_placebo1(y1, y0)
                if wave == "main":
                    pb = PUBLISHED[(order, j)]
                    out["reproduction"].append(dict(order=order, item=j, beta=round(b, 3), se=round(se, 3),
                        p=round(p, 3), n=int(adm.sum()), published=pb,
                        match=bool(abs(round(b, 3) - pb[0]) < 1e-9 and abs(round(se, 3) - pb[1]) < 1e-9
                                   and abs(round(p, 3) - pb[2]) < 1e-9 and adm.sum() == pb[3])))
                W = (Y - T)[adm]
                pv = A.perm_tests(W, T[adm], B, rng)
                out["admitter"].append(dict(wave=wave, order=order, item=j, n_adm=int(adm.sum()), beta=b, se=se,
                    accg_wald=p, **pv, tv_plugin=float(0.5 * np.abs(
                        np.bincount(W[T[adm] == 1] + 1, minlength=J + 2) / (T[adm] == 1).sum()
                        - np.bincount(W[T[adm] == 0] + 1, minlength=J + 2) / (T[adm] == 0).sum()).sum()),
                    treated_admitters_reporting_0=int(((Y == 0) & adm & (T == 1)).sum())))
                if order == "directs_first":
                    C = H.constraint_matrices(J, 0.0, 1.0, w=((T == 0).mean(), (T == 1).mean()))
                    cnt = H.cell_counts(Y, D, T, J)
                    sm, _, pm, em = H.wald(cnt, C["mean"])
                    stt, dft, pt, et = H.wald(cnt, C["trait"])
                    # SEs of Delta_0, Delta_1 from the plug-in covariance
                    ps = [c / c.sum() for c in cnt]; Lc = ps[0].size
                    V = np.zeros((2 * Lc, 2 * Lc))
                    for t_, (c, q) in enumerate(zip(cnt, ps)):
                        q = q.ravel(); V[t_ * Lc:(t_ + 1) * Lc, t_ * Lc:(t_ + 1) * Lc] = (np.diag(q) - np.outer(q, q)) / c.sum()
                    sed = np.sqrt(np.diag(C["trait"] @ V @ C["trait"].T))
                    Wf = Y - T * D
                    chi_obs, pf = strata_perm_chi2(Wf, T, D, B, rng)
                    out["hybrid"].append(dict(wave=wave, item=j, n=int(len(Y)), family="primary" if j in (1, 2, 5)
                        else "secondary", mean_test_est=float(em[0]), mean_test_p=pm,
                        Delta0=float(et[0]), Delta0_se=float(sed[0]), Delta1=float(et[1]), Delta1_se=float(sed[1]),
                        trait_test_p=pt, full_perm_chi2=chi_obs, full_perm_p=pf,
                        placebo2_D_by_T=float(D[T == 1].mean() - D[T == 0].mean())))
    for k in ("accg_wald", "mean_perm", "chi2_perm", "ks_perm"):
        ps = [r[k] for r in out["admitter"]]
        for r, h, q in zip(out["admitter"], holm(ps), bh(ps)):
            r[k + "_holm20"] = float(h); r[k + "_bh20"] = float(q)
    for fam in ("primary", "secondary"):
        rows = [r for r in out["hybrid"] if r["family"] == fam]
        for k in ("mean_test_p", "trait_test_p", "full_perm_p"):
            for r, h in zip(rows, holm([r[k] for r in rows])):
                r[k + "_holm"] = float(h)
    run.save("accg_results.json", out)
    print("reproduced", sum(r["match"] for r in out["reproduction"]), "of", len(out["reproduction"]))
    for r in out["reproduction"]:
        if not r["match"]: print("MISMATCH", r)
    pd.set_option("display.width", 250)
    print(pd.DataFrame(out["admitter"])[["wave", "order", "item", "n_adm", "beta", "accg_wald", "mean_perm", "chi2_perm",
          "ks_perm", "chi2_perm_holm20", "accg_wald_holm20", "chi2_perm_bh20", "tv_plugin", "treated_admitters_reporting_0"]].round(4))
    print(pd.DataFrame(out["hybrid"]).round(4).to_string())
    print(run.dir)
