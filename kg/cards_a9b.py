"""Batch-A9 second wave (10 papers: Political Analysis x5, JEBS, Econometrics Journal x2, Survey Practice x2) gap-card pass.
Every new lead is rejected with a reason; no new card. Run from kg/."""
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
 R("solved", "Bayesian quantile regression with a working asymmetric-Laplace likelihood: the posterior SD is invalid and a sandwich adjustment is known (Yang, Wang and He 2016); the clustered extension is the JEBS paper itself",
   take(lambda k: k.startswith("G1|Model-based posterior SDs"))),
 R("empirical", "Performance, speed and robustness claims of single papers (ILR versus ALR+SUR, MMMM versus SLM efficiency, protest voting versus extra dimensions, computer-vision speed, tuning-free estimation)",
   take(lambda k: k.startswith("G1|"))),
 R("method cluster only", "Papers share sample-selection models but no common narrow gap",
   take(lambda k: k.startswith("G6|"))),
 R("direction-level", "Measurement-error, mixture and capture-recapture methods pointed at survey targets (data capture, IRT contamination, qualitative-theme coverage); transfer questions are recorded per paper, but no single result covers the targets",
   take(lambda k: k.startswith("G4|") and any(m in k for m in ("Measurement-error and misclassification", "Mixture / contamination", "Capture-recapture")))),
 R("method-transfer artifact", "Method and property co-occur in a source question and unrelated target papers; no anchor states a gap for the targets (time-series identification, weighting and calibration coverage, specification tests, multilevel against SRS)",
   take(lambda k: k.startswith("G4|"))),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
