"""Batch-A8 gap-card pass (100 papers across POQ, JRSS A, JSSAM, JOS, SRM, SMR, Survey Practice, PA, JEBS and
econometrics journals, read in full by the paper-reader subagent): every lead left uncovered after ingest is
rejected with a reason; no new card. The one candidate with a formal core (tie rate in forced-choice conjoint,
poq-nfag026) was checked: with L equiprobable levels the tie probability is 1/L (Monte Carlo 0.331 at L = 3, 200k
draws), so the paper's 1/9 and 1/16 are a reporting error, and the tie-excluded estimand is treated in Ganter (2021,
Political Analysis, doi 10.1017/pan.2021.41). Run from kg/."""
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


def KP(rule, prefix):
    hits = [k for k in unc if k.startswith(f"{rule}|{prefix}")]
    assert len(hits) == 1, (prefix, hits)
    used.add(hits[0])
    return hits[0]


def R(reason, note, leads):
    return dict(reason=reason, note=note, leads=leads)


G1 = lambda p: KP("G1", p)
rejected = [
 R("empirical", "Performance, application and simulation claims of single papers (forecast accuracy, MSE or AUC rankings, power curves, training speed, finite-sample size in reported designs, robustness of an applied finding); checking them is reanalysis or rerunning the paper's own study, not a provable result",
   [G1("Bias correction makes the bootstrap test size stable"), G1("Bitcoin annualized Sharpe ratio"), G1("CSM outperforms simple matching"),
    G1("Combined test beats closed testing"), G1("Component tests act as experts"), G1("EB estimator has lower MSE"),
    G1("Efficient stratification roughly halves"), G1("Following OTRs does not reduce"), G1("GeoHAR trains much faster"),
    G1("Geometry-aware networks forecast"), G1("IDC attains much smaller MSE"), G1("In the national exam example"),
    G1("Indicator predicts death"), G1("Pooling forecasts across three models"), G1("Predictive RMSE is competitive"),
    G1("The g-test power is within"), G1("The number of factors needed"), G1("The test retains power against")]),
 R("not provable", "Text-versus-table inconsistencies are single-paper reporting audits, recorded as P.reporting reader notes (e.g. smr-00491241251376509 prints a Bartlett statistic of 78.73 where its own log-likelihoods give 74.73)",
   [G1("Reported counts of ICCs"), G1("Reported text and tables agree on the SGD")]),
 R("solved", "Results proved in the anchor paper itself (non-analogy of canonical affine classes, observational equivalence of common period effects and double differences, degenerate coverage of limiting-law break-date intervals) or settled earlier: bootstrap mediation test size (Fritz, Taylor & MacKinnon 2012); stepwise latent-class estimation keeping state definitions fixed (Bakk & Vermunt 2016; Vermunt 2010)",
   [G1("Bootstrap mediation tests are oversized"), G1("Canonical affine classes"), G1("Common period effects"),
    G1("The interval from the limiting law"), G1("Three-step estimation is imperative")]),
 R("solved", "Dependence between detectors or coders: latent class models with conditional dependence (Hagenaars 1988; Vermunt & Magidson) and the Fellegi-Sunter dependence literature",
   [K("G5", "Detectors' errors independent")]),
 R("method cluster only", "Papers share double robustness as a property but no common narrow gap",
   [K("G6", "Double robustness")]),
]
ARTIFACT = [k.split("|", 1)[1] for k in unc if k.startswith("G4|") and k not in used]
rejected.append(R("method-transfer artifact",
                  "Method and property co-occur across new papers but no anchor states a provable gap for the target papers; batch A8 adds many econometrics papers whose survey-vocabulary tags are nearest fits, and most survey-experiment questions are template audits (multiplicity, TOST, sensitivity bounds)",
                  [K("G4", x) for x in ARTIFACT]))

data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("new cards 0 | leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
