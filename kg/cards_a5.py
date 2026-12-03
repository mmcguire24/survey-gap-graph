"""Batch-A5 gap-card pass (25 papers read in full by the paper-reader subagent): new cards and
rejections for every lead left uncovered after ingest. Formulas checked numerically (see commit note)."""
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


def card(id, title, result, contribution, anchors, leads, setup, route, verif, lemmas, scope, novelty, kinds, value):
    return dict(id=id, title=title, result=result, contribution=contribution,
                anchors=[dict(paper=p, ref=r) for p, r in anchors], leads=leads, setup=setup,
                proof_route=[dict(technique=t, ref=r) for t, r in route], verification=verif,
                size=dict(open_lemmas=lemmas, scope=scope), novelty=novelty, kinds=kinds, value=value, batch=5)


def S(est, ass, rel=(), tr=()):
    return dict(estimand=est, assumptions=list(ass), relaxes=list(rel), transfers=list(tr))


def V(c, f, d, u, k=0, note=None):
    v = dict(consequence=c, formal_core=f, demonstrable=d, usable_output=u, corrective=k)
    if note:
        v["corrective_note"] = note
    return v


def R(reason, note, leads):
    return dict(reason=reason, note=note, leads=leads)


ORD = "Ordinal responses treated as an interval scale"
CARRY = "No carryover or learning between repeated measurements"
PROXY = "Indicator is a valid proxy for the target construct"
VALID = "Validity against ground truth"
GAUSS = "Gaussian i.i.d. errors"
ONE = "Item sum measures one construct"
REP = "Internal consistency and reproducibility of reported results"
SPAT = "Spatial and spatio-temporal random-effects or smoothing models"
DECOMP = "Decomposition of change or gaps (Oaxaca-Blinder, composition vs coefficient)"
HTE = "Heterogeneous effect and policy learning"

