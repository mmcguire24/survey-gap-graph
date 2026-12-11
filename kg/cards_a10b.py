"""Batch-A10b gap-card pass (10 papers: Empirical Economics, Review of Economics and Statistics x2, JBES x4,
Political Analysis x3). Every new lead is rejected with a reason; no new card. Run from kg/."""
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
 R("solved", "Non-identification of the matrix square root of H_t for non-spherical shocks is shown in the source paper itself; the CoVaR ambiguity follows directly",
   take(lambda k: k.startswith("G1|DCC-GARCH"))),
 R("empirical", "Performance, robustness and design claims of single papers (ECP robustness to n, MIO versus fused LASSO, LLM association persistence, hyperparameter stability, as-good-as-random line of contact)",
   take(lambda k: k.startswith("G1|"))),
 R("textbook", "HAC inference and specification tests under nonstationarity or dependence, and spatial random-effects models against independence, are standard (Newey-West 1987; Andrews 1991; Conley 1999; Cressie 1993)",
   take(lambda k: k.startswith("G4|") and any(m in k for m in ("for Stationary, weakly dependent", "Spatial and spatio-temporal random-effects or smoothing models for Independent")))),
 R("method-transfer artifact", "Method and property co-occur in a source question and unrelated target papers; no anchor states a gap for the targets (spatial smoothing against overlap or SRS, robust SEs against ground truth, mixture models for misreporting, optimal design, forecast evaluation, specification tests)",
   take(lambda k: k.startswith("G4|"))),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
