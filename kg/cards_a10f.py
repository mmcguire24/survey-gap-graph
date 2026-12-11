"""Batch-A10f gap-card pass (9 papers: Econometric Reviews, Review of Economics and Statistics, JRSS A, JBES x3,
Oxford Bulletin, Econometric Theory x2; er-07474938-2026-2681519 was skipped because its OpenAlex OA copy is a different
paper). Every new lead is rejected with a reason; no new card. Run from kg/."""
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


rejected = [
 R("textbook", "IV consistency under classical measurement error in the endogenous regressor is standard (Durbin 1954; Wooldridge 2010 ch. 5); non-classical retrospective error is outside a narrow card",
   take(lambda k: k.startswith("G1|Instrumental-variable estimation is immune"))),
 R("solved", "Stationary distributions of biased periodic walks are derived in the source paper itself",
   take(lambda k: k.startswith("G1|Biased walks"))),
 R("empirical", "Performance, design and meta-research claims of single papers (ROBART and ARROBART forecasting, RB interval coverage, as-good-as-random phase-in, power in published studies, stability-restriction MSE, VAR bootstrap coverage)",
   take(lambda k: k.startswith("G1|"))),
 R("method cluster only", "Papers share Bayesian tree ensembles but no common narrow gap",
   take(lambda k: k.startswith("G6|"))),
 R("direction-level", "Characterization or equivalence results as an uncovered property across new papers; no single statement to prove",
   take(lambda k: k.startswith("G5|"))),
 R("method-transfer artifact", "Method and property co-occur in a source question and unrelated target papers; no anchor states a gap for the targets (propensity scores, time-series models, specification tests, design-based variance, latent and ML models, sensitivity analysis)",
   take(lambda k: k.startswith("G4|"))),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
