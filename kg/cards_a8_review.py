"""Leads from the vocabulary review at 322 papers (econometrics terms added and re-tagged) and the gated G4 rule:
each is rejected with a reason; no new card. Run from kg/."""
import json

CARDS = "gapcards/cards.json"
data = json.load(open(CARDS))
unc = json.load(open("gapcards_uncovered.json"))
used = set()


def K(rule, text):
    k = f"{rule}|{text}"
    assert k in unc, k
    used.add(k)
    return k


def R(reason, note, leads):
    return dict(reason=reason, note=note, leads=leads)


HAC = "Robust model-based standard errors (HAC, cluster-robust, wild bootstrap)"
rejected = [
 R("solved", "Inference with few clusters or serial correlation: wild cluster bootstrap and small-cluster corrections (Cameron, Gelbach & Miller 2008; Bell-McCaffrey; MacKinnon & Webb 2017), HAC (Newey & West 1987); the questions in this cluster apply these to single papers",
   [K("G6", HAC), K("G4", f"{HAC} for Nominal interval coverage"), K("G4", f"{HAC} for Causal interpretation")]),
 R("solved", "Weak-identification-robust inference is established (Anderson-Rubin; Stock & Yogo 2005; Andrews, Stock & Sun 2019); the shared limitation spans unrelated models (IV, link ratios, spatial precision)",
   [K("G5", "Strong identification (relevant instruments, informative moments)")]),
 R("textbook", "Limit theory without stationarity (unit-root, explosive, local-to-unity and cointegrated processes) is standard time-series econometrics (Phillips 1987; Phillips & Magdalinos 2007); the shared assumption has no survey analogue in these papers",
   [K("G3", "Stationary, weakly dependent time series"), K("G5", "Stationary, weakly dependent time series")]),
 R("textbook", "Tests of equal predictive accuracy (Diebold & Mariano 1995; Giacomini & White 2006; model confidence set, Hansen, Lunde & Nason 2011); the questions ask to apply them to each paper's forecasts",
   [K("G6", "Forecast evaluation (out-of-sample loss, Diebold-Mariano, model confidence set)")]),
 R("method cluster only", "Papers share a method family (time-series models, factor models) or the kind of result (characterization) but no common narrow gap",
   [K("G6", "Time-series models (VAR, ARMA, state space, GARCH, cointegration)"), K("G6", "Factor models for panels and time series"),
    K("G6", "Characterization or equivalence result")]),
 R("method cluster only", "Measurement-error and misclassification corrections across unrelated survey uses (misreported citizenship, misclassified moderators, misperceived manipulations, scale validity). Closest narrow candidate: attenuation of a treatment-by-moderator interaction when the moderator is misclassified, which follows from nondifferential misclassification results (Bross 1954; Greenland 1980). The citizenship case is Agent B's card GC61",
   [K("G6", "Measurement-error and misclassification correction")]),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
