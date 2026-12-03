"""Batch-A6 gap-card pass (50 papers read in full by the paper-reader subagent): new cards and
rejections for every lead left uncovered after ingest. Run from kg/. Formulas checked numerically
(see commit note)."""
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
    """Key whose text starts with prefix (G1 claim texts are long)."""
    hits = [k for k in unc if k.startswith(f"{rule}|{prefix}")]
    assert len(hits) == 1, (prefix, hits)
    used.add(hits[0])
    return hits[0]


def card(id, title, result, contribution, anchors, leads, setup, route, verif, lemmas, scope, novelty, kinds, value):
    return dict(id=id, title=title, result=result, contribution=contribution,
                anchors=[dict(paper=p, ref=r) for p, r in anchors], leads=leads, setup=setup,
                proof_route=[dict(technique=t, ref=r) for t, r in route], verification=verif,
                size=dict(open_lemmas=lemmas, scope=scope), novelty=novelty, kinds=kinds, value=value, batch=6)


def S(est, ass, rel=(), tr=()):
    return dict(estimand=est, assumptions=list(ass), relaxes=list(rel), transfers=list(tr))


def V(c, f, d, u, k=0, note=None):
    v = dict(consequence=c, formal_core=f, demonstrable=d, usable_output=u, corrective=k)
    if note:
        v["corrective_note"] = note
    return v


def R(reason, note, leads):
    return dict(reason=reason, note=note, leads=leads)


new = [
 card("GC71", "Plug-in epidemic intensity thresholds are exceeded far more often than intended",
      "For m past season peaks iid normal on the analysis scale, a new peak exceeds the plug-in threshold ybar + z_p s with probability 1 - F_{t,m-1}(z_p / sqrt(1 + 1/m)), giving 7.4% instead of 2.5% at m = 5, and ybar + t_{m-1,p} s sqrt(1 + 1/m) restores the nominal rate.",
      "correction", [("jrsssa-qnae116", "CL3"), ("jrsssa-qnae116", "L3"), ("jrsssa-qnae116", "Q1")],
      [K("G4", "Bayes decision theory (PPV, error rates) for Gaussian i.i.d. errors")],
      S("E.prediction", ["A.gaussian", "A.independent_units"]),
      [("Studentized prediction interval: (Y_new - ybar) / (s sqrt(1 + 1/m)) ~ t_{m-1}", "standard (e.g. Geisser 1993)")],
      dict(mode="reanalysis_public", access="public", also="leave-one-season-out check on the paper's public France, Switzerland and US series; formula checked by Monte Carlo (m = 5, 0.0741 vs 0.074)", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Vega et al. 2013 moving epidemic method", "Geisser 1993 predictive inference"],
                                   gap="The prediction-interval result is textbook; its consequence for MEM and WHO intensity thresholds built from 5-10 seasons, and the t-based fix, are not stated in the threshold literature found"),
      ["closed_form", "decision_rule"], V(2, 1, 2, 2, 1, "Qualifies the claim that n = 1 mean thresholds achieve the intended 60/10/2.5% exceedance")),

 card("GC72", "Raked BISG keeps BISG's conditional-independence classification rule",
      "Raked BISG race probabilities equal BISG probabilities reweighted by one statewide factor exp(theta_r) per race and renormalised within each surname-geography cell, so raking keeps BISG's surname-geography independence within race and corrects only the statewide race margin, leaving county bias from within-race dependence unchanged unless it is a common race factor.",
      "correction", [("jrsssa-qnaf003", "CL2"), ("jrsssa-qnaf003", "CL1"), ("jrsssa-qnaf003", "Q1"), ("jrsssa-qnaf003", "Q4")],
      [KP("G1", "Raking matches the statewide race distribution"),
       K("G4", "Theoretical analysis for External population totals known exactly")],
      S("E.composition", ["A.external_known", "A.no_classification_error"]),
      [("Exponential-family form of iterative proportional fitting: m_sgr = q_sgr exp(theta_r + theta_sg)", "Ireland & Kullback (1968); paper's equation (2)"),
       ("Conditioning on (s, g) cancels theta_sg and x_sg+", "elementary")],
      dict(mode="proof", also="checked numerically by IPF on a random 6 x 5 x 3 table with dependent surname-geography margin (tilt constant across cells); county-level reanalysis possible on the public Florida and North Carolina voter files", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Imai & Khanna 2016 BISG", "Ireland & Kullback 1968 minimum discrimination information"],
                                   gap="IPF form is textbook; the consequence that raking cannot relax BISG's conditional independence for classification, contrary to the paper's Section 2 statement, is not stated"),
      ["refutation", "closed_form"], V(2, 2, 2, 1, 1, "Qualifies the statement that raking estimates, unlike BISG, do not assume surname and geography independent given race")),
]

