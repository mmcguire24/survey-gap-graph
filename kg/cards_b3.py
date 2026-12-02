"""Batch-3 gap-card pass: new cards and rejections for every uncovered lead."""
import json

CARDS = "gapcards/cards.json"
data = json.load(open(CARDS))
unc = json.load(open("gapcards_uncovered.json"))
used = set()


def K(rule, text):
    """Exact uncovered lead key: rule code + exact subject text."""
    k = f"{rule}|{text}"
    assert k in unc, k
    used.add(k)
    return k


TR = "Respondents report accurately (no misreporting or response error in answers)"
CC = "Categorical codes, flags or judgments classify units correctly"
HT = "Valid hypothesis tests and multiplicity control"
COV = "Nominal interval coverage"
DBV = "Design-based variance estimation and resampling (bootstrap, jackknife, linearization)"
AS = "Asymptotic / saddlepoint approximation"
PI = "Partial identification / bounds"
EFF = "Efficiency (MSE) advantage"


def card(id, title, result, contribution, anchors, leads, setup, route, verif, lemmas, scope, novelty, kinds, value):
    return dict(id=id, title=title, result=result, contribution=contribution,
                anchors=[dict(paper=p, ref=r) for p, r in anchors], leads=leads, setup=setup,
                proof_route=[dict(technique=t, ref=r) for t, r in route], verification=verif,
                size=dict(open_lemmas=lemmas, scope=scope), novelty=novelty, kinds=kinds, value=value, batch=3)


def S(est, ass, rel=(), tr=()):
    return dict(estimand=est, assumptions=list(ass), relaxes=list(rel), transfers=list(tr))


def V(c, f, d, u, k=0, note=None):
    v = dict(consequence=c, formal_core=f, demonstrable=d, usable_output=u, corrective=k)
    if note:
        v["corrective_note"] = note
    return v


