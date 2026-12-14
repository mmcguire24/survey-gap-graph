"""Round 3 idea A1-FACT, real data with the narrower designs: Ahlquist, Mayer and Jackman, 2013 wave (YouGov,
n = 3,000), file AMJ_wave_2.sav from Dataverse doi:10.7910/DVN/ELHTWJ (Ahlquist 2017 replication archive).

Design read from the file: one random draw ("group") sets the arm of all four lists.
  group 1: A treated, B control, C control, D treated;  group 2: A control, B treated, C treated, D control.
  A = repeat/fraudulent voting, B = vote buying, C = common illegal/undesirable behaviour, D = impossible event.
So pairs (A,D) and (B,C) are same-arm (design S: cells CC and TT only); the other four pairs are opposite-arm
(design O: cells TC and CT only). No pair has the 2x2.

Usage: python3 -I amj13_designs.py <AMJ_wave_2.sav> <results_root> [n_boot] [n_gof]

Computes, unweighted, no liars and no own-list design effect assumed for every joint quantity (the held-out
question, prevalence with both relaxed, is not touched):
  1. per list: difference in means, Blair-Imai shares and test, eps_min under no liars + no false confessions;
  2. per pair: cell sizes; NPMLE of the type distribution from the two observed cells (EM; the joint is not
     point identified, EM returns one member); likelihood-ratio goodness of fit with parametric bootstrap;
     on the fitted population, the sharp set of P(Z_A = Z_B = 1) under the pair's actual design, the Frechet
     bounds from the margins, and whether the sign of P11 - pi_A pi_B is identified; respondent bootstrap
     (within cell) of the sharp-set endpoints.
"""
import itertools, json, os, sys
import numpy as np
import pyreadstat
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import acg15_factorial as G  # noqa: E402  (per_list, npmle, summ; brings in round 3 factorial_id as G.F)
F = G.F
from runstamp import Run  # noqa: E402

NAMES = {1: "A repeat/fraudulent voting", 2: "B vote buying", 3: "C common illegal/undesirable behaviour",
         4: "D impossible event"}
G.NAMES = NAMES
TREAT_G1 = {1: 1, 2: 0, 3: 0, 4: 1}
PAIRS = {(1, 2): "O", (1, 3): "O", (1, 4): "S", (2, 3): "S", (2, 4): "O", (3, 4): "O"}


def load(path):
    raw, meta = pyreadstat.read_sav(path)
    out = {"group": raw["group"].values, "order": raw["order"].values}
    both = {}
    for k, q in zip(range(1, 5), "abcd"):
        a, b = raw[f"Q{q}"], raw[f"Q{q}2"]
        both[k] = int((a.notna() & b.notna()).sum())
        out[f"list{k}N"] = a.combine_first(b).values
        out[f"list{k}treat"] = np.where(raw["group"] == 1, TREAT_G1[k], 1 - TREAT_G1[k]).astype(float)
    import pandas as pd
    df = pd.DataFrame(out)
    n_raw = len(df)
    df = df.dropna().reset_index(drop=True)
    return df, n_raw, both


def loglik(df, a, b, P):
    tA = df[f"list{a}treat"].values.astype(int); tB = df[f"list{b}treat"].values.astype(int)
    rA = df[f"list{a}N"].values.astype(int); rB = df[f"list{b}N"].values.astype(int)
    ll = 0.0
    for c, (x, y) in F.CELLS.items():
        m = (tA == x) & (tB == y)
        if m.sum() == 0:
            continue
        Q = F.observe(P, c)
        ll += np.log(np.maximum(Q[rA[m], rB[m]], 1e-300)).sum()
    return ll


def saturated(df, a, b):
    tA = df[f"list{a}treat"].values.astype(int); tB = df[f"list{b}treat"].values.astype(int)
    rA = df[f"list{a}N"].values.astype(int); rB = df[f"list{b}N"].values.astype(int)
    ll = 0.0
    for x, y in ((0, 0), (1, 0), (0, 1), (1, 1)):
        m = (tA == x) & (tB == y)
        if m.sum() == 0:
            continue
        _, cnt = np.unique(rA[m] * 100 + rB[m], return_counts=True)
        ll += (cnt * np.log(cnt / m.sum())).sum()
    return ll


def simulate(df, a, b, P, rng):
    """Draw a dataset of the same cell sizes from population P."""
    tA = df[f"list{a}treat"].values.astype(int); tB = df[f"list{b}treat"].values.astype(int)
    new = df[[f"list{a}treat", f"list{b}treat"]].copy()
    rA = np.zeros(len(df), int); rB = np.zeros(len(df), int)
    for c, (x, y) in F.CELLS.items():
        m = np.where((tA == x) & (tB == y))[0]
        if len(m) == 0:
            continue
        Q = F.observe(P, c); p = Q.ravel() / Q.sum()
        d = rng.choice(len(p), size=len(m), p=p)
        rA[m], rB[m] = np.divmod(d, Q.shape[1])
    new[f"list{a}N"] = rA; new[f"list{b}N"] = rB
    return new