new = [
 card("GC65", "Exact-balance weights exist iff the target profile lies in the practice's convex hull",
      "Non-negative weights summing to one that match a practice's case mix to target profile x* within tolerance d in every standardized covariate exist if and only if x* lies within sup-norm distance d of the convex hull of that practice's covariates; otherwise the LP dual names the covariate direction requiring extrapolation.",
      "new_result", [("jrsssa-qnaf027", "CL3"), ("jrsssa-qnaf027", "Q4")],
      [K("G1", "SBW feasibility reveals practices where adjustment requires extrapolation beyond the data"),
       K("G4", "Calibration weighting to benchmarks for Overlap / positivity")],
      S("E.fp_mean", ["A.overlap"]),
      [("LP feasibility and duality (Farkas lemma)", "standard"), ("Stable balancing weights", "Zubizarreta (2015)")],
      dict(mode="proof", also="simulation at the case-study practice sizes; checked numerically on 200 random designs", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Zubizarreta 2015 stable balancing weights", "Keele et al. 2023 hospital risk standardization via approximate balancing weights"],
                            gap="Convex-hull geometry is textbook; the dual certificate as a per-practice extrapolation diagnostic for targeted quality measurement is new"),
      ["decision_rule"], V(1, 2, 1, 2, 0)),

 card("GC66", "Heat excess-mortality rates load baseline mortality onto effect modifiers",
      "Since ERH equals the attributable fraction times the crude mortality rate, a modifier's coefficient in a log-scale second-stage model for ERH is exactly its coefficient for log AFH plus its coefficient for log crude mortality, so baseline-mortality modifiers such as the share aged over 85 appear as heat-vulnerability modifiers even when relative risks are constant.",
      "correction", [("jrsssa-qnaf208", "Q3"), ("jrsssa-qnaf208", "L3"), ("jrsssa-qnaf208", "CL2")],
      [K("G4", "Hierarchical / multilevel models for " + PROXY), K("G4", DECOMP + " for " + PROXY)],
      S("E.association", ["A.proxy_valid"], ["A.proxy_valid"]),
      [("Definitional identity ERH = AFH x Y/P", "paper's Section 3.3"), ("Linearity of least squares in the outcome", "standard")],
      dict(mode="simulation", also="decompose the paper's age-over-85 coefficient using municipality death counts and populations; identity checked numerically", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Gasparrini & Leone 2014 attributable risk from DLNMs"],
                                   gap="Identity is elementary; its consequence for second-stage effect-modifier regressions on ERH is not stated in the heat-mortality literature found"),
      ["refutation"], V(2, 1, 1, 2, 1, "Qualifies the claim that age over 85 drives spatial heat vulnerability")),

 card("GC67", "Extremity as distance from an arbitrary origin mixes direction with extremity",
      "If an outcome is linear in ideology with slope b and ideology is symmetric about its mean mu, the slope of the outcome on extremity |theta - c| has the sign of b(mu - c), so extremity measured from a scale midpoint and from mean-centred IRT scores can show opposite signs with no true extremity effect.",
      "correction", [("poq-nfag049", "Q4"), ("poq-nfag049", "L5"), ("poq-nfag049", "CL4")],
      [K("G5", "Arbitrary identifying constraint or normalisation")],
      S("E.association", ["A.identifying_constraint", "A.correct_spec"]),
      [("Covariance of theta with a folded variable", "direct"), ("IRT location indeterminacy", "standard (Lord 1980)")],
      dict(mode="reanalysis_public", access="public", also="refit with ideology direction controlled on the replication data; sign behaviour checked by simulation", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Folded-scale extremity measures in public opinion research"],
                                   gap="General point about folding is known informally; the sign rule and its application to common vs country-specific measures are not found"),
      ["refutation"], V(1, 2, 2, 1, 1, "The reported sign reversal of the extremity association can be an artifact of the reference point")),

 card("GC68", "Ordinal treatment effects are scale-free only under first-order stochastic dominance",
      "The sign of a difference in mean ordinal responses between two experimental arms is the same under every increasing relabelling of the categories if and only if one arm's response distribution first-order stochastically dominates the other's; otherwise a monotone rescaling reverses it, so effects on ordinal items reported as linear scores need a dominance check.",
      "correction", [("poq-nfag012", "Q5"), ("poq-nfag012", "L4"), ("poq-nfaf045", "L1"), ("poq-nfaf044", "L1")],
      [K("G5", ORD), K("G4", "Sensitivity analysis for " + ORD), K("G4", "Mixture / contamination models for " + ORD)],
      S("E.effect", ["A.cardinal_scale", "A.random_assignment"], ["A.cardinal_scale"]),
      [("Abel summation of mean differences over category thresholds", "Bond & Lang (2019)"), ("Stochastic dominance tests", "Davidson & Duclos (2000)")],
      dict(mode="reanalysis_public", access="public", also="apply the dominance test to the published arm distributions; reversal checked numerically", needs_new_data=False), 0,
      "audit note", dict(status="partly_done", refs=["Bond & Lang 2019 The sad truth about happiness scales", "Liddell & Kruschke 2018"],
                         gap="General result is known; an audit of ordinal survey-experiment effects in POQ is not found"),
      ["audit"], V(2, 2, 2, 2, 0)),

 card("GC69", "With independently randomized tasks, carryover changes the AMCE estimand, not its unbiasedness",
      "With attributes randomized independently across tasks, the pooled difference in means is unbiased for the AMCE averaged over randomized earlier profiles and differs from the first-task AMCE only by the average current-by-earlier interaction, so comparing first-task and pooled estimates is a direct carryover diagnostic.",
      "new_result", [("poq-nfaf064", "Q4"), ("poq-nfaf064", "L4"), ("poq-nfag004", "L6")],
      [K("G3", CARRY), K("G5", CARRY), K("G4", "Optimal design for " + CARRY)],
      S("E.effect", ["A.no_carryover", "A.random_assignment"], ["A.no_carryover"]),
      [("Independence of current attributes from randomized history", "Hainmueller, Hopkins & Yamamoto (2014)"), ("Law of total expectation over histories", "direct")],
      dict(mode="simulation", also="first-task versus pooled estimates on published replication data where task order is recorded; checked numerically", needs_new_data=False), 0,
      "research note", dict(status="partly_done", refs=["Hainmueller, Hopkins & Yamamoto 2014", "Bansak et al. 2018 number of conjoint tasks"],
                            gap="No-carryover is usually assumed or tested; the estimand characterisation under randomized history with an explicit diagnostic is not found"),
      ["closed_form", "decision_rule"], V(2, 2, 1, 1, 0)),

 card("GC70", "Word error rates against an error-prone reference are bounded by the reference's own error",
      "Because edit distance is a metric, a system's word errors against a fallible reference differ from its errors against the true transcript by at most the reference's own errors, so measured WER lies within the reference error rate e of true WER (up to length normalisation) and rankings are identified only for gaps above 2e.",
      "new_result", [("poq-nfaf056", "Q2"), ("poq-nfaf056", "CL1")],
      [K("G4", "Mixture / contamination models for " + VALID), K("G4", "Partial identification / bounds for " + VALID)],
      S("E.detector_rates", ["A.no_classification_error"], ["A.no_classification_error"]),
      [("Triangle inequality for Levenshtein distance", "standard"), ("Sharpness by construction", "direct")],
      dict(mode="reanalysis_tables", also="needs the word-level disagreement between the two human transcribers; bound checked numerically on 300 random documents", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Faria et al. 2022 Toward zero oracle WER on Switchboard (reference errors)"],
                                   gap="Reference errors in ASR benchmarks are known; the explicit ranking-identification rule for survey voice data is not found"),
      ["bounds", "decision_rule"], V(1, 2, 1, 2, 1, "Qualifies the ranking of systems whose WER differ by less than twice the reference error")),
]

