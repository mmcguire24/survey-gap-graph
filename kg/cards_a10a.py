"""Batch-A10a gap-card pass (10 papers: Survey Practice x3, Quantitative Economics x2, Econometric Reviews,
Journal of Econometrics x3, Empirical Economics). Every new lead is rejected with a reason; no new card. Run from kg/."""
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
 R("solved", "Single-paper identification results proved in the source paper itself (participation and value distributions from derivative jumps; detecting misspecification from jump-size inequality constraints)",
   take(lambda k: k.startswith("G1|") and any(m in k for m in ("identified from derivative jumps", "inequality constraints on jump")))),
 R("empirical", "Performance and application claims of single papers (tariff pass-through by period and size of change, rectifier scalability)",
   take(lambda k: k.startswith("G1|"))),
 R("textbook", "Capture-recapture under heterogeneous capture probabilities (Chao 1987; Pollock models Mh, Mth) is standard",
   take(lambda k: k.startswith("G4|Capture-recapture"))),
 R("method-transfer artifact", "Method and property co-occur in a source question and unrelated target papers; no anchor states a gap for the targets (mixture models and decompositions against independence, panel and factor-model identification, DR stability, optimal design for coding)",
   take(lambda k: k.startswith("G4|"))),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
