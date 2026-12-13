# Run: python3 -I le_c1_bcm_breakdown.py (from this folder). Printed 2026-12-13: duplicates G.1 rows 10=5, 12=6;
#   vote buying all k=19: DL -0.0827 (se 0.0220), Bayes -0.0831 (sd 0.0242); dedup k=17: DL -0.0702 (0.0223), Bayes -0.0706 (0.0248)
#   Delta* one-sided 5%  (DL / REML / Bayes): VB all .0465/.0462/.0444; VB dedup .0336/.0331/.0311; turnout .0141/.0150/.0023; religious 0
#   Delta* card rule 1.96 (DL / REML / Bayes):  VB all .0396/.0391/.0364; VB dedup .0266/.0260/.0227; turnout .0038/.0048/0; religious 0
#   racial (11 rows, BCM Table 4 has 9: do not use) DL .0526 (.0198); top-biased share to erase VB dedup Bayes 1-sided .0108
"""LE-C1 reconciliation: breakdown design effect (list bias) Delta* for the sign of the pooled sensitivity bias in the
Blair, Coppock and Moor (2020) meta-analysis, by topic, estimator, duplicate handling and test level.

Data: data/bcm_appendixG.csv, study rows of BCM's appendix Tables G.1-G.4 and G.6 (transcribed from the authors'
appendix PDF; G.1 and G.6 were checked cell by cell against the PDF by a refuter on 2026-12-13, the rest were not).
S_k = direct_k - list_k (BCM's sign: negative = under-reporting). Var_k = se_direct^2 + se_list^2 (BCM's choice).
Estimators, written independently of the idea agents' code:
  DL    DerSimonian-Laird random effects;
  REML  restricted ML for tau^2 (1-d bounded search);
  Bayes BCM's model y_k ~ N(theta_k, s_k), theta_k ~ N(mu, tau), flat priors on mu and tau >= 0; the posterior is
        computed on a 2-d (mu, tau) grid (no sampling), so it is deterministic.
Breakdown: the pooled bias keeps its sign under any per-study list bias |e_k| <= Delta iff the shifted interval
excludes 0: Delta* = max(0, |mu| - z se) (normal) or the distance from 0 of the posterior quantile (Bayes).
z = 1.645 (one-sided 5%, used by the idea agents) and z = 1.96 (LE-C1's formula, two-sided 95%).
Duplicates: rows whose (direct, list, list_se, n) repeat an earlier row are flagged and dropped in
the 'dedup' variant.
"""
import csv, os
import numpy as np
from scipy import optimize, stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, "data", "bcm_appendixG.csv"))))


def dl(y, v):
    w = 1 / v; mf = w @ y / w.sum(); Q = w @ (y - mf) ** 2; k = len(y)
    t2 = max(0.0, (Q - (k - 1)) / (w.sum() - (w ** 2).sum() / w.sum()))
    W = 1 / (v + t2)
    return W @ y / W.sum(), np.sqrt(1 / W.sum()), np.sqrt(t2)


def reml(y, v):
    def nll(t):
        W = 1 / (v + t * t); m = W @ y / W.sum()
        return 0.5 * (np.log(v + t * t).sum() + np.log(W.sum()) + W @ (y - m) ** 2)
    t = optimize.minimize_scalar(nll, bounds=(0, 1), method="bounded", options={"xatol": 1e-8}).x
    W = 1 / (v + t * t)
    return W @ y / W.sum(), np.sqrt(1 / W.sum()), t


def bayes(y, v, n_mu=2401, n_tau=1500):
    mus = np.linspace(-0.5, 0.5, n_mu); taus = np.linspace(0, 0.4, n_tau)
    M, T = np.meshgrid(mus, taus, indexing="ij")
    ll = np.zeros_like(M)
    for yk, vk in zip(y, v):
        s2 = vk + T ** 2
        ll += -0.5 * np.log(s2) - 0.5 * (yk - M) ** 2 / s2
    p = np.exp(ll - ll.max()); p /= p.sum()
    pm = p.sum(1); cdf = np.cumsum(pm)
    q = lambda a: float(np.interp(a, cdf, mus))
    mean = float(pm @ mus); sd = float(np.sqrt(pm @ (mus - mean) ** 2))
    return mean, sd, {a: q(a) for a in (0.025, 0.05, 0.95, 0.975)}


def dup_rows(r):
    seen, dup = {}, []
    for x in r:
        key = tuple(x[c] for c in ("direct", "list", "list_se", "n"))   # direct_se may differ by a rounding
        if key in seen:
            dup.append((x["row"], x["study"], seen[key][:2] + (seen[key][2] + " vs " + x["direct_se"],)))
        else:
            seen[key] = (x["row"], x["study"], "direct_se " + x["direct_se"])
    return dup


DOMS = ["G.1 vote buying", "G.6 voter turnout", "G.4 religious prejudice", "G.2 racial prejudice"]
print(f"{'domain':26s} {'set':6s} {'k':>3s} | {'DL mu':>7s} {'se':>6s} | {'REML mu':>7s} {'se':>6s} | {'Bayes mu':>8s} {'sd':>6s} "
      f"| D*1s DL  REML  Bayes | D*card DL  REML  Bayes")
for dom in DOMS:
    r = [x for x in ROWS if x["table"] == dom]
    dups = dup_rows(r)
    if dups:
        print(f"  duplicates in {dom}: " + "; ".join(f"row {a} {b} = row {c[0]} {c[1]} ({c[2]})" for a, b, c in dups))
    drop = {a for a, _, _ in dups}
    for label, keep in (("all", r), ("dedup", [x for x in r if x["row"] not in drop])):
        if label == "dedup" and not drop:
            continue
        y = np.array([float(x["direct"]) - float(x["list"]) for x in keep])
        v = np.array([float(x["direct_se"]) ** 2 + float(x["list_se"]) ** 2 for x in keep])
        m1, s1, t1 = dl(y, v); m2, s2, t2 = reml(y, v); mb, sb, qb = bayes(y, v)
        sg = np.sign(m1)
        bd = lambda m, s, z: max(0.0, abs(m) - z * s)
        bq = lambda a: max(0.0, (-qb[1 - a]) if sg < 0 else qb[a])
        one = (bd(m1, s1, 1.645), bd(m2, s2, 1.645), bq(0.05))
        two = (bd(m1, s1, 1.96), bd(m2, s2, 1.96), bq(0.025))
        print(f"{dom:26s} {label:6s} {len(y):3d} | {m1:7.4f} {s1:6.4f} | {m2:7.4f} {s2:6.4f} | {mb:8.4f} {sb:6.4f} "
              f"| {one[0]:.4f} {one[1]:.4f} {one[2]:.4f} | {two[0]:.4f} {two[1]:.4f} {two[2]:.4f}"
              f"   tau DL {t1:.3f}  Bayes 95% [{qb[0.025]:.3f}, {qb[0.975]:.3f}]")

# Share of treated respondents pushed to the ceiling (top-biased error, J = 4, control mean J/2, prevalence pi) that
# inflates the list by Delta*: r = Delta* / (J + 1 - J/2 - pi). Rough: J and the control mean are assumptions.
for name, d in (("VB all DL", 0.0465), ("VB dedup DL", 0.0336), ("VB dedup Bayes", 0.0307)):
    print(f"top-biased share to erase {name} (pi 0.15): {d / (5 - 2 - 0.15):.4f}; uniform careless share r(0.5-pi): {d / 0.35:.3f}")
