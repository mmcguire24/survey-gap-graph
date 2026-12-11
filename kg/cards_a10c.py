"""Batch-A10c gap-card pass (10 papers: Political Analysis x2, JEBS, JSSAM, Econometric Theory x3, Sociological
Methods & Research, Journal of Applied Econometrics, Econometrics Journal). Every new lead is rejected with a reason;
no new card. Run from kg/."""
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
 R("empirical", "Performance and application claims of single papers (BJME speed, a powered null for email recruitment, power carrying over to Bai-Perron, sources of the SDID-type RMSE gain)",
   take(lambda k: k.startswith("G1|"))),
 R("textbook", "Coarsened, heaped or interval-reported answers treated as interval scale: coarsening at random and grouped-data likelihoods are standard (Heitjan and Rubin 1991; Heitjan 1989)",
   take(lambda k: k.startswith("G4|Measurement-error and misclassification correction for Ordinal"))),
 R("textbook", "Time-series models under stationarity, consistency and power: standard limit theory (Hamilton 1994; Brockwell and Davis 1991)",
   take(lambda k: k.startswith("G4|Time-series models") and any(m in k for m in ("Stationary", "Consistency", "Adequate statistical power")))),
 R("method-transfer artifact", "Method and property co-occur in a source question and unrelated target papers; no anchor states a gap for the targets (time-series and latent models against independence, unidimensionality, weighting for causal claims, reliability identifiability, panel efficiency, theoretical characterizations)",
   take(lambda k: k.startswith("G4|"))),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
