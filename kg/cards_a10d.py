"""Batch-A10d gap-card pass (10 papers: Social Science Research x2, Journal of Official Statistics x2, Survey Practice x5,
Survey Research Methods). Every new lead is rejected with a reason; no new card. Reader correction: the jos mixed-DSE
draft had claimed eq. (11) was a nonstandard Chapman form; n10 n01/(n11+1) for the missed cell sums to exactly
(n1+1)(n2+1)/(m+1) - 1, so the note, limitation and question built on it were removed before ingest. Run from kg/."""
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
 R("textbook", "Approximate unbiasedness of the Chapman estimator is classical (Chapman 1951; Wittes 1972)",
   take(lambda k: k.startswith("G1|The Chapman estimator"))),
 R("solved", "Proved or derived in the source papers themselves (MSE extension of the mixed loglinear model; the proxy-strength and selection-severity relation for the nonignorable-selection index phi)",
   take(lambda k: k.startswith("G1|") and any(m in k for m in ("extends to multiple system", "Weaker proxies")))),
 R("empirical", "Simulation and application claims of single papers (mixed versus fixed DSE, late-arriving surveys after October 7)",
   take(lambda k: k.startswith("G1|"))),
 R("direction-level", "Capture-recapture, record linkage and misclassification methods pointed at survey targets (interval coverage of shrinkage DSE, unseen alters in name generators, coded flags); transfer questions are recorded per paper, but no single result covers the targets",
   take(lambda k: k.startswith("G4|") and any(m in k for m in ("Capture-recapture", "Record linkage")))),
 R("method-transfer artifact", "Method and property co-occur in a source question and unrelated target papers; no anchor states a gap for the targets (ML prediction, robust SEs, optimal design, multiple imputation, DiD, panel, calibration and selection models against unrelated assumptions)",
   take(lambda k: k.startswith("G4|"))),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
