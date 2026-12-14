"""Round 3 idea A1-FACT on real data: Aronow, Coppock, Crawford and Green (2015), five list experiments asked of
every respondent, treatment on each list assigned by its own Bernoulli(0.5) draw (MTurk, n about 1,014).
Data: CRAN package `list` 9.2.6, data(combinedListExps) (1,023 rows, 23 variables).

Usage: python3 -I acg15_factorial.py <combinedListExps.rdata | a.csv[+b.csv]> <results_root> [n_boot] [n_gof] [source label]
(Dataverse doi:10.7910/DVN/29984 CSVs: ACCG_main_experiment.csv = the CRAN data; ACCG_replication_experiment.csv = replication wave)

What it computes (no liars and no own-list design effect assumed wherever a joint quantity is reported; the
held-out question, prevalence with both relaxed, is not touched):
  1. per list: J, arm sizes, difference in means, Blair-Imai shares, Blair-Imai design-effect test (Bonferroni),
     eps_min (smallest share whose control count must move) under no liars and no false confessions;
  2. independence of the five assignments (pairwise chi-square) and cross-list spillover tests: list A's count
     distribution compared across list B's arm, within each arm of A (chi-square, mean difference);
  3. per pair (10 pairs): cell sizes, the 2x2 moment estimate of P(Z_A = Z_B = 1), association
     P11 - pi_A pi_B, bootstrap CIs; the closed-form joint table and its negative cells;
  4. per pair: L1 projection of the four observed joint tables onto the factorial model (no DE, no liars, no
     spillover), parametric-bootstrap goodness of fit; on the fitted population, the sharp sets the narrower
     designs (same arm S, opposite arms O, shared control M) would give, Frechet bounds, and the smallest
     cross-list spillover share that loses the sign of the association;
  5. the same joint quantities from the direct questions, for comparison (not truth).
"""
import itertools, json, os, sys
import numpy as np
import pyreadr
from scipy.optimize import linprog
from scipy import stats

A1 = "/mnt/project-files/list-idea-agents/round3/a1"
sys.path.insert(0, A1)
import factorial_id as F  # noqa: E402  (round 3 code: closed form, LP bounds, spillover LP)
L = F.L
from runstamp import Run  # noqa: E402  (sandbox pipeline, on sys.path via factorial_id)

NAMES = {1: "nuclear power", 2: "public transportation", 3: "Spanish-speaking family next door (upset)",
         4: "Muslims prohibited from teaching", 5: "CNN"}
CELLS = F.CELLS
SOURCE = None


def load(path):
    """path: one .rdata file, or one or more Dataverse CSVs joined by '+' (pooled, with a wave column)."""
    if path.endswith(".rdata"):
        df = list(pyreadr.read_r(path).values())[0]
    else:
        import pandas as pd
        parts = [pd.read_csv(p).assign(wave=i) for i, p in enumerate(path.split("+"))]
        df = pd.concat(parts, ignore_index=True)
    cols = [f"list{k}treat" for k in range(1, 6)] + [f"list{k}N" for k in range(1, 6)] + \
           [f"direct{k}" for k in range(1, 6)]
    for c in cols:
        df[c] = df[c].astype(float)
    n_raw = len(df)
    df = df.dropna(subset=cols).reset_index(drop=True)
    return df, n_raw


def per_list(df, k, J):
    t = df[f"list{k}treat"].values.astype(int); r = df[f"list{k}N"].values.astype(int)
    n0 = np.bincount(r[t == 0], minlength=J + 1)[:J + 1]; n1 = np.bincount(r[t == 1], minlength=J + 2)[:J + 2]
    assert r[t == 0].max() <= J and r[t == 1].max() <= J + 1
    d = L.ListData(J, n0, n1, key=f"ACG15_{k}")
    m1, m0 = r[t == 1].mean(), r[t == 0].mean()
    se = np.sqrt(r[t == 1].var(ddof=1) / (t == 1).sum() + r[t == 0].var(ddof=1) / (t == 0).sum())
    # Blair-Imai (2012) test: each pi(y, z) >= 0; one-sided z tests, Bonferroni over the 2(J+1) cells
    F0, F1 = np.cumsum(d.q0), np.cumsum(np.r_[d.q1])
    N0, N1 = n0.sum(), n1.sum()
    ps, shares = [], {}
    for y in range(J + 1):
        a = F0[y] - F1[y]; va = F0[y] * (1 - F0[y]) / N0 + F1[y] * (1 - F1[y]) / N1
        Fm = F0[y - 1] if y else 0.0
        b = F1[y] - Fm; vb = F1[y] * (1 - F1[y]) / N1 + Fm * (1 - Fm) / N0
        shares[f"{y},1"] = float(a); shares[f"{y},0"] = float(b)
        for v, s2 in ((a, va), (b, vb)):
            ps.append(stats.norm.cdf(v / np.sqrt(s2)) if s2 > 0 else (0.0 if v < 0 else 1.0))
    p_bi = min(1.0, min(ps) * len(ps))
    eps = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
    return dict(list=k, item=NAMES[k], J=J, n_control=int(N0), n_treated=int(N1), dim=float(m1 - m0),
                dim_se=float(se), blair_imai_shares=shares, n_negative_shares=int(sum(v < 0 for v in shares.values())),
                bi_test_p_bonferroni=float(p_bi), eps_min_no_liars=float(eps))


