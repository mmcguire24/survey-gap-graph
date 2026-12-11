"""Pilot of the stakes/known question rules (5 papers: joe-jeconom-2026-106339, et-s0266466626100644,
jae-jae-70093, poq-nfab066, srm-v20i3-when-statistical-truth-serum-is). Every new lead is rejected with a reason.
The one candidate checked numerically (et-s0266466626100644 Q2: an unweighted endogeneity test wrongly rejects
exogeneity under informative sampling) does not hold when inclusion depends on the outcome: selection on y biases
OLS and IV alike, and a robust control-function test kept size 0.03-0.07 (n about 2,200-3,200, 400 replications,
logistic inclusion in y with slope 0, 0.5, 1). Run from kg/."""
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


ME = "Measurement-error and misclassification correction"
rejected = [
 R("empirical", "Finite-sample performance and detection claims from single studies (three confirmed falsifiers; Monte Carlo comparison with GMM-BIC, AIC, HQIC)",
   [K("G1", "The test outperforms GMM-BIC, AIC and HQIC in finite samples"), K("G1", "Multivariate detection methods identify all three confirmed falsifiers")]),
 R("solved", "Weak-identification-robust inference (Anderson-Rubin; Stock & Yogo 2005; Andrews, Stock & Sun 2019)",
   [K("G3", "Strong identification (relevant instruments, informative moments)")]),
 R("method cluster only", "Randomized response, crosswise and list designs across unrelated studies; the narrow candidate (sharp identified set for a negative list-experiment difference under one-sided evasion) is a single-paper question, near Blair, Chou & Imai (2019)",
   [K("G6", "Randomized response and indirect questioning estimators")]),
 R("no narrow result found", "Informative sampling and endogeneity tests: in the leading case (inclusion depends on the outcome) the unweighted test keeps its size because OLS and IV are biased alike (simulation in this file's docstring). A real gap needs inclusion that depends on the instrument or on the regressor-error interaction; not yet narrow. Comparing weighted and unweighted estimates as a test of informative sampling is known (DuMouchel & Duncan 1983; Solon, Haider & Wooldridge 2015)",
   [K("G4", "Weighting for Valid hypothesis tests and multiplicity control"), K("G4", "Weighting for Independent observations (no interviewer/cluster effects)")]),
 R("direction-level", "Measurement-error and misclassification corrections from the econometrics pilot papers (peer effects with mismeasured characteristics, error in an endogeneity test's regressor) point at survey misreporting papers as targets. The transfer is real but no single provable result covers the targets; per-paper transfer questions are recorded in the encodings",
   [K("G4", f"{ME} for Respondents report accurately (no misreporting or response error in answers)"), K("G4", f"{ME} for Identifiability"),
    K("G4", f"{ME} for Consistency / posterior concentration"), K("G4", f"{ME} for Categorical codes, flags or judgments classify units correctly"),
    K("G4", f"{ME} for Ignorable selection / MAR given covariates")]),
 R("direction-level", "Choosing among list, randomized-response and direct questions for items with legal consequences: comparisons exist (Rosenfeld, Imai & Shapiro 2016); a decision rule under evasion is a direction, not yet one result",
   [K("G4", "Optimal design for Respondents report accurately (no misreporting or response error in answers)"),
    K("G4", "Bayes decision theory (PPV, error rates) for Respondents report accurately (no misreporting or response error in answers)")]),
 R("method-transfer artifact", "Bounds and IV methods co-occur with SRS or independence limitations in unrelated target papers; no anchor states a gap for them",
   [K("G4", "Partial identification / bounds for Simple random sampling design"), K("G4", "Partial identification / bounds for Independent observations (no interviewer/cluster effects)"),
    K("G4", "Instrumental variables and natural experiments for Independent observations (no interviewer/cluster effects)")]),
 R("direction-level", "Empty facet cells across 50-78 papers: measurement error crossed with computation, latent models and randomized experiments are broad areas, not single results",
   [K("G8", "Measurement error x Computation and approximation"), K("G8", "Measurement error x Latent measurement models"),
    K("G8", "Measurement error x Randomized design experiments")]),
]
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
