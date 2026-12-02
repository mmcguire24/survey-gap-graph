"""Batch-4 gap-card pass: new cards, extra leads and rejections for every uncovered lead."""
import json

CARDS = "gapcards/cards.json"
data = json.load(open(CARDS))
unc = json.load(open("gapcards_uncovered.json"))
used = set()


def K(rule, text):
    k = f"{rule}|{text}"
    assert k in unc, k
    used.add(k)
    return k


DBV = "Design-based variance estimation and resampling (bootstrap, jackknife, linearization)"
SP = "Spatial and spatio-temporal random-effects or smoothing models"
ES = "Evidence synthesis across individual and aggregate sources"
HTE = "Heterogeneous effect and policy learning"
BDT = "Bayes decision theory (PPV, error rates)"
REL = "Reliability estimation (alpha, omega, intercoder agreement)"
IV = "Instrumental variables and natural experiments"
CAUSAL = "Causal interpretation"
ARB = "Arbitrary identifying constraint or normalisation"
EXT = "External population totals known exactly"


def card(id, title, result, contribution, anchors, leads, setup, route, verif, lemmas, scope, novelty, kinds, value):
    return dict(id=id, title=title, result=result, contribution=contribution,
                anchors=[dict(paper=p, ref=r) for p, r in anchors], leads=leads, setup=setup,
                proof_route=[dict(technique=t, ref=r) for t, r in route], verification=verif,
                size=dict(open_lemmas=lemmas, scope=scope), novelty=novelty, kinds=kinds, value=value, batch=4)


def S(est, ass, rel=(), tr=()):
    return dict(estimand=est, assumptions=list(ass), relaxes=list(rel), transfers=list(tr))


def V(c, f, d, u, k=0, note=None):
    v = dict(consequence=c, formal_core=f, demonstrable=d, usable_output=u, corrective=k)
    if note:
        v["corrective_note"] = note
    return v