ARTIFACT = [
 "MCMC for Correctly specified regression model", "MCMC for Nominal interval coverage", DECOMP + " for " + VALID,
 "Sensitivity analysis for Identifiability", "Multiple-testing correction (FWER, FDR) for Nominal interval coverage",
 "Calibration weighting to benchmarks for Generalizability beyond the tested setting", "Optimal design for Consistency / posterior concentration",
 "Mixture / contamination models for Consistency / posterior concentration", "Posterior predictive checks for Independent observations (no interviewer/cluster effects)",
 "Posterior predictive checks for Correctly specified regression model", SPAT + " for Arbitrary identifying constraint or normalisation",
 SPAT + " for Nominal interval coverage", "Mixture / contamination models for Ignorable selection / MAR given covariates",
 "Posterior predictive checks for " + VALID, HTE + " for Stability / robustness to tuning and priors", HTE + " for Correctly specified regression model",
 "Design-based variance estimation and resampling (bootstrap, jackknife, linearization) for Selection mechanism stable over time",
 "MCMC for Consistency / posterior concentration", "Permutation / exact tests for Causal interpretation", "MCMC for Identifiability",
 "Permutation / exact tests for Selection mechanism stable over time", "Permutation / exact tests for Generalizability beyond the tested setting",
 SPAT + " for Efficiency (MSE) advantage", "Hierarchical / multilevel models for Nominal interval coverage",
 "Sensitivity analysis for Selection mechanism stable over time", "Sensitivity analysis for Correctly specified regression model",
 "Asymptotic / saddlepoint approximation for Correctly specified regression model", "Reliability estimation (alpha, omega, intercoder agreement) for " + VALID,
 "Partial identification / bounds for Generalizability beyond the tested setting",
 "Difference-in-differences, event-study and before-after designs for Causal interpretation", "Sensitivity analysis for Generalizability beyond the tested setting",
 "Partial identification / bounds for Valid hypothesis tests and multiplicity control",
]

rejected = [
 R("not provable", "Reporting inconsistencies (counts, sample sizes, figures) are single-paper audits recorded as P.reporting reader notes, not results",
   [K("G6", REP), K("G4", "Evidence synthesis across individual and aggregate sources for " + REP),
    K("G1", "The counts of included studies are reported consistently (97 total, 2016 US election studies)"),
    K("G1", "Reported counts and percentages in the text and tables agree with each other"),
    K("G1", "Sample sizes, years and item counts are consistent across text, appendix and Table 2")]),
 R("empirical", "Computational speed and scalability claims; checking them is benchmarking, not a provable result",
   [K("G1", "TenSeg is computationally fast and adaptable to online detection"),
    K("G1", "Scaled BYM2 with PC priors scales to 2,145 areas with manageable run time via INLA")]),
 R("textbook", "Nesting guarantees only in-sample fit; out-of-sample comparison is what the paper's own LOO does",
   [K("G1", "Proposed models contain conventional recurrent-event models as special cases and thus outperform them")]),
 R("textbook", "Normal-error assumptions in three unrelated models (state-space mortality, tensor change points, copula joint model); robustness to non-normal errors is standard in each",
   [K("G3", GAUSS), K("G5", GAUSS), K("G4", "Sensitivity analysis for " + GAUSS), K("G4", "Asymptotic / saddlepoint approximation for " + GAUSS)]),
 R("textbook", "Unidimensionality and correlated-uniqueness identification follow standard CFA counting and identification rules (Bollen 1989; Kenny 1979)",
   [K("G3", ONE), K("G5", ONE)]),
 R("solved", "Sensitivity of DiD to parallel-trend violations: honest DiD bounds (Rambachan & Roth 2023)",
   [K("G5", "Parallel trends / no local time trend"), K("G4", "Sensitivity analysis for Parallel trends / no local time trend")]),
 R("method cluster only", "Q-learning and policy-learning questions share a method but no common narrow gap; the BJ-Q consistency question is paper-specific",
   [K("G6", HTE)]),
 R("method-transfer artifact", "Method and property co-occur across new papers but no anchor states a provable gap for the target papers",
   [K("G4", x) for x in ARTIFACT]),
]

ids = {c["id"] for c in data["cards"]}
for c in new:
    assert c["id"] not in ids, c["id"]
    data["cards"].append(c)
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("new cards", len(new), "| leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
