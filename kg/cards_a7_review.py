"""Vocabulary review at 222 papers: A.unconfounded split off from A.ignorable. Moves the two cards whose
setup is about confounding (not selection) to the new term, and covers the four leads the new term creates.
Run from kg/ after build.py."""
import json

CARDS = "gapcards/cards.json"
data = json.load(open(CARDS))
unc = json.load(open("gapcards_uncovered.json"))
SUBJ = "No unmeasured confounding (treatment, exposure or mediator)"


def K(rule, text):
    k = f"{rule}|{text}"
    assert k in unc, k
    return k


by_id = {c["id"]: c for c in data["cards"]}
for cid in ("GC29", "GC56"):
    s = by_id[cid]["setup"]
    for f in ("assumptions", "relaxes"):
        s[f] = ["A.unconfounded" if t == "A.ignorable" else t for t in s[f]]
by_id["GC29"]["leads"] += [K("G3", SUBJ), K("G4", f"Sensitivity analysis for {SUBJ}")]

data["rejected_leads"] += [
    dict(reason="solved", note="Generic sensitivity of observational associations to an unmeasured confounder: E-values (VanderWeele & Ding 2017), robustness values and partial R2 bounds (Cinelli & Hazlett 2020), Rosenbaum bounds; the shared limitation is that papers do not apply them, which is an audit of each paper, not a new result",
         leads=[K("G5", SUBJ)]),
    dict(reason="method-transfer artifact", note="Calibration weighting and confounding co-occur in papers that weight a sample and also make causal claims; no anchor states a provable gap linking them",
         leads=[K("G4", f"Calibration weighting to benchmarks for {SUBJ}")]),
]
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
print("ok")
