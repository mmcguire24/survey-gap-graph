"""Batch-A9 gap-card pass (20 papers, usage-measurement batch). Every new lead is rejected with a reason; no new card.
Worth revisiting: four failed list experiments in Survey Research Methods 20(3) (bribery, purchasing sex, wartime sexual
violence, truth serum) share design-effect and evasion problems; a single identified-set or design-effect-test result
across them is a candidate once a narrow statement is found. Run from kg/."""
import json

CARDS = "gapcards/cards.json"
data = json.load(open(CARDS))
unc = json.load(open("gapcards_uncovered.json"))
used = set()


def take(pred):
    ks = [k for k in unc if k not in used and pred(k)]
    used.update(ks)
    return ks


def R(reason, note, leads):
    assert leads, note
    return dict(reason=reason, note=note, leads=leads)


LIST = "Failed list experiment"
rejected = [
 R("empirical", "Performance, robustness and application claims of single papers (finite-sample MSE or coverage comparisons, robustness across models, a bargaining-power threshold, assumptions said to hold in one study)",
   take(lambda k: k.startswith("G1|"))),
 R("method cluster only", "Papers share specification tests or panel estimators but no common narrow gap",
   take(lambda k: k.startswith("G6|"))),
 R("direction-level", "Indirect-questioning, specification-test and IV leads from the Survey Research Methods 20(3) failed list experiments: a shared design-effect and evasion problem, not yet one provable result (see docstring)",
   take(lambda k: k.startswith("G4|") and any(m in k for m in ("Randomized response", "Specification and goodness-of-fit tests for", "Instrumental variables and natural experiments for No unmeasured")))),
 R("direction-level", "Sample-selection, measurement-error and panel methods from the econometrics papers pointed at survey targets (selection on observables, proxies, misclassified flags); transfer questions are recorded per paper, but no single result covers the targets",
   take(lambda k: k.startswith("G4|") and any(m in k for m in ("Sample selection models", "Measurement-error and misclassification", "Panel-data estimators")))),
 R("method-transfer artifact", "Method and property co-occur in a source question and unrelated target papers; no anchor states a gap for the targets (robust SEs, weighting, calibration, reliability, latent models, DiD, forecast evaluation, IV against SRS)",
   take(lambda k: k.startswith("G4|"))),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
