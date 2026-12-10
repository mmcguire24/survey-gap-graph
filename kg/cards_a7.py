"""Batch-A7 gap-card pass (50 POQ and JRSS A papers read in full by the paper-reader subagent): new cards
and rejections for every lead left uncovered after ingest. Run from kg/. Formulas checked numerically
(exchangeable-rank rate by Monte Carlo, 200k draws; GLS information identity on 301-poll designs)."""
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


def card(id, title, result, contribution, anchors, leads, setup, route, verif, lemmas, scope, novelty, kinds, value):
    return dict(id=id, title=title, result=result, contribution=contribution,
                anchors=[dict(paper=p, ref=r) for p, r in anchors], leads=leads, setup=setup,
                proof_route=[dict(technique=t, ref=r) for t, r in route], verification=verif,
                size=dict(open_lemmas=lemmas, scope=scope), novelty=novelty, kinds=kinds, value=value, batch=7)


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
 card("GC73", "A min/max range over K reference years flags excess mortality one time in three when there is none",
      "If pandemic-period mortality is exchangeable with the K reference years, the rule 'the min/max range of K single-year expected-mortality scenarios excludes zero' declares an excess or a deficit with probability 2/(K+1), which is 1/3 at K = 5, and needs K = 39 for a 5% error rate.",
      "correction", [("jrsssa-qnae031", "L1"), ("jrsssa-qnae031", "Q1"), ("jrsssa-qnae031", "CL1")],
      [K("G4", "Theoretical analysis for Nominal interval coverage")],
      S("E.treatment_effect", ["A.stationary"]),
      [("Rank of one exchangeable draw among K+1 is uniform, so P(extreme) = 2/(K+1)", "standard (randomization / rank test argument, e.g. Lehmann & Romano 2005)")],
      dict(mode="reanalysis_tables", also="Monte Carlo check: 0.332 at K = 5, 0.182 at K = 10, 0.050 at K = 39 (200k draws); extra Poisson noise in observed deaths raises the rate (0.37 at K = 5). Published table: 18 of 30 countries flagged vs 10 expected under the null (binomial tail 0.0025), so the rule still separates countries, but each single flag has a one-in-three false rate", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Levitt et al. 2023 multiverse excess deaths", "Msemburi et al. 2023 WHO excess mortality"],
                                   gap="The rank argument is textbook; its error rate for 'range excludes zero' rules over reference years, used here and in multiverse-style excess-death summaries, is not stated in the excess-mortality literature found by a quick OpenAlex search"),
      ["refutation", "decision_rule"], V(1, 2, 2, 2, 1, "Qualifies the paper's reading of a range wholly above or below zero as 'solid evidence' of excess or deficit")),
 card("GC74", "Poll averaging cannot pin down election-day bias more precisely than the drift since the last poll",
      "Under the reverse random-walk poll model Y ~ N((v + alpha)1, tau^2 I + gamma^2 min(t_i, t_j)), the information on the bias alpha equals a/(1 + gamma^2 t_min a), with a the information from the increments, so its standard error never falls below gamma sqrt(t_min) however many polls are added.",
      "theory", [("jrsssa-qnae066", "Q1"), ("jrsssa-qnae066", "CL3"), ("jrsssa-qnae066", "CL1"), ("poq-nfad046", "Q3"), ("poq-nfad046", "L3")],
      [K("G4", "Posterior predictive checks for Gaussian i.i.d. errors"), K("G4", "Hierarchical / multilevel models for Gaussian i.i.d. errors")],
      S("E.composition", ["A.gaussian"], rel=["A.independent_units"]),
      [("Independent increments: Sigma = gamma^2 t_min 11' + A with A positive definite", "Brownian motion / random-walk decomposition"),
       ("Sherman-Morrison: 1'(c11' + A)^-1 1 = a/(1 + c a) with a = 1'A^-1 1", "Sherman & Morrison 1950")],
      dict(mode="proof", also="identity checked numerically on 301-poll designs (t_min = 1, 7, 14 days; tau^2 = 4, gamma^2 = 0.01): exact agreement to 4 decimals, information 7.6, 4.9, 3.9 against 75 under the static model; same algebra gives the equicorrelated-herding limit in poq-nfad046 Q3; can be applied to the published gamma and poll timings", needs_new_data=False), 0,
      "comment / short note", dict(status="partly_done", refs=["Shirani-Mehr et al. 2018 Disentangling bias and variance in election polls", "Linzer 2013 dynamic Bayesian forecasting"],
                                   gap="The algebra is standard; an explicit floor gamma sqrt(t_min) on how well election-level poll bias can be estimated, and its use to judge reported bias SEs and poll-window choices, was not found in a quick OpenAlex search"),
      ["bounds", "closed_form"], V(1, 2, 2, 1)),
]

G1 = lambda p: KP("G1", p)
rejected = [
 R("empirical", "Application or robustness claims (construct distinctness by CFA fit, ranking stability across reference periods, robustness to alternative measures or attrition, headline-subset instability); checking them is reanalysis of the paper's data, not a provable result",
   [G1("CN and IS are empirically distinct"), G1("Reference period choice shifts levels"), G1("Results are robust to alternative NVP"),
    G1("Results are robust to attrition"), G1("Selecting a small balanced set of headlines")]),
 R("not provable", "Text-versus-results inconsistencies are single-paper reporting audits, recorded as P.reporting reader notes",
   [G1("Reported numbers and units are internally consistent"), G1("Text and Table 1 give different South Korea")]),
 R("textbook", "Design-consistency of survey-weighted Cox estimators for finite-population hazard ratios under a correct propensity model follows Binder (1992) and Lin (2000)",
   [G1("Estimators are consistent for finite-population HRs")]),
 R("textbook", "Design effects of complex designs relative to simple random sampling are standard (Kish 1965)",
   [K("G5", "Simple random sampling design")]),
 R("solved", "Conditional dependence between comparison fields in Fellegi-Sunter linkage: log-linear latent class models (Thibaudeau 1993; Winkler 1993) and Bayesian dependence models",
   [K("G3", "Detectors' errors independent")]),
 R("method cluster only", "Papers share a method (doubly robust estimation, propensity scores, record linkage, small area estimation) but no common narrow gap",
   [K("G6", "Doubly robust / debiased estimators"), K("G6", "Propensity score methods"), K("G6", "Record linkage and entity matching"),
    K("G6", "Small area estimation (area-level Fay-Herriot, unit-level, M-quantile)")]),
]
ARTIFACT = [k.split("|", 1)[1] for k in unc if k.startswith("G4|") and k not in used]
rejected.append(R("method-transfer artifact",
                  "Method and property co-occur across new papers but no anchor states a provable gap for the target papers; most batch A7 questions are template audits (multiplicity, TOST, sensitivity bounds) on POQ survey experiments",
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