def sharp(P, design, JA, JB):
    obs = {c: F.observe(P, c) for c in F.DESIGNS[design]}
    return F.lp_bounds(obs, design, JA, JB)


def pair(df, a, b, J, rng, n_boot, n_gof):
    design = PAIRS[(a, b)]
    JA, JB = J[a], J[b]
    tA, tB = df[f"list{a}treat"].values, df[f"list{b}treat"].values
    cells = {c: int(((tA == x) & (tB == y)).sum()) for c, (x, y) in F.CELLS.items()}
    P = G.npmle(df, a, b, JA, JB)
    q, pa, pb, cov = G.summ(P)
    lo, hi = sharp(P, design, JA, JB)
    fre = (max(0.0, pa + pb - 1), min(pa, pb))
    # goodness of fit: likelihood ratio vs saturated, parametric bootstrap from the fit
    lr = 2 * (saturated(df, a, b) - loglik(df, a, b, P))
    lr_b = []
    for _ in range(n_gof):
        s = simulate(df, a, b, P, rng)
        Pb = G.npmle(s, a, b, JA, JB, iters=1500, tol=1e-8)
        lr_b.append(2 * (saturated(s, a, b) - loglik(s, a, b, Pb)))
    p_gof = float((1 + np.sum(np.array(lr_b) >= lr)) / (1 + n_gof))
    # respondent bootstrap within cell of the sharp-set endpoints and margins
    idx = {c: np.where((tA == x) & (tB == y))[0] for c, (x, y) in F.CELLS.items()}
    B = []
    for _ in range(n_boot):
        ii = np.concatenate([rng.choice(v, len(v)) for v in idx.values() if len(v)])
        Pb = G.npmle(df.iloc[ii], a, b, JA, JB, iters=1500, tol=1e-8)
        _, pab, pbb, _ = G.summ(Pb)
        lb = sharp(Pb, design, JA, JB)
        if lb is not None:
            B.append([lb[0], lb[1], pab, pbb, lb[0] - pab * pbb, lb[1] - pab * pbb])
    B = np.array(B)
    ci = lambda col: [float(np.percentile(B[:, col], 2.5)), float(np.percentile(B[:, col], 97.5))]
    return dict(pair=[a, b], items=[NAMES[a], NAMES[b]], design=design, cells=cells,
                fitted_piA=float(pa), fitted_piB=float(pb),
                sharp_p11=[lo, hi], sharp_assoc=[lo - pa * pb, hi - pa * pb], frechet_p11=list(map(float, fre)),
                sign_identified=bool(lo - pa * pb > 1e-9 or hi - pa * pb < -1e-9),
                width_vs_frechet=float((hi - lo) / max(fre[1] - fre[0], 1e-12)),
                gof_lr=float(lr), gof_p=p_gof,
                boot_n=int(len(B)), boot_ci_lower_end=ci(0), boot_ci_upper_end=ci(1),
                boot_ci_assoc_lower_end=ci(4), boot_ci_assoc_upper_end=ci(5),
                boot_share_sign_identified=float(np.mean((B[:, 4] > 1e-9) | (B[:, 5] < -1e-9))))


def main(path, n_boot, n_gof):
    rng = np.random.default_rng(20261213)
    df, n_raw, both = load(path)
    J = {k: int(df.loc[df[f"list{k}treat"] == 0, f"list{k}N"].max()) for k in range(1, 5)}
    lists = [G.per_list(df, k, J[k]) for k in range(1, 5)]
    pairs = [pair(df, a, b, J, rng, n_boot, n_gof) for a, b in PAIRS]
    grp = {int(g): int((df["group"] == g).sum()) for g in (1, 2)}
    return dict(source="Dataverse doi:10.7910/DVN/ELHTWJ AMJ_wave_2.sav (Ahlquist, Mayer and Jackman 2013 wave)",
                n_raw=int(n_raw), n_used=int(len(df)), rows_with_both_versions=both, J=J, group_sizes=grp,
                group_binomial_p=float(stats.binomtest(grp[1], grp[1] + grp[2]).pvalue),
                lists=lists, pairs=pairs, n_boot=n_boot, n_gof=n_gof, weights="unweighted")


if __name__ == "__main__":
    path, root = sys.argv[1], sys.argv[2]
    n_boot = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    n_gof = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    with Run(__file__, data=[path], seed=20261213, root=root) as run:
        res = main(path, n_boot, n_gof)
        run.save("amj13_results.json", res)
        print("stamp", run.stamp)