new = [
 card("GC47", "Gamma shape effects measure consistency, not variability",
      "In a Gamma model with log-shape random effects, the coefficient of variation is 1/sqrt(shape) whatever the mean, so a larger quarterback shape effect means less snap-timing variability, and the published leaderboard ranks the most consistent quarterbacks, not the most variable.",
      "correction", [("jrsssa-qnaf185", "Q1"), ("jrsssa-qnaf185", "CL1")], [],
      S("E.prediction", ["A.correct_spec"]),
      [("Gamma moments: variance = mean^2 / shape", "standard"), ("Monotonicity of CV in the shape parameter", "direct")],
      dict(mode="proof", also="check the sign convention against the brms parameterisation in the paper's code", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Gamma moment identities (textbook)"], gap="Math is textbook; only the correction of this paper's leaderboard reading is new"),
      ["refutation"], V(0, 2, 1, 1, 1, "Reverses the interpretation of the QB variability leaderboard")),

 card("GC48", "Monte Carlo error of a posterior chance constraint is O(1/sqrt(M))",
      "Checking a chance constraint with M posterior draws estimates a probability p with standard error sqrt(p(1-p)/M), and by Hoeffding the chance of a wrong safety verdict when the true margin is e is at most exp(-2Me^2), so the error is of order 1/sqrt(M), not the stated 1/M.",
      "correction", [("jrsssa-qnaf122", "Q2"), ("jrsssa-qnaf122", "CL2")],
      [K("G6", "MCMC"), K("G4", "MCMC for Stability / robustness to tuning and priors")],
      S("E.treatment_effect", ["A.correct_spec"]),
      [("Hoeffding inequality for Bernoulli means", "Hoeffding (1963)"), ("MCMC CLT with effective sample size", "Jones (2004)")],
      dict(mode="proof", also="simulation at the paper's draw counts", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Hoeffding 1963", "Jones 2004"], gap="Rate is textbook; only the correction of this paper's claim is new"),
      ["refutation"], V(1, 2, 1, 2, 1, "Corrects the stated O(1/M) Monte Carlo error and gives the draws needed")),

 card("GC49", "Posterior safety guarantees fail where overlap fails",
      "For a covariate profile with no observed units under the baseline or the candidate action, the posterior probability of harm equals its prior probability, so a policy certified safe with posterior probability 1-a can have frequentist violation probability 1 for parameter values the prior down-weights.",
      "new_result", [("jrsssa-qnaf122", "Q1"), ("jrsssa-qnaf122", "L2"), ("jrsssa-qnaf122", "L1")],
      [K("G4", HTE + " for Overlap / positivity"), K("G4", HTE + " for Consistency / posterior concentration")],
      S("E.treatment_effect", ["A.overlap", "A.correct_spec"], ["A.overlap"]),
      [("Posterior of non-identified parameters equals the conditional prior", "Gustafson (2015); Poirier (1998)"),
       ("Constructive counterexample", "direct")],
      dict(mode="proof", also="simulation with a misspecified prior on the empty cells", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Ben-Michael, Imai & Jiang 2022 safe policy learning via extrapolation", "Gustafson 2015"],
                            gap="Explicit frequentist failure of chance-constrained Bayesian certification under no overlap not found"),
      ["impossibility"], V(1, 2, 1, 1, 1, "Qualifies the safety guarantee to profiles with overlap")),

 card("GC50", "Death data identify only IFR x infections",
      "When deaths are the only outcome linked to infections, the likelihood depends on the infection fatality ratio and the infection count only through their product, so the posterior scale of infections is the prior scale of 1/IFR and its posterior spread never falls below the prior spread of log IFR.",
      "new_result", [("jrsssa-qnaf177", "Q1"), ("jrsssa-qnaf177", "L1"), ("jrsssa-qnaf177", "CL3"), ("jrsssa-qnaf130", "Q1"), ("jrsssa-qnaf130", "Q2"), ("jrsssa-qnaf130", "L2")],
      [K("G4", ES + " for Identifiability"), K("G6", ES), K("G5", EXT), K("G4", ES + " for " + EXT),
       K("G1", "Active infections at end of 2021 as reported")],
      S("E.composition", ["A.external_known", "A.correct_spec"], ["A.external_known"]),
      [("Reparameterisation to (IFR*I, IFR) and non-identification", "Rothenberg (1971)"),
       ("Posterior of a non-identified ratio", "Gustafson (2015)")],
      dict(mode="reanalysis_tables", also="recompute the papers' infection totals under alternative IFR priors from their published IFR and death series", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Campbell et al. 2021 IFR synthesis needs seroprevalence", "COVID-19 Forecasting Team 2022 Lancet IFR"],
                            gap="Folk knowledge; a formal statement of the posterior-scale result for death-only epidemic models not found"),
      ["impossibility"], V(2, 2, 2, 1, 1, "Infection totals reported from death-only models are prior-driven; the qnaf177 end-2021 figure is also internally inconsistent (reader note)")),

 card("GC51", "CIC rewards invalid synthetic-data intervals",
      "Under normal synthesis with no bias, the expected confidence interval coverage metric is exactly 0.95 for naive synthetic intervals whose actual coverage of the parameter is 0.83, and 0.994 for intervals with correct 95 percent coverage; its Monte Carlo SE needs about 150 synthetic datasets to tell 0.95 from 0.90.",
      "new_result", [("jssam-smaf006", "Q1"), ("jssam-smaf006", "Q2"), ("jssam-smaf006", "L1"), ("jssam-smaf006", "CL1")],
      [K("G4", DBV + " for Adequate statistical power")],
      S("E.fp_mean", ["A.gaussian"], [], ["EST.variance"]),
      [("Normal convolution: E[CIC] = Phi((zw-b)/tau) - Phi((-zw-b)/tau)", "direct"),
       ("Synthetic-data variance combining", "Reiter (2003)"), ("Binomial power for a proportion", "standard")],
      dict(mode="proof", also="simulation reproduces 0.950/0.834 and 0.994/0.950 (checked 2026-12-01)", needs_new_data=False), 0,
      "short paper", dict(status="open", refs=["Snoke et al. 2018 CIO", "Karr et al. 2006"], gap="No sampling theory for CIC found"),
      ["closed_form", "refutation"], V(1, 2, 1, 2, 1, "CIC's 0.95 benchmark is the wrong target")),

 card("GC52", "Recall and precision bounds from risk-selected audits",
      "When fraud labels exist only for firms audited under a known risk-selection rule, population recall and precision of a detector are partially identified, with sharp worst-case bounds computable from the audited confusion counts and the flag rates among unaudited firms.",
      "new_result", [("jrsssa-qnaf205", "Q1"), ("jrsssa-qnaf205", "L1"), ("jrsssa-qnaf205", "CL1")],
      [K("G4", BDT + " for Categorical codes, flags or judgments classify units correctly")],
      S("E.detector_rates", ["A.ignorable"], ["A.ignorable"], ["EST.partialid"]),
      [("Worst-case bounds with missing outcomes", "Manski (1989)"), ("Selective labels", "Lakkaraju et al. (2017); Rambachan, Coston & Kennedy (2022)")],
      dict(mode="reanalysis_tables", also="apply to the paper's audit tables", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Rambachan, Coston & Kennedy 2022 arXiv 2212.09844", "Lakkaraju et al. 2017"],
                            gap="Bounds exist for selective labels generally; not applied to tax-audit fraud detection with a known selection rule"),
      ["bounds"], V(1, 2, 1, 2, 1, "The 'about half detected' recall is one point in a wide identified set")),

 card("GC54", "Region totals cannot identify within-region relative risks",
      "In Poisson disaggregation of region counts to neighbourhoods, the likelihood depends on neighbourhood relative risks only through each region's expected-count-weighted sum, so every within-region contrast is identified only by the spatial prior, and recovery simulations drawn from that prior cannot test it.",
      "new_result", [("jrsssa-qnaf190", "Q1"), ("jrsssa-qnaf190", "Q2"), ("jrsssa-qnaf190", "L1"), ("jrsssa-qnaf190", "CL1")],
      [K("G4", SP + " for Identifiability"), K("G6", SP), K("G4", SP + " for Stability / robustness to tuning and priors"),
       K("G1", "Model recovers neighbourhood counts with near-nominal coverage")],
      S("E.fp_mean", ["A.correct_spec"], [], ["EST.partialid"]),
      [("Sufficiency of region totals under Poisson aggregation", "direct"), ("Ecological inference bounds", "Duncan & Davis (1953); Wakefield (2004)")],
      dict(mode="proof", also="prior-sensitivity simulation with a misspecified spatial prior", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Wakefield 2004 ecological inference", "Elzayn et al. 2025 monotone EI"],
                            gap="Formal non-identification statement for Bayesian spatial disaggregation and its implication for self-consistent recovery studies not found"),
      ["impossibility"], V(1, 2, 1, 1, 1, "Near-nominal recovery coverage is guaranteed by construction")),

 card("GC56", "Common shocks masquerade as spatial diffusion",
      "If outcomes load heterogeneously on an autocorrelated common shock, the lagged-neighbour (diffusion) coefficient is biased by a term proportional to the shock's autocorrelation times the covariance of unit loadings with neighbour loadings, and additive time effects remove the bias if and only if loadings are equal.",
      "new_result", [("jrsssa-qnaf120", "Q1"), ("jrsssa-qnaf120", "L1"), ("jrsssa-qnaf120", "CL3")],
      [K("G4", SP + " for Causal interpretation"), K("G4", SP + " for Correctly specified regression model"),
       K("G4", "Sensitivity analysis for Causal interpretation"), K("G6", CAUSAL)],
      S("E.treatment_effect", ["A.ignorable", "A.correct_spec"], ["A.ignorable"]),
      [("Omitted-variable algebra under an interactive factor model", "Pesaran (2006); Bai (2009)"),
       ("Spatio-temporal misspecification", "Cook, Hays & Franzese (2023) STADL")],
      dict(mode="proof", also="simulation at the paper's grid and lag structure", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Cook, Hays & Franzese 2023 STADL", "Kuersteiner & Prucha 2020 dynamic spatial panels with common shocks"],
                            gap="Closed-form diffusion bias and the iff condition for time effects in penalized event-diffusion regressions not found"),
      ["closed_form"], V(1, 2, 1, 2, 1, "Qualifies long-range diffusion findings")),

 card("GC59", "Bounded exclusion violations at an eligibility cutoff",
      "If other policies changing at the same age cutoff shift the outcome by at most d, the fuzzy-RD effect of the donated-vaccine source lies in the published Wald estimate plus or minus d divided by the first-stage jump, with union-of-intervals coverage.",
      "new_result", [("poq-nfag003", "Q2"), ("poq-nfag003", "L2"), ("poq-nfag003", "CL1")],
      [K("G3", "Instrument exclusion and monotonicity"), K("G4", IV + " for Nominal interval coverage")],
      S("E.treatment_effect", ["A.exclusion"], ["A.exclusion"], ["EST.partialid"]),
      [("Plausibly exogenous instruments", "Conley, Hansen & Rossi (2012)"), ("Fuzzy RD Wald estimand", "Hahn, Todd & Van der Klaauw (2001)")],
      dict(mode="reanalysis_tables", also="breakdown d at which the aid-support effect loses significance", needs_new_data=False), 0,
      "Survey Practice-length note", dict(status="partly_done", refs=["Conley, Hansen & Rossi 2012"], gap="Application to survey-based RD at policy cutoffs"),
      ["bounds"], V(1, 1, 2, 2, 0)),

 card("GC60", "Regression to the mean in attitude-change panels",
      "With test-retest reliability r, a group whose baseline mean differs from the population mean by D is expected to move by -(1-r)D between waves with no true change, so group differences in change can be partly or wholly regression to the mean and are corrected by subtracting this term.",
      "new_result", [("poq-nfag008", "Q1"), ("poq-nfag008", "L1"), ("poq-nfag008", "CL1")],
      [K("G4", REL + " for Respondents report accurately (no misreporting or response error in answers)"), K("G6", REL)],
      S("E.effect", ["A.truthful_reports", "A.stationary"], ["A.truthful_reports"], ["TEST.reliability"]),
      [("Classical test theory regression to the mean", "Barnett, van der Pols & Dobson (2005)")],
      dict(mode="reanalysis_tables", also="published baseline means plus reliability from the panel's repeated items", needs_new_data=False), 0,
      "Survey Practice-length note", dict(status="partly_done", refs=["Barnett et al. 2005"], gap="Not applied to the published empathy-group change"),
      ["closed_form"], V(1, 2, 2, 2, 1, "May explain the high-empathy change finding")),

 card("GC61", "Bounds on a regression coefficient under misreported citizenship",
      "With non-differential misreporting, the coefficient on a misreported binary regressor equals the observed coefficient divided by PPV + NPV - 1, so a specificity interval for citizenship reports maps into a sharp interval for the citizenship-coverage coefficient without priors on the misreport rates.",
      "new_result", [("jrsssa-qnaf132", "Q2"), ("jrsssa-qnaf132", "L1"), ("jrsssa-qnaf132", "CL2")],
      [K("G1", "Model recovers true parameters")],
      S("E.association", ["A.no_classification_error", "A.truthful_reports"], ["A.truthful_reports"], ["EST.partialid"]),
      [("Misclassified binary regressor", "Aigner (1973); Bollinger (1996)"), ("Monotonicity of PPV and NPV in specificity", "direct")],
      dict(mode="reanalysis_tables", also="interval over published specificity ranges for noncitizen reports", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Bollinger 1996"], gap="Prior-free interval for the citizenship application"),
      ["bounds"], V(1, 2, 1, 2, 1, "Simulation recovery only reflects correctly specified priors")),

 card("GC62", "Population-adjusted effects over unknown covariate correlations",
      "When aggregate studies publish only covariate marginals, the ML-NMR population-adjusted effect ranges over a sharp interval obtained by optimising over all correlation matrices compatible with those marginals under a Gaussian copula.",
      "new_result", [("jrsssa-qnaf169", "Q1"), ("jrsssa-qnaf169", "L1")],
      [K("G4", ES + " for Identifiability")] if False else [],
      S("E.treatment_effect", ["A.external_known", "A.correct_spec"], ["A.external_known"], ["EST.partialid"]),
      [("Optimisation over the elliptope of correlation matrices", "semidefinite programming"), ("ML-NMR integration", "Phillippo et al. (2020)")],
      dict(mode="simulation", also="apply to the published example's marginals", needs_new_data=False), 1,
      "research note", dict(status="open", refs=["Phillippo et al. 2020"], gap="Sensitivity to the assumed correlation is shown informally only"),
      ["bounds"], V(1, 2, 1, 2, 0)),

 card("GC64", "Identifiability of the zero-inflated beta-binomial",
      "An intercept-only zero-inflated beta-binomial on m trials is identified if and only if m >= 3, because the ratios of successive non-zero probabilities give two linear equations in the beta parameters only when m >= 3.",
      "new_result", [("jrsssa-qnaf056", "Q1"), ("jrsssa-qnaf056", "L1")],
      [K("G4", "Asymptotic / saddlepoint approximation for Identifiability")],
      S("E.composition", ["A.correct_spec"]),
      [("Ratio identities of the beta-binomial pmf", "direct")],
      dict(mode="proof", also="numerical check: multiple solutions at m=2, unique at m=3 and 5 (checked 2026-12-01)", needs_new_data=False), 0,
      "lemma", dict(status="partly_done", refs=["identifiability of zero-inflated binomial mixtures"], gap="ZIBB-specific iff not found; covariate case relies on functional form"),
      ["closed_form"], V(0, 2, 0, 1, 0)),
]

extra = {
 "GC33": [K("G4", HTE + " for Valid hypothesis tests and multiplicity control"), K("G4", BDT + " for Valid hypothesis tests and multiplicity control")],
 "GC26": [K("G4", REL + " for Indicator is a valid proxy for the target construct")],
 "GC32": [K("G4", DBV + " for Stability / robustness to tuning and priors")],
}


def R(reason, note, leads):
    return dict(reason=reason, note=note, leads=leads)


rejected = [
 R("solved", "Identifying constraints: APC estimable functions and forecast invariance (Holford 1983; Kuang, Nielsen & Nielsen 2008), factor rotation invariance, and spatial confounding with ICAR effects (Hodges & Reich 2010) are known",
   [K("G3", ARB), K("G4", "Asymptotic / saddlepoint approximation for " + ARB), K("G4", "Latent variable models (IRT, latent class) for " + ARB)]),
 R("solved", "Pseudo-posterior sandwich adjustment (Williams & Savitsky 2021) and post-selection covariate adjustment with diverging p (Freedman 2008; Lin 2013; Lei & Ding 2021)",
   [K("G4", "Weighting for Consistency / posterior concentration"), K("G4", DBV + " for Correctly specified regression model")]),
 R("textbook", "Design effects for repeat units, block bootstrap, Anderson-Rubin intervals and IV consistency are standard calculations",
   [K("G4", DBV + " for Independent observations (no interviewer/cluster effects)"), K("G4", IV + " for Consistency / posterior concentration")]),
 R("not provable", "Validity against ground truth is not a provable property",
   [K("G4", "Hierarchical / multilevel models for Validity against ground truth"), K("G4", "Multiple-testing correction (FWER, FDR) for Validity against ground truth")]),
 R("method-transfer artifact", "Method and property co-occur but no anchor states a provable gap",
   [K("G4", BDT + " for Consistency / posterior concentration")]),
 R("empirical", "Single-study simulation claims; checking them needs the authors' code or new simulation outside a narrow result",
   [K("G1", "ML-NMR matches full-IPD estimates closely"), K("G1", "Parameters and classes are recovered")]),
 R("direction-level", "G8 empty facet cells point at whole areas with no anchoring claim",
   [K("G8", x + " x Computation and approximation") for x in ["Mode and device effects", "Question and instrument design", "Respondent validity",
                                                              "Selection / coverage", "Sensitive questions and disclosure"]]),
]

# GC62 gets the evidence-synthesis-for-identifiability lead too (shared with GC50)
for c in new:
    if c["id"] == "GC62":
        c["leads"] = [f"G4|{ES} for Identifiability"]

ids = {c["id"] for c in data["cards"]}
for c in new:
    assert c["id"] not in ids, c["id"]
    data["cards"].append(c)
for c in data["cards"]:
    if c["id"] in extra:
        c["leads"] += extra[c["id"]]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("new cards", len(new), "| leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
