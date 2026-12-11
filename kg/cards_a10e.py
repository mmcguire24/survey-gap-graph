"""Batch-A10e gap-card pass (10 papers: Survey Research Methods 20(2) x4, J. Financial Econometrics, Quantitative
Economics, Econometrica, Journal of Econometrics x3). Every new lead is rejected with a reason; no new card. Run from kg/."""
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
 R("empirical", "Performance and application claims of single papers (JK interval width, DIVX coverage, RV forecast accuracy, scale differences across ESS, ALLBUS and GESIS Panel, JK test size)",
   take(lambda k: k.startswith("G1|"))),
 R("not provable", "Whether a tested LLM interviewer configuration represents future model versions is an empirical drift question, not a provable result",
   take(lambda k: k.startswith("G3|"))),
 R("method cluster only", "Papers share machine-learning prediction but no common narrow gap",
   take(lambda k: k.startswith("G6|"))),
 R("method-transfer artifact", "Method and property co-occur in a source question and unrelated target papers; no anchor states a gap for the targets (MRP, forecast evaluation and time-series models against MAR or generalizability, latent and mixture models against misreporting or coding, panel and measurement-error methods)",
   take(lambda k: k.startswith("G4|"))),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