def cell_tables(df, a, b, JA, JB):
    out, n = {}, {}
    for c, (tA, tB) in CELLS.items():
        s = df[(df[f"list{a}treat"] == tA) & (df[f"list{b}treat"] == tB)]
        Q = np.zeros((JA + 2, JB + 2))
        for ra, rb in zip(s[f"list{a}N"].astype(int), s[f"list{b}N"].astype(int)):
            Q[ra, rb] += 1
        n[c] = int(Q.sum()); out[c] = Q / Q.sum()
    return out, n


def moment_stats(df, a, b):
    tA, tB = df[f"list{a}treat"].values, df[f"list{b}treat"].values
    rA, rB = df[f"list{a}N"].values, df[f"list{b}N"].values
    prod = rA * rB
    e = {c: prod[(tA == x) & (tB == y)].mean() for c, (x, y) in CELLS.items()}
    p11 = e["TT"] - e["TC"] - e["CT"] + e["CC"]
    piA = rA[tA == 1].mean() - rA[tA == 0].mean(); piB = rB[tB == 1].mean() - rB[tB == 0].mean()
    return p11, piA, piB


def spill_tests(df, a, b, JA):
    """Does list a's count distribution depend on list b's arm? Within each arm of a."""
    out = {}
    for ta in (0, 1):
        s = df[df[f"list{a}treat"] == ta]
        x0 = s[s[f"list{b}treat"] == 0][f"list{a}N"].astype(int); x1 = s[s[f"list{b}treat"] == 1][f"list{a}N"].astype(int)
        K = JA + 1 + ta
        tab = np.array([np.bincount(x0, minlength=K)[:K], np.bincount(x1, minlength=K)[:K]])
        tab = tab[:, tab.sum(0) > 0]
        chi = stats.chi2_contingency(tab)
        out[f"a_arm{ta}"] = dict(mean_bC=float(x0.mean()), mean_bT=float(x1.mean()),
                                 diff=float(x1.mean() - x0.mean()),
                                 p_t=float(stats.ttest_ind(x1, x0, equal_var=False).pvalue),
                                 p_chi2=float(chi.pvalue))
    return out


def project(obs, ncell, JA, JB):
    """L1 projection onto the factorial model: min sum_c w_c sum_ab |Q_c - M_c| over type shares x >= 0,
    sum x = 1 (types (yA, zA, yB, zB), no design effect, no liars, no spillover). Returns misfit, x, fitted tables."""
    T = np.array([(ya, za, yb, zb) for ya in range(JA + 1) for za in (0, 1) for yb in range(JB + 1) for zb in (0, 1)])
    nT = len(T); rows, rhs, w = [], [], []
    N = sum(ncell.values())
    for c, (tA, tB) in CELLS.items():
        ra = T[:, 0] + tA * T[:, 1]; rb = T[:, 2] + tB * T[:, 3]
        for x in range(JA + 2):
            for y in range(JB + 2):
                rows.append(((ra == x) & (rb == y)).astype(float)); rhs.append(obs[c][x, y]); w.append(ncell[c] / N)
    A = np.array(rows); m = len(rows)
    # variables: x (nT), u (m) with u >= |A x - q|
    cvec = np.r_[np.zeros(nT), np.array(w)]
    Aub = np.block([[A, -np.eye(m)], [-A, -np.eye(m)]]); bub = np.r_[np.array(rhs), -np.array(rhs)]
    Aeq = np.r_[np.ones(nT), np.zeros(m)][None]
    r = linprog(cvec, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * (nT + m), method="highs")
    x = r.x[:nT]
    P = np.zeros((JA + 1, 2, JB + 1, 2))
    for (ya, za, yb, zb), v in zip(T, x):
        P[ya, za, yb, zb] += v
    return float(r.fun), P