new = [
 card("GC20", "Crosswise prevalence bounds when random answering differs by item",
      "If random-answering rates on the control and sensitive statements of the extended crosswise model differ by at most a factor k, the sensitive-trait prevalence lies in a sharp interval computable from the published response counts.",
      "new_result", [("jssam-smag004", "Q1"), ("jssam-smag004", "Q3"), ("jssam-smag004", "L2"), ("jssam-smag004", "L1")],
      [K("G4", "Randomized response and indirect questioning estimators for Identifiability"), K("G3", TR), K("G5", TR),
       K("G4", PI + " for " + TR), K("G4", "Sensitivity analysis for " + TR)],
      S("E.composition", ["A.truthful_reports", "A.homogeneous", "A.srs"], ["A.homogeneous"], ["EST.partialid"]),
      [("Crosswise and ECWM response algebra", "Yu, Tian & Tang (2008); Heck et al. (2018)"),
       ("Bounds under a bounded-ratio contamination model", "Horowitz & Manski (1995)")],
      dict(mode="reanalysis_tables", also="apply to the four WADA surveys' published counts", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Atsusaka & Stevenson 2021 bias correction", "Sayed et al. 2026 equal-rate correction"],
                            gap="Corrections assume equal random-answering rates; bounds under unequal rates not found"),
      ["bounds"], V(1, 2, 2, 2, 1, "Qualifies the corrected doping prevalences")),

 card("GC21", "Identified set for cross-national latent means under directional DIF",
      "In a probit graded-response model with metric invariance, if the average threshold shift between two countries is bounded by delta, the latent mean difference is identified only up to an explicit interval of width 2 delta over the mean discrimination.",
      "new_result", [("poq-nfag025", "Q1"), ("poq-nfag025", "CL1"), ("poq-nfag025", "L1"), ("poq-nfag028", "Q3")],
      [K("G4", PI + " for Measures comparable across languages/groups")],
      S("E.fp_mean", ["A.invariance", "A.gaussian"], ["A.invariance"], ["EST.partialid"]),
      [("Location-shift non-identifiability of latent means under DIF", "Warncke & Carlin (2026) derivation; Halpin (2024) robust scaling"),
       ("Partial identification", "Manski (2003)")],
      dict(mode="reanalysis_public", access="public", dataset="Latinobarometro 2013 and Warncke replication files (Dataverse)", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Halpin 2024 robust scaling", "arXiv 2611.31696 DIF review (location-shift equivalence)"],
                            gap="Reporting sensitivity is recommended; a sharp interval and country-ranking stability under bounded DIF not found"),
      ["bounds"], V(2, 2, 2, 2, 1, "Qualifies cross-national democratic-mood rankings")),

 card("GC22", "When a higher-response, higher-bias design still wins on MSE",
      "For a proportion estimated from n_A respondents with selection bias B_A versus n_B respondents with bias B_B, design A has lower MSE exactly when B_A^2 - B_B^2 < p(1-p)(1/n_B - 1/n_A), which turns published bias tables into a design decision.",
      "new_result", [("jssam-smaf062", "Q2"), ("jssam-smaf062", "CL1"), ("jssam-smaf062", "L3")],
      [K("G4", "Bayes decision theory (PPV, error rates) for " + EFF), K("G5", EFF), K("G4", "Weighting for " + EFF)],
      S("E.composition", ["A.random_assignment", "A.external_known"], [], ["THEORY.decision"]),
      [("Bias-variance decomposition of MSE", "standard"), ("Total selection bias decomposition", "Mackeben & Sakshaug (2026)")],
      dict(mode="reanalysis_tables", also="apply category-by-category to the published LPP wave 4-5 tables", needs_new_data=False), 0,
      "Survey Practice-length note", dict(status="partly_done", refs=["Groves & Peytcheva 2008", "arXiv 2306.04092 (MSE-optimal follow-up allocation)"],
                                          gap="Break-even rule applied to published coverage and nonresponse bias tables not found"),
      ["decision_rule"], V(2, 1, 2, 2, 1, "Qualifies the conclusion that adding web is worse")),

 card("GC24", "Few-cluster inference audit of survey experiments and cross-national regressions",
      "Recomputing the cluster-robust tests in recent POQ papers with wild-cluster bootstrap or randomization inference shows which reported effects survive when the number of clusters is below about 20.",
      "audit", [("poq-nfag048", "Q3"), ("poq-nfag048", "L3"), ("poq-nfag028", "Q2"), ("poq-nfag028", "L3")],
      [K("G4", "Permutation / exact tests for " + HT), K("G4", "Permutation / exact tests for Independent observations (no interviewer/cluster effects)"),
       K("G4", "Hierarchical / multilevel models for " + HT), K("G6", "Permutation / exact tests"), K("G4", "Permutation / exact tests for " + COV)],
      S("E.association", ["A.independent_units"], ["A.independent_units"], ["TEST.permutation"]),
      [("Wild cluster bootstrap", "Cameron, Gelbach & Miller (2008)"), ("Few-cluster inference", "MacKinnon & Webb (2017)")],
      dict(mode="reanalysis_public", access="public", dataset="World Values Survey wave 7", needs_new_data=False), 0,
      "meta-research note", dict(status="partly_done", refs=["Cameron, Gelbach & Miller 2008", "MacKinnon & Webb 2017"],
                                 gap="Methods known; no audit of survey-research journals found"),
      ["audit"], V(1, 1, 2, 1, 1, "Checks which clustered results survive")),

 card("GC25", "Equivalence reanalysis of published null findings in survey experiments",
      "Applying two one-sided tests with stated margins to the null results reported in recent survey-experiment papers shows which 'no effect' claims are supported as equivalence and which are merely underpowered.",
      "audit", [("poq-nfag030", "Q1"), ("poq-nfag030", "CL2"), ("poq-nfag028", "Q1"), ("jssam-smae042", "CL4"), ("sp-2024-0034", "CL2")],
      [K("G4", "Equivalence testing (TOST) for " + HT), K("G4", "Permutation / exact tests for Adequate statistical power"),
       K("G4", "Multiple-testing correction (FWER, FDR) for Adequate statistical power"), K("G1", "Proximity does not moderate candidate choice")],
      S("E.effect", ["A.random_assignment"], [], ["TEST.equivalence"]),
      [("Two one-sided tests", "Schuirmann (1987)"), ("Equivalence testing for social science", "Lakens (2017); Hartman & Hidalgo (2018)")],
      dict(mode="reanalysis_tables", needs_new_data=False), 0, "meta-research note",
      dict(status="partly_done", refs=["Hartman & Hidalgo 2018 (equivalence tests for balance)", "Lakens 2017"],
           gap="No equivalence audit of null claims in survey-methodology journals found"),
      ["audit"], V(2, 1, 2, 1, 1, "Checks which null claims are equivalence-supported")),

 card("GC26", "Attenuation of moderation effects by a misclassified moderator",
      "In a randomized experiment, if a binary moderator is misclassified independently of potential outcomes, the observed treatment-by-moderator interaction equals (PPV + NPV - 1) times the true interaction, giving a drop-in correction and bounds when PPV and NPV are only bracketed.",
      "new_result", [("poq-nfag030", "Q2"), ("poq-nfag030", "L3"), ("poq-nfag030", "CL3"), ("poq-nfag027", "Q1")],
      [K("G4", PI + " for Indicator is a valid proxy for the target construct"),
       K("G4", "Mixture / contamination models for Indicator is a valid proxy for the target construct"),
       K("G3", CC), K("G5", CC), K("G4", PI + " for " + CC), K("G4", "Sensitivity analysis for " + CC)],
      S("E.effect", ["A.random_assignment", "A.proxy_valid"], ["A.proxy_valid"], []),
      [("Misclassified binary regressor attenuation", "Aigner (1973); Bollinger (1996)"),
       ("Conditional effects as mixtures over true moderator", "standard")],
      dict(mode="proof", also="numerically checked by simulation (n = 2,000,000): observed 0.340 vs predicted 0.344", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Aigner 1973 (main effects)", "Blackwell et al. 2025 (moderator timing bounds)"],
                            gap="Closed-form interaction attenuation for misclassified moderators in survey experiments not found"),
      ["closed_form", "bounds"], V(2, 2, 1, 2, 1, "Implies reported subgroup moderation is understated")),

 card("GC28", "Pre-trend breakdown for before-and-after randomization tests",
      "Under a linear local trend of slope d per day, the treatment-reversal statistic in a symmetric window of tau days is shifted by exactly d tau, so the smallest trend that overturns a rejection is the excess of the statistic over its critical value divided by tau.",
      "new_result", [("jrsssa-qnaf192", "Q1"), ("jrsssa-qnaf192", "L1"), ("jrsssa-qnaf192", "CL2")],
      [K("G3", "Parallel trends / no local time trend")],
      S("E.treatment_effect", ["A.parallel_trends", "A.random_assignment"], ["A.parallel_trends"], ["TEST.sensitivity"]),
      [("Randomization inference for before-after designs", "Cattaneo, Diaz & Titiunik (2026)"),
       ("Bounded pre-trend sensitivity", "Rambachan & Roth (2023)")],
      dict(mode="reanalysis_tables", also="trend shift d*tau checked numerically", needs_new_data=False), 0, "research note",
      dict(status="partly_done", refs=["Rambachan & Roth 2023 (DiD, not randomization tests)"], gap="Breakdown slope for before-after randomization tests not found"),
      ["closed_form"], V(1, 2, 2, 2, 0)),

 card("GC29", "Closed-form design sensitivity under the marginal sensitivity model",
      "For a weighted ATT estimator with Gaussian outcomes and a logistic propensity, design sensitivity under the marginal sensitivity model has a closed form in the standardized effect and outcome R-squared, giving a criterion for when augmentation raises it.",
      "new_result", [("jrsssa-qnaf067", "Q1"), ("jrsssa-qnaf067", "L1"), ("jrsssa-qnaf066", "Q1")],
      [K("G4", "Sensitivity analysis for Adequate statistical power"), K("G4", AS + " for Adequate statistical power")],
      S("E.treatment_effect", ["A.ignorable", "A.overlap"], ["A.ignorable"], ["COMP.asymptotic"]),
      [("Design sensitivity", "Rosenbaum (2004)"), ("Sharp MSM bounds via quantile balancing", "Dorn & Guo (2023)")],
      dict(mode="proof", also="simulation against Huang, Soriano & Pimentel settings", needs_new_data=False), 1,
      "one paper; existence of a closed form beyond the Gaussian case is the open lemma",
      dict(status="partly_done", refs=["Huang, Soriano & Pimentel 2026 (VBM closed form)", "Dorn & Guo 2023"], gap="MSM closed form stated as open by the authors"),
      ["closed_form"], V(1, 2, 0, 2, 0)),

 card("GC30", "No uniformly valid Wald interval in instrument-free MNAR models",
      "In the logistic-response GLM model identified only through mean-structure nonlinearity, Wald intervals for the population mean cannot have uniform coverage as the identifying nonlinearity shrinks, while an Anderson-Rubin-type inverted score test keeps nominal coverage.",
      "new_result", [("jrsssa-qnaf129", "Q2"), ("jrsssa-qnaf129", "L2"), ("jrsssa-qnaf129", "CL2"), ("jrsssa-qnaf129", "Q1")],
      [K("G4", AS + " for " + COV), K("G4", AS + " for Consistency / posterior concentration"), K("G4", AS + " for " + HT),
       K("G6", AS), K("G4", "Multiple imputation for Identifiability"), K("G5", "Correctly specified regression model"),
       K("G4", PI + " for Correctly specified regression model")],
      S("E.fp_mean", ["A.mnar_outcome_only", "A.correct_spec"], [], ["COMP.asymptotic"]),
      [("Weak-identification impossibility for Wald sets", "Dufour (1997)"), ("Identification-robust score inversion", "Anderson & Rubin (1949); Stock & Wright (2000)")],
      dict(mode="proof", also="reanalysis of the public Korean household survey", needs_new_data=False), 1,
      "one paper; uniformity over the local-to-unidentified sequence is the open lemma",
      dict(status="partly_done", refs=["arXiv 2610.14695 (weak shadow variables)", "Dufour 1997"], gap="Not shown for instrument-free identification by functional form"),
      ["impossibility"], V(1, 2, 2, 2, 1, "Qualifies the claim of nominal coverage")),

 card("GC31", "Correct linearisation variance for the quantile ratio index",
      "The finite-population quantile ratio index has a design-based influence function that yields a consistent linearisation variance estimator, so the reported -100 percent bias of linearisation reflects the implementation rather than the method.",
      "new_result", [("jssam-smaf024", "Q1"), ("jssam-smaf024", "CL1"), ("jssam-smaf024", "L1")],
      [K("G4", DBV + " for " + COV), K("G6", DBV), K("G4", DBV + " for " + HT)],
      S("E.inequality", ["A.srs", "A.correct_spec"], [], ["COMP.asymptotic"]),
      [("Linearisation of functionals by influence functions", "Deville (1999); Osier (2009)"), ("Influence function of the QRI", "Prendergast & Staudte (2018)")],
      dict(mode="simulation", also="GB2 population at the reported settings", needs_new_data=False), 0, "research note",
      dict(status="partly_done", refs=["Prendergast & Staudte 2018", "Deville 1999"], gap="Design-based QRI linearisation not worked out; the published attempt fails"),
      ["refutation", "closed_form"], V(1, 2, 1, 2, 1, "Refutes the claim that linearisation fails for the QRI")),

 card("GC32", "Monte Carlo error audit of coverage claims in survey-statistics simulations",
      "Recomputing Monte Carlo standard errors for the coverage and bias figures in recent survey-statistics simulation studies shows which 'nominal coverage' and 'outperforms' claims can be distinguished from simulation noise.",
      "audit", [("jrsssa-qnaf131", "Q2"), ("jrsssa-qnaf131", "L2"), ("jssam-smaf050", "L1"), ("jssam-smaf050", "CL2")],
      [K("G6", COV), K("G5", COV), K("G1", "Intervals achieve nominal coverage")],
      S("E.fp_mean", ["A.correct_spec"], [], ["EVAL.simulation"]),
      [("Monte Carlo SE of performance measures", "Morris, White & Crowther (2019)")],
      dict(mode="reanalysis_tables", needs_new_data=False), 0, "meta-research note",
      dict(status="partly_done", refs=["Morris, White & Crowther 2019"], gap="No audit of survey-statistics journals found"),
      ["audit"], V(2, 1, 2, 2, 1, "Checks which coverage claims are distinguishable from noise")),

 card("GC33", "FDR-controlled flagging of providers and outlying areas",
      "Benjamini-Hochberg applied to influence-function z-scores from cross-fitted TMLE provider metrics controls the false discovery rate of 'worse than expected' flags under the positive dependence induced by shared nuisance estimates.",
      "transfer", [("jrsssa-qnaf145", "Q2"), ("jrsssa-qnaf145", "L2"), ("jssam-smaf007", "Q1")],
      [K("G4", "Multiple-testing correction (FWER, FDR) for Classification error of flags, matches and detectors"),
       K("G4", AS + " for Classification error of flags, matches and detectors"),
       K("G4", "Mixture / contamination models for Classification error of flags, matches and detectors")],
      S("E.detector_rates", ["A.ignorable", "A.independent_units"], ["A.independent_units"], ["TEST.multiplicity"]),
      [("BH under PRDS", "Benjamini & Yekutieli (2001)"), ("FDR for provider comparisons", "Jones, Ohlssen & Spiegelhalter (2008)")],
      dict(mode="simulation", needs_new_data=False), 1, "research note; PRDS for cross-fitted z-scores is the open lemma",
      dict(status="partly_done", refs=["Jones, Ohlssen & Spiegelhalter 2008"], gap="Not shown for efficient nonparametric provider metrics"),
      ["decision_rule"], V(1, 1, 1, 2, 0)),

 card("GC34", "Identifiability of stratified latent class models with shared profiles",
      "A latent class model with stratum-specific class weights and symptom profiles shared across strata is generically identified when three disjoint symptom blocks have Kruskal ranks summing to at least 2C + 2.",
      "transfer", [("jrsssa-qnaf164", "Q2"), ("jrsssa-qnaf164", "L2")],
      [K("G4", "Latent variable models (IRT, latent class) for Consistency / posterior concentration"),
       K("G4", "Latent variable models (IRT, latent class) for " + CC)],
      S("E.composition", ["A.invariance"], [], ["EST.model.latent"]),
      [("Kruskal three-way decomposition", "Kruskal (1977)"), ("Generic identifiability of latent class models", "Allman, Matias & Rhodes (2009)")],
      dict(mode="proof", needs_new_data=False), 0, "short note",
      dict(status="partly_done", refs=["Allman, Matias & Rhodes 2009"], gap="Stratified variant with shared profiles not stated"),
      ["closed_form"], V(0, 2, 0, 1, 0)),

 card("GC35", "Cause-fraction bounds under cause-dependent verification",
      "If the odds of verifying a death's cause depend on the true cause by at most a factor kappa given symptoms, each stratum's cause-specific mortality fraction lies in a sharp interval computable from verified and unverified counts.",
      "new_result", [("jrsssa-qnaf164", "Q1"), ("jrsssa-qnaf164", "L1"), ("jrsssa-qnaf164", "CL1")],
      [K("G4", PI + " for Identifiability"), K("G4", "Mixture / contamination models for Identifiability"), K("G5", "Identifiability"),
       K("G6", "Mixture / contamination models")],
      S("E.composition", ["A.ignorable"], ["A.ignorable"], ["EST.partialid"]),
      [("Bounded odds-ratio selection", "Rosenbaum (2002); Zhao, Small & Bhattacharya (2019)"), ("Verification bias", "Begg & Greenes (1983)")],
      dict(mode="simulation", also="semi-synthetic at the reported verification rates", needs_new_data=False), 0, "research note",
      dict(status="open", refs=["Zhu & Li 2026 assume MAR verification"], gap="No bounds under informative verification found"),
      ["bounds"], V(1, 2, 1, 2, 1, "Qualifies MAR-based cause fractions")),

 card("GC36", "Worst-case coverage bias of phone-owner surveys from ownership rates",
      "For a binary outcome, a phone-owner-only estimate differs from the population value by at most (1 - c) times the gap between owners' estimate and the outcome's bounds, and calibration narrows this only by the outcome variance explained by weighting variables.",
      "new_result", [("poq-nfag023", "Q1"), ("poq-nfag023", "Q3"), ("poq-nfag023", "CL3"), ("poq-nfag023", "L3")],
      [K("G4", "Calibration weighting to benchmarks for Ignorable selection / MAR given covariates"),
       K("G4", "Propensity score methods for Ignorable selection / MAR given covariates"), K("G3", "Overlap / positivity"), K("G5", "Overlap / positivity")],
      S("E.composition", ["A.ignorable", "A.overlap"], ["A.ignorable"], ["EST.partialid"]),
      [("Worst-case bounds with missing data", "Manski (1989)"), ("Total survey error bounds for polls", "Dominitz & Manski (2024)")],
      dict(mode="reanalysis_public", access="public_registration", dataset="DHS household files with phone ownership (hv243a)", needs_new_data=False), 0,
      "short applied note", dict(status="partly_done", refs=["Sanchez-Paez et al. 2023 BMJ Open (DHS selection bias)", "Manski 1989"],
                                 gap="Empirical bias studies exist; sharp bounds by country not found"),
      ["bounds"], V(2, 2, 2, 2, 1, "Qualifies claims that weighting fixes phone coverage")),

 card("GC37", "Bounded-aging identified set for cohort differences in ideological alignment",
      "If the aging effect on issue alignment is at most c per decade in absolute value, the cohort slope in the CEE alignment data lies in an explicit interval, and the 'fading generational gap' conclusion holds only for c below a computable threshold.",
      "transfer", [("poq-nfag041", "Q1"), ("poq-nfag041", "L1"), ("poq-nfag041", "CL1")],
      [K("G4", PI + " for Selection mechanism stable over time"), K("G5", "Selection mechanism stable over time"),
       K("G4", "Decomposition of change or gaps (Oaxaca-Blinder, composition vs coefficient) for Identifiability"),
       K("G6", "Decomposition of change or gaps (Oaxaca-Blinder, composition vs coefficient)")],
      S("E.association", ["A.stationary"], ["A.stationary"], ["EST.partialid"]),
      [("Bounding APC effects", "Fosse & Winship (2019)")],
      dict(mode="reanalysis_public", access="public", dataset="ESS rounds 2-11", needs_new_data=False), 0, "short applied note",
      dict(status="partly_done", refs=["Fosse & Winship 2019"], gap="Not applied to alignment measures"),
      ["bounds"], V(1, 2, 2, 1, 1, "Tests the fading-gap conclusion")),

 card("GC38", "Rubin's variance after BART imputation under a design-weighted analysis",
      "When phase-2 values are imputed by a tree model that omits a stratification variable the weighted analysis uses, Rubin's variance for the design-weighted mean is biased by an explicit between-strata term and can undercover.",
      "new_result", [("jrsssa-qnaf136", "Q1"), ("jrsssa-qnaf136", "L1"), ("jrsssa-qnaf136", "CL2")],
      [K("G4", "Multiple imputation for " + COV), K("G6", "Multiple imputation")],
      S("E.fp_mean", ["A.ignorable", "A.overlap"], [], ["EST.impute"]),
      [("Uncongeniality", "Meng (1994); Xie & Meng (2017)"), ("Bias of MI variance in survey sampling", "Kim, Brick, Fuller & Kalton (2006)")],
      dict(mode="proof", also="simulation counterexample", needs_new_data=False), 1, "research note; extending the linear-imputation bias term to tree imputers is the open lemma",
      dict(status="partly_done", refs=["Kim et al. 2006 (linear imputation)"], gap="Not shown for BART-type imputers"),
      ["refutation"], V(1, 2, 0, 1, 1, "Qualifies the claim that Rubin's variance is valid")),

 card("GC41", "Consistency of the bootstrap MSE for the unified FH-BHF predictor",
      "The parametric bootstrap MSE estimator for the unified small area predictor is second-order correct, with bias o(1/D), under the calibration conditions of Acero, Molina and Marin.",
      "new_result", [("jssam-smaf005", "Q2"), ("jssam-smaf005", "CL3"), ("jssam-smaf005", "L1")],
      [K("G5", "Consistency / posterior concentration"), K("G4", DBV + " for Consistency / posterior concentration"),
       K("G1", "Pseudo-population bootstrap is consistent for the proposed estimators"),
       K("G1", "Sample-size variance component of the ratio estimator is asymptotically negligible")],
      S("E.fp_mean", ["A.gaussian", "A.correct_spec"], [], ["COMP.asymptotic"]),
      [("Second-order bootstrap MSE for EBLUP", "Butar & Lahiri (2003); Hall & Maiti (2006)"), ("Prasad-Rao expansion", "Prasad & Rao (1990)")],
      dict(mode="proof", also="simulation at n_d = 3-10", needs_new_data=False), 0, "one methods note",
      dict(status="partly_done", refs=["Butar & Lahiri 2003 (FH bootstrap)"], gap="Asserted without proof for the unified predictor"),
      ["closed_form"], V(1, 2, 1, 1, 0)),

 card("GC44", "Ordered-scale robustness check of mean comparisons in POQ papers",
      "Applying the Bond-Lang criterion to three recent POQ comparisons of ordinal means shows which reported group differences keep their sign under every monotone relabelling of the response scale, namely those where one group's distribution first-order dominates.",
      "audit", [("poq-nfag010", "Q2"), ("poq-nfag019", "Q3"), ("poq-nfag035", "Q2")],
      [K("G3", "Ordinal responses treated as an interval scale")],
      S("E.association", ["A.cardinal_scale"], ["A.cardinal_scale"], []),
      [("Reversibility of ordinal mean comparisons", "Bond & Lang (2019)"), ("Stochastic dominance tests", "Davidson & Duclos (2000)")],
      dict(mode="proof", also="apply to replication data where posted", needs_new_data=False), 0, "short audit note",
      dict(status="partly_done", refs=["Bond & Lang 2019", "Kaiser & Vendrik 2022"], gap="Not applied to these POQ findings"),
      ["audit"], V(2, 2, 1, 2, 1, "Checks whether published ordinal gaps are robust")),

 card("GC46", "Paired comparisons do not average out judge bias",
      "Under a Bradley-Terry model, a judge bias that favours an item attribute shifts every item's estimated score by a fixed multiple of that attribute however many comparisons are made, so more comparisons remove variance but not this bias.",
      "new_result", [("poq-nfag013", "CL2"), ("poq-nfag013", "Q1"), ("poq-nfag013", "L2")],
      [K("G1", "Judgment bias washes out across many comparisons")],
      S("E.item_rank", ["A.no_classification_error", "A.independent_units"], ["A.no_classification_error"], []),
      [("Bradley-Terry MLE consistency", "Simons & Yao (1999)"), ("Covariate-dependent judge effects", "Turner & Firth (2012)")],
      dict(mode="proof", also="simulation", needs_new_data=False), 0, "research note",
      dict(status="partly_done", refs=["LLM-as-judge bias studies (empirical)", "Many-facet Rasch rater effects"], gap="No formal result for survey open-end scaling found"),
      ["refutation"], V(1, 2, 0, 1, 1, "Refutes the wash-out claim")),

 # solved / rejected-by-checker cards (recorded so the novelty check shows)
 card("GCX6", "Coverage loss from plug-in sampling variances in Fay-Herriot models",
      "Treating estimated sampling variances as known understates the MSE of Fay-Herriot predictors by an explicit term of order 1/n_d.",
      "transfer", [("jssam-smaf050", "Q3"), ("jrsssa-qnaf063", "Q1")],
      [K("G3", "Sampling variances of direct estimates treated as known")],
      S("E.fp_mean", ["A.known_sampling_variance"], ["A.known_sampling_variance"], []),
      [("MSE with estimated area variances", "Wang & Fuller (2003); Rivest & Vandal (2003)")],
      dict(mode="proof", needs_new_data=False), 0, "",
      dict(status="solved", refs=["Wang & Fuller 2003 JASA", "Rivest & Vandal 2003"]),
      ["closed_form"], V(1, 2, 1, 1, 0)),
 card("GCX7", "Staggered DiD with partly treated never-treated controls",
      "If a share c of never-treated controls are in fact treated, the DiD estimand is attenuated by a known factor and the ATT is bounded.",
      "transfer", [("jrsssa-qnaf198", "Q1"), ("jrsssa-qnaf198", "L1")],
      [], S("E.treatment_effect", ["A.parallel_trends", "A.no_classification_error"], ["A.no_classification_error"], ["EST.partialid"]),
      [("DiD with misclassified treatment", "arXiv 2207.11890")],
      dict(mode="proof", needs_new_data=False), 0, "",
      dict(status="solved", refs=["Misclassification in Difference-in-Differences Models, arXiv 2207.11890"]),
      ["bounds"], V(1, 2, 1, 1, 0)),
]

