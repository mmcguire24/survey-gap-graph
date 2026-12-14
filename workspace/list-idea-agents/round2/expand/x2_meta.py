"""X2: bias-aware meta-analysis of sensitivity bias under partial identification.

Data 1: Blair, Coppock and Moor (2020) appendix G study-level direct and list estimates (transcribed, see
downloads/bcm2020/README.txt), domains with one coded direction: vote buying (under), religious prejudice (under),
voter turnout (over).
Data 2: the 32 count lists in engine/data/lists.json (field evidence on the size of mean design effects).

1. DerSimonian-Laird random-effects mean of S = direct - list per domain (check against BCM Table 4).
2. Identified set of the domain mean of true S when every list may carry a study-specific mean design effect
   |m_k| <= eta of either sign (the set is mu +- eta; it does not shrink with the number of studies), with the
   deflation-only variant (m_k in [-eta, 0], list too low), and the attenuation model (the list absorbs a share
   lambda of the direct-question bias: S_obs = (1 - lambda) S_true). Breakdown eta* for the sign of the domain mean
   using a one-sided Imbens-Manski bound: |mu| - eta - 1.645 se > 0.
3. Field evidence: for each count list, the identified interval of the mean design effect m = E[y1 - y0] (raw item
   coordinates) under no liars and no false confessions, and the smallest |m| the data allow; compared with eta*.
4. Simulation (no assumption about design-effect means built into the estimator): K studies drawn with
   study-specific mean design effects from three field-level laws (mean zero, deflation-centred, mixed); coverage of
   the usual RE 95% interval for the true domain mean vs K.
Writes x2_results.json.
"""
import csv, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
import listlp as L  # noqa: E402

rows = list(csv.DictReader(open(os.path.join(HERE, "downloads", "bcm2020", "bcm_appendixG.csv"))))
DOM = {"G.1 vote buying": "under", "G.4 religious prejudice": "under", "G.6 voter turnout": "over"}


def dl(y, v):
    w = 1 / v
    mu_f = (w @ y) / w.sum()
    Q = w @ (y - mu_f) ** 2
    k = len(y)
    tau2 = max(0.0, (Q - (k - 1)) / (w.sum() - (w ** 2).sum() / w.sum()))
    ws = 1 / (v + tau2)
    mu = (ws @ y) / ws.sum()
    return float(mu), float(np.sqrt(1 / ws.sum())), float(tau2), ws / ws.sum()


res = {"domains": {}, "lists": [], "sim": []}
for dom, direction in DOM.items():
    r = [x for x in rows if x["table"] == dom]
    d = np.array([float(x["direct"]) for x in r]); l = np.array([float(x["list"]) for x in r])
    v = np.array([float(x["direct_se"]) ** 2 + float(x["list_se"]) ** 2 for x in r])
    S = d - l
    mu, se, tau2, w = dl(S, v)
    z = 1.645
    eta_star_sym = max(0.0, abs(mu) - z * se)                 # mu +- eta excludes 0 (one-sided)
    # deflation only: S_true in [mu - eta, mu]; under-reporting (mu<0) can never be lost, over-reporting lost at:
    eta_star_defl = np.inf if mu < 0 else max(0.0, mu - z * se)
    lam_note = "attenuation S_obs=(1-lambda)S_true rescales mu and se alike: the sign test is unchanged"
    res["domains"][dom] = {"direction": direction, "k": len(r), "mu_RE": round(mu, 4), "se_RE": round(se, 4),
                           "tau": round(np.sqrt(tau2), 4), "mean_abs_S": round(float(np.mean(np.abs(S))), 4),
                           "eta_star_symmetric": round(eta_star_sym, 4),
                           "eta_star_deflation_only": eta_star_defl if np.isinf(eta_star_defl) else round(eta_star_defl, 4),
                           "identified_set_mean_at_eta": {str(e): [round(mu - e, 4), round(mu + e, 4)]
                                                          for e in (0.01, 0.02, 0.05)},
                           "attenuation": {str(lam): round(mu / (1 - lam), 4) for lam in (0.25, 0.5)},
                           "note": lam_note}
    print(dom, res["domains"][dom])

# 3. field evidence from count lists
LISTS = json.load(open(os.path.join(HERE, "..", "..", "engine", "data", "lists.json")))["lists"]
for dd in LISTS:
    if dd["key"] == "RIS16_yes":
        continue
    data = L.ListData(J=dd["J"], n0=dd["n0"], n1=dd["n1"], affirmative=dd["affirmative"], key=dd["key"])
    m = L.Model(data)
    for a in (L.NoLiars(), L.NoFalseConfessions()):
        a.apply(m)
    shift = (m.y1 - m.y0).astype(float)
    lo, _ = m.solve(shift); hi, _ = m.solve(shift, maximize=True)
    sign = 1 if dd["affirmative"] else -1                     # back to raw item coordinates
    lo_r, hi_r = sorted([sign * lo, sign * hi])
    minabs = 0.0 if lo_r <= 0 <= hi_r else min(abs(lo_r), abs(hi_r))
    # same under TV-sharp bound: smallest TV design effect
    eps = L.min_design_effect(data)
    res["lists"].append({"key": dd["key"], "J": dd["J"], "dim_raw": round(sign * data.dim + (0 if dd["affirmative"] else 1), 4),
                         "m_interval_raw": [round(lo_r, 4), round(hi_r, 4)], "min_abs_m": round(minabs, 4),
                         "eps_min": round(eps, 4)})
pos = [x for x in res["lists"] if x["min_abs_m"] > 1e-6]
print("lists with identified nonzero mean design effect:", len(pos), [(x["key"], x["m_interval_raw"]) for x in pos])
res["field_minabs_m"] = sorted([x["min_abs_m"] for x in pos])

# 4. simulation: does pooling more studies fix design effects? coverage of RE CI for the true domain mean
rng = np.random.default_rng(7)
for law, gen in {"mean_zero_sd02": lambda k: rng.normal(0, 0.02, k),
                 "deflation_mean_m015_sd01": lambda k: -np.abs(rng.normal(0.015, 0.01, k)),
                 "mixed_70pct0_30pct_m04": lambda k: np.where(rng.random(k) < 0.3, -0.04, 0.0)}.items():
    for K in (10, 30, 100, 300):
        cover, cover_bias_aware = 0, 0
        R = 1000
        for _ in range(R):
            true_S = rng.normal(-0.04, 0.05, K)           # study-level true sensitivity bias, domain mean -0.04
            se_l = rng.uniform(0.04, 0.09, K); se_d = rng.uniform(0.005, 0.02, K)
            m_k = gen(K)                                  # list mean design effect (raw coordinates)
            # list_obs = pi + m + noise  ->  S_obs = S_true - m + noise
            S_obs = true_S - m_k + rng.normal(0, np.sqrt(se_l ** 2 + se_d ** 2))
            mu, se, _, _ = dl(S_obs, se_l ** 2 + se_d ** 2)
            target = -0.04
            cover += (mu - 1.96 * se <= target <= mu + 1.96 * se)
            eta = 0.02
            cover_bias_aware += (mu - eta - 1.96 * se <= target <= mu + eta + 1.96 * se)
        res["sim"].append({"law": law, "K": K, "RE_coverage": cover / R, "eta02_interval_coverage": cover_bias_aware / R})
        print("sim", law, K, cover / R, cover_bias_aware / R)
json.dump(res, open(os.path.join(HERE, "x2_results.json"), "w"), indent=1)