G1 = lambda p: KP("G1", p)
rejected = [
 R("empirical", "Application or simulation performance claims (speed, standard-error ratios, agreement across specifications); checking them is benchmarking on the paper's data, not a provable result",
   [G1("B-TULM standard errors"), G1("Extended GAI is much faster"), G1("IPW with measurement uncertainty reproduces"),
    G1("Non-stationary GPD results agree"), G1("Results are insensitive to link function"), G1("SPGLMM predicts as well"),
    G1("The penalty-selection algorithm converges fast"), G1("The shrinkage prior removes the need"), G1("kpop estimate of the 2016 vote margin"),
    K("G6", "Computational scalability"), K("G5", "Computational scalability")]),
 R("not provable", "Text-versus-results inconsistencies are single-paper reporting audits, recorded as P.reporting reader notes",
   [G1("Patients over age 70"), G1("Text interprets coefficients as multiples")]),
 R("textbook", "TSLS is inconsistent for a nonlinear structural function; DRML's advantage in a nonlinear DGP is expected",
   [G1("Nonparametric DRML has lower bias")]),
 R("textbook", "Consistency, asymptotic normality and asymptotic independence across ages of discrete-time hazard MLEs are standard (Andersen et al. 1993)",
   [G1("The hazard estimators are consistent")]),
 R("textbook", "Unidimensionality checks follow standard factor-analysis identification and fit rules (Bollen 1989)",
   [K("G6", "Unidimensionality of a score")]),
 R("textbook", "Design effects of complex designs relative to simple random sampling are standard (Kish 1965)",
   [K("G3", "Simple random sampling design")]),
 R("solved", "Pseudo-posterior coverage under dependent, multistage or repeated-measures designs: Williams & Savitsky (2021) sandwich adjustment of pseudo-posteriors",
   [G1("Pseudo-posterior with scaled weights")]),
 R("solved", "Sensitivity to IV exclusion and monotonicity: plausibly exogenous bounds (Conley, Hansen & Rossi 2012) and weaker monotonicity conditions (de Chaisemartin 2017)",
   [K("G5", "Instrument exclusion and monotonicity")]),
 R("solved", "Estimated sampling variances in area-level models: Wang & Fuller (2003), Rivest & Vandal (2003); see also rejected card GCX6",
   [K("G5", "Sampling variances of direct estimates treated as known")]),
 R("no narrow result found", "Provable in principle (exact finite-sample bias of IV-within after dropping strata with estimated compliance <= 0, qnae073 Q1), but no card drafted in batch A6; revisit if a second paper uses stratum-dropping IV",
   [G1("IV-within has lower RMSE")]),
 R("no narrow result found", "Mismatch-adjusted Poisson regression: the information-loss question (qnae083 Q3) has no closed form outside the linear Gaussian case; the claim itself is a simulation result",
   [G1("In Poisson regression the adjusted estimator")]),
 R("method cluster only", "Papers share a method (theory, posterior predictive checks, IV, DiD, weighting) but no common narrow gap",
   [K("G6", "Theoretical analysis"), K("G6", "Posterior predictive checks"), K("G6", "Instrumental variables and natural experiments"),
    K("G6", "Difference-in-differences, event-study and before-after designs"), K("G6", "Weighting")]),
]
ARTIFACT = [k.split("|", 1)[1] for k in unc if k.startswith("G4|") and k not in used]
rejected.append(R("method-transfer artifact",
                  "Method and property co-occur across new papers but no anchor states a provable gap for the target papers; batch A6 readers listed EVAL.simulation first on questions in 46 of 50 papers, which inflates these leads",
                  [K("G4", x) for x in ARTIFACT]))

ids = {c["id"] for c in data["cards"]}
for c in new:
    assert c["id"] not in ids, c["id"]
    data["cards"].append(c)
data["rejected_leads"] += rejected
missing = [k for k in unc if k not in used]
print("new cards", len(new), "| leads used", len(used), "| uncovered still", len(missing))
for m in missing:
    print("  MISSING", m)
json.dump(data, open(CARDS, "w"), indent=1, ensure_ascii=False)