def types(JA, JB):
    return np.array([(ya, za, yb, zb) for ya in range(JA + 1) for za in (0, 1) for yb in range(JB + 1) for zb in (0, 1)])


def npmle(df, a, b, JA, JB, iters=3000, tol=1e-10):
    """Nonparametric ML over the factorial model's types (no DE, no liars, no spillover), all four cells pooled,
    by EM. Returns P[yA, zA, yB, zB]."""
    T = types(JA, JB)
    tA = df[f"list{a}treat"].values.astype(int); tB = df[f"list{b}treat"].values.astype(int)
    rA = df[f"list{a}N"].values.astype(int); rB = df[f"list{b}N"].values.astype(int)
    key = (tA * 2 + tB) * 10000 + rA * 100 + rB
    u, cnt = np.unique(key, return_counts=True)
    c = u // 10000; ra = (u % 10000) // 100; rb = u % 100
    M = ((T[None, :, 0] + (c[:, None] // 2) * T[None, :, 1] == ra[:, None]) &
         (T[None, :, 2] + (c[:, None] % 2) * T[None, :, 3] == rb[:, None])).astype(float)
    x = np.full(len(T), 1.0 / len(T)); N = cnt.sum()
    for _ in range(iters):
        p = M @ x
        xn = x * (M.T @ (cnt / p)) / N
        if np.abs(xn - x).max() < tol:
            x = xn; break
        x = xn
    P = np.zeros((JA + 1, 2, JB + 1, 2))
    for (ya, za, yb, zb), v in zip(T, x):
        P[ya, za, yb, zb] += v
    return P


def summ(P):
    pa, pb, q = P[:, 1].sum(), P[:, :, :, 1].sum(), P[:, 1, :, 1].sum()
    return np.array([q, pa, pb, q - pa * pb])


def pair(df, a, b, J, rng, n_boot, n_gof):
    JA, JB = J[a], J[b]
    obs, ncell = cell_tables(df, a, b, JA, JB)
    p11, piA, piB = moment_stats(df, a, b)
    # bootstrap over respondents
    idx = np.arange(len(df)); bs = []
    for _ in range(n_boot):
        s = df.iloc[rng.choice(idx, len(idx))]
        q, pa, pb = moment_stats(s, a, b)
        bs.append((q, pa, pb, q - pa * pb))
    bs = np.array(bs)
    ci = lambda v: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
    cf = F.closed_form_p11(obs)
    Pm = npmle(df, a, b, JA, JB); est = summ(Pm)
    nb = []
    for _ in range(max(n_boot // 4, 50)):
        s = df.iloc[rng.choice(idx, len(idx))]
        nb.append(summ(npmle(s, a, b, JA, JB, iters=1500)))
    nb = np.array(nb)
    ml = dict(p11=float(est[0]), piA=float(est[1]), piB=float(est[2]), cov=float(est[3]),
              p11_se=float(nb[:, 0].std(ddof=1)), p11_ci=ci(nb[:, 0]), cov_se=float(nb[:, 3].std(ddof=1)),
              cov_ci=ci(nb[:, 3]), piA_se=float(nb[:, 1].std(ddof=1)), piB_se=float(nb[:, 2].std(ddof=1)),
              n_boot=int(len(nb)),
              cond_B_given_A=float(est[0] / est[1]) if est[1] > 0 else None,
              cond_B_given_notA=float((est[2] - est[0]) / (1 - est[1])) if est[1] < 1 else None)
    misfit, P = project(obs, ncell, JA, JB)
    # parametric bootstrap of the misfit under the fitted model
    fit_obs = {c: F.observe(P, c) for c in CELLS}
    null = []
    for _ in range(n_gof):
        sim = {}
        for c in CELLS:
            flat = fit_obs[c].ravel(); flat = np.clip(flat, 0, None); flat = flat / flat.sum()
            sim[c] = (rng.multinomial(ncell[c], flat) / ncell[c]).reshape(fit_obs[c].shape)
        null.append(project(sim, ncell, JA, JB)[0])
    p_gof = float((1 + sum(v >= misfit - 1e-12 for v in null)) / (1 + len(null)))
    fpiA, fpiB = P[:, 1].sum(), P[:, :, :, 1].sum()
    fp11 = P[:, 1, :, 1].sum()
    fit = dict(p11=float(fp11), piA=float(fpiA), piB=float(fpiB), cov=float(fp11 - fpiA * fpiB),
               frechet=[float(max(0, fpiA + fpiB - 1)), float(min(fpiA, fpiB))])
    for dsg in ("S", "O", "M", "F"):
        bd = F.lp_bounds(fit_obs, dsg, JA, JB)
        fit[dsg] = None if bd is None else [float(bd[0]), float(bd[1])]
        if bd is not None:
            ind = fpiA * fpiB
            fit[dsg + "_sign_identified"] = bool(bd[0] > ind + 1e-9 or bd[1] < ind - 1e-9)
    sign = 1 if fit["cov"] > 0 else -1
    fit["min_spill_to_lose_sign"] = F.min_spill_to_flip(fit_obs, JA, JB, fpiA, fpiB, sign) if abs(fit["cov"]) > 1e-9 else 0.0
    # direct questions
    dA, dB = df[f"direct{a}"].values, df[f"direct{b}"].values
    direct = dict(p11=float((dA * dB).mean()), piA=float(dA.mean()), piB=float(dB.mean()),
                  cov=float((dA * dB).mean() - dA.mean() * dB.mean()), phi=float(np.corrcoef(dA, dB)[0, 1]))
    chi_assign = stats.chi2_contingency(pd_crosstab(df[f"list{a}treat"], df[f"list{b}treat"]))
    return dict(A=a, B=b, itemA=NAMES[a], itemB=NAMES[b], n_cells=ncell, assign_indep_p=float(chi_assign.pvalue),
                moment=dict(p11=float(p11), p11_se=float(bs[:, 0].std(ddof=1)), p11_ci=ci(bs[:, 0]),
                            piA=float(piA), piB=float(piB), cov=float(p11 - piA * piB),
                            cov_se=float(bs[:, 3].std(ddof=1)), cov_ci=ci(bs[:, 3])),
                closed_form=dict(n_cells=int(cf.size), n_negative=int((cf < -1e-12).sum()),
                                 min_cell=float(cf.min()), sum=float(cf.sum())),
                npmle=ml, gof=dict(l1_misfit=misfit, p_parametric=p_gof, n_sim=n_gof),
                fitted=fit, direct=direct,
                spill_A_on_B_arm=spill_tests(df, a, b, JA), spill_B_on_A_arm=spill_tests(df, b, a, JB))


def pd_crosstab(x, y):
    return np.array([[int(((x == i) & (y == j)).sum()) for j in (0, 1)] for i in (0, 1)])


def main(path, n_boot, n_gof):
    rng = np.random.default_rng(20261213)
    df, n_raw = load(path)
    J = {k: int(df.loc[df[f"list{k}treat"] == 0, f"list{k}N"].max()) for k in range(1, 6)}
    lists = [per_list(df, k, J[k]) for k in range(1, 6)]
    pairs = [pair(df, a, b, J, rng, n_boot, n_gof) for a, b in itertools.combinations(range(1, 6), 2)]
    # by order of the direct block (Study A: directs first; Study B: lists first), the prejudice pair only
    by_order = {}
    for lab, col in (("directs_first", "directsfirst"), ("lists_first", "listsfirst")):
        s = df[df[col] == 1]
        e = summ(npmle(s, 3, 4, J[3], J[4]))
        by_order[lab] = dict(n=int(len(s)), p11=float(e[0]), piA=float(e[1]), piB=float(e[2]), cov=float(e[3]))
    P34 = npmle(df, 3, 4, J[3], J[4])
    joint34 = {f"yA={ya},zA={za},yB={yb},zB={zb}": float(P34[ya, za, yb, zb])
               for ya in range(J[3] + 1) for za in (0, 1) for yb in range(J[4] + 1) for zb in (0, 1)
               if P34[ya, za, yb, zb] > 1e-6}
    return dict(npmle_joint_3x4=joint34, source=SOURCE,
                n_raw=int(n_raw), n_used=int(len(df)), J=J, lists=lists, pairs=pairs,
                prejudice_pair_by_order=by_order, n_boot=n_boot, n_gof=n_gof)


if __name__ == "__main__":
    path, root = sys.argv[1], sys.argv[2]
    n_boot = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    n_gof = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    SOURCE = sys.argv[5] if len(sys.argv) > 5 else "CRAN list 9.2.6 data(combinedListExps); Aronow, Coppock, Crawford and Green (2015)"
    with Run(__file__, data=path.split("+"), seed=20261213, root=root) as run:
        res = main(path, n_boot, n_gof)
        run.save("acg15_results.json", res)
        print("stamp", run.stamp)