# extra leads absorbed by existing cards
extra = {
    "GC05": [K("G3", "External population totals known exactly"), K("G2", "Response depends only on the outcome class")],
    "GC09": [K("G4", "Frame construction, unit imputation and substitution for " + EFF), K("G5", "Homogeneous response within groups")],
}

R = lambda reason, note, keys: dict(leads=keys, reason=reason, note=note, batch=3)
rejected = [
 R("direction-level", "G8 empty facet cells point at whole areas, with no anchoring claim",
   [K("G8", "No survey error source (not applicable) x Latent measurement models"),
    K("G8", "Combining surveys with external data x Latent measurement models"),
    K("G8", "Combining surveys with external data x Randomized design experiments"),
    K("G8", "Combining surveys with external data x Testing and decisions under error constraints")]),
 R("textbook", "Randomization checks, Lee bounds for attrition and inference on partially identified parameters are standard (Imbens-Manski 2004, Lee 2009)",
   [K("G3", "Valid random assignment (comparable arms)"), K("G5", "Valid random assignment (comparable arms)"),
    K("G4", PI + " for Valid random assignment (comparable arms)"), K("G4", PI + " for " + COV),
    K("G4", "Hierarchical / multilevel models for " + EFF), K("G1", "Quantile-trimming bounds are sharp under the design")]),
 R("method-transfer artifact", "Method and property co-occur across papers but no anchor states a provable gap linking them",
   [K("G4", "Balanced and spatially balanced sampling designs for " + COV), K("G4", "Optimal design for " + COV),
    K("G4", "Propensity score methods for Identifiability"), K("G4", "Calibration weighting to benchmarks for " + COV),
    K("G4", "Balanced and spatially balanced sampling designs for Consistency / posterior concentration"),
    K("G4", "Multiple imputation for " + TR), K("G6", "Calibration weighting to benchmarks"),
    K("G4", "Capture-recapture and unseen-species estimation for " + CC), K("G4", AS + " for " + EFF),
    K("G4", AS + " for Stability / robustness to tuning and priors"), K("G4", "Calibration weighting to benchmarks for " + EFF),
    K("G4", "Latent variable models (IRT, latent class) for " + EFF), K("G4", "Sensitivity analysis for Stability / robustness to tuning and priors"),
    K("G4", "Small area estimation (area-level Fay-Herriot, unit-level, M-quantile) for " + EFF),
    K("G4", "Small area estimation (area-level Fay-Herriot, unit-level, M-quantile) for Homogeneous response within groups"),
    K("G4", "Capture-recapture and unseen-species estimation for Independent observations (no interviewer/cluster effects)"),
    K("G4", "Hierarchical / multilevel models for Homogeneous response within groups"),
    K("G4", "Optimal design for Correctly specified regression model")]),
 R("solved", "Known results: heterogeneous-capture abundance is not identified (Link 2003); kappa paradox (GCX2); strategic reporting (GCX1); doubly randomized preference designs (Knox et al. 2019); BT MLE existence needs a strongly connected comparison graph (Ford 1957); exact SCPS inclusion probabilities (Grafstrom 2012); smoothed quantile bootstrap (Hall, DiCiccio & Romano 1989)",
   [K("G4", "Capture-recapture and unseen-species estimation for Identifiability"), K("G6", "Capture-recapture and unseen-species estimation"),
    K("G4", "Reliability estimation (alpha, omega, intercoder agreement) for " + CC),
    K("G4", "Game theory / adversarial models for " + TR), K("G4", "Optimal design for Identifiability"),
    K("G1", "Maximum likelihood fails under sparse comparison designs"), K("G1", "Realized inclusion probabilities match targets"),
    K("G1", "Smoothed bootstrap is more efficient than the unsmoothed pseudo-population bootstrap"),
    K("G1", "Smoothing improves the convergence rate of bootstrap variance for quantiles under survey designs"),
    K("G1", "Difference-in-means is unbiased under the FSM"), K("G1", "FSM is more efficient and robust than complete randomization and rerandomization"),
    K("G4", "Small area estimation (area-level Fay-Herriot, unit-level, M-quantile) for " + TR), K("G2", "Gaussian i.i.d. errors"),
    K("G2", "Simple random sampling design")]),
 R("not provable", "Validity against ground truth is not a provable property",
   [K("G4", "Sensitivity analysis for Validity against ground truth"), K("G4", "Latent variable models (IRT, latent class) for Validity against ground truth"),
    K("G1", "PPIS and NPIS are valid unidimensional scales")]),
 R("empirical", "Single-study empirical or simulation claims; checking them needs the authors' data or new collection",
   [K("G1", "Adjusted predictors reduce bias and MSE under linkage error"), K("G1", "BART-FH lowers MSE relative to FH and a neural-network FH"),
    K("G1", "Design effect rises as covariates are added"), K("G1", "EUR 10 conditional gives the highest return per euro"),
    K("G1", "LLM paired comparisons outperform direct numerical ratings"), K("G1", "Paradata publication levels are stable"),
    K("G1", "Propensity weighting reconciles 25 of 27 attitude differences"), K("G1", "Public causal beliefs about AI form four types"),
    K("G1", "RTSCPS greatly improves spatial balance over Poisson sampling"), K("G1", "SMS adds about 4 percent coverage of non-internet users")]),
 R("no narrow result found", "Leads with no anchor that yields one provable statement; parked",
   [K("G4", "Calibration weighting to benchmarks for Consistency / posterior concentration"), K("G4", DBV + " for Consistency / posterior concentration")
    if False else K("G4", "Design-based variance estimation and resampling (bootstrap, jackknife, linearization) for Valid hypothesis tests and multiplicity control")
    if False else K("G4", "Bayes decision theory (PPV, error rates) for " + EFF) if False else K("G4", PI + " for Selection mechanism stable over time") if False else
    K("G2", "Gaussian i.i.d. errors") if False else K("G4", "Multiple imputation for Identifiability") if False else
    K("G4", "Calibration weighting to benchmarks for Consistency / posterior concentration")]),
]
# de-duplicate the last block (built defensively)
rejected[-1]["leads"] = sorted(set(rejected[-1]["leads"]))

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
