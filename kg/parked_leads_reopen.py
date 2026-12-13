"""Give every parked (rejected) lead entry a reopen condition. Run once from kg/; idempotent (fills only entries
with no `reopen`). New batch scripts should add `reopen` themselves when they park leads.

reopen = {kind, when, target?, anchors?, setup?}
  kind     one of gapcards.REOPEN_KINDS:
           statement    a settled statement in kg/statements/ narrows the direction to one result
           refutation   a statement refutes, or does not cover, the reference that solved or settled it
           restatement  the lead comes back only if someone restates it as a provable property
           public_data  a public dataset or published tables would let us check it by reanalysis or simulation
           data         needs new or restricted data; reopens only if that data becomes available to us
           new_card     a card names one narrow result shared by the cluster
           rule_change  the lead came from a rule that over-fires; reopens if the rule is rebuilt
           never        no reopen route
  when     one sentence: what would bring it back
  target   (statement) the one result that would turn the direction into a card
  anchors  [{paper, ref}] encoding items a reopening statement should link
  setup    vocab ids a reopening statement's setup should include (statements.py also reads term ids from the lead keys)
"""
import json

CARDS = "gapcards/cards.json"
data = json.load(open(CARDS))

BY_REASON = {
    "method-transfer artifact": ("rule_change", "G4 is rebuilt so a source and a target share a named limitation, or a statement links the method to one target paper's limitation"),
    "empirical": ("public_data", "a public dataset or published tables let a simulation or reanalysis check the claim, or a statement proves it"),
    "empirical or needs new data": ("data", "the restricted or unreleased data becomes available, or a statement gives a provable version"),
    "needs new data": ("data", "new or restricted data becomes available to us"),
    "needs restricted data": ("data", "the restricted microdata becomes available to us"),
    "solved": ("refutation", "a statement refutes or narrows the solving reference, or a card needs a setup the solving paper does not cover"),
    "textbook": ("refutation", "a statement shows the textbook result fails under a survey setup tagged here (design, weights or nonresponse it does not cover)"),
    "method cluster only": ("new_card", "a card or statement names one narrow result shared by two or more of the papers"),
    "not provable": ("restatement", "someone restates it as a provable property of an estimator or design"),
    "not well-posed": ("restatement", "the question is restated with a loss and a ground truth"),
    "direction-level": ("statement", "a settled statement narrows the direction to one result"),
    "no narrow result found": ("statement", "a settled statement gives the narrow result the note asks for"),
}
LE = "srm-v20i3-"
TARGETS = {  # note prefix -> (target, anchors, setup)
    "G8 empty facet cells": ("one provable result for an error source in a structure no read paper covers", [], []),
    "Empty facet cells across 50-78 papers": ("one provable result for measurement error under computation, latent models or randomized experiments", [], ["A.no_meas_error"]),
    "Measurement-error and misclassification corrections from the econometrics": ("bias of a misreporting-corrected estimator when the error model comes from an econometric validation study", [], ["A.truthful_reports"]),
    "Choosing among list, randomized-response": ("a decision rule choosing list, randomized-response or direct questioning that minimises MSE under one evasion model",
        [{"paper": LE + "when-statistical-truth-serum-is", "ref": "Q5"}], ["A.truthful_reports"]),
    "Indirect-questioning, specification-test and IV leads": ("sharp identified set for list-experiment prevalence relaxing no liars and no design effect jointly",
        [{"paper": LE + "hidden-practices-remain-hidden-l", "ref": "Q1"}, {"paper": LE + "unveiling-the-truth-lessons-from", "ref": "Q1"},
         {"paper": LE + "when-statistical-truth-serum-is", "ref": "Q1"}], ["A.no_liars", "A.no_design_effect"]),
    "Sample-selection, measurement-error and panel methods": ("bias of a control-function selection correction applied to a survey estimand with a misclassified selection flag", [], ["A.ignorable"]),
    "Measurement-error, mixture and capture-recapture methods": ("coverage of a capture-recapture interval when one source is a survey with classification error", [], ["A.no_classification_error"]),
    "Capture-recapture, record linkage and misclassification": ("interval coverage of a shrinkage dual-system estimator under linkage error", [], ["A.no_classification_error"]),
    "Characterization or equivalence results": ("one characterization or equivalence theorem linking two estimators used by the read papers", [], []),
    "Stationarity of selection over time": ("a test or bound for selection drift between survey waves under a stated drift model", [], ["A.stationary"]),
    "Leads with no anchor": ("one calibration-weighting consistency result under a stated benchmark error", [], []),
    "Provable in principle (exact finite-sample bias of IV-within": ("exact finite-sample bias of IV-within after dropping strata with estimated compliance at or below zero",
        [{"paper": "jrsssa-qnae073", "ref": "Q1"}], ["A.exclusion"]),
    "Mismatch-adjusted Poisson regression": ("information loss from linkage mismatch in Poisson regression in closed form, or a bound on it", [], []),
    "Informative sampling and endogeneity tests": ("size of the unweighted endogeneity test when inclusion depends on the instrument", [], ["A.ignorable"]),
    "Randomized response, crosswise and list designs": ("sharp identified set for a negative list-experiment difference under one-sided evasion",
        [{"paper": LE + "when-statistical-truth-serum-is", "ref": "Q1"}], ["A.no_liars"]),
}
n = 0
for d in data["rejected_leads"]:
    if d.get("reopen"):
        continue
    kind, when = BY_REASON[d["reason"]]
    r = dict(kind=kind, when=when)
    for pre, (target, anchors, setup) in TARGETS.items():
        if d["note"].startswith(pre):
            r["target"] = target
            if anchors: r["anchors"] = anchors
            if setup: r["setup"] = setup
            if kind != "statement": r["kind"] = "statement"; r["when"] = "a settled statement gives the narrow result named in target"
            break
    d["reopen"] = r; n += 1
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
print("reopen conditions added:", n)
