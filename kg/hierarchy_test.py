"""Test: medium (programme) and wide (direction) gaps built on top of the narrow gap cards."""
import json
R = {r["id"]: r for r in json.load(open("gapcards_ranked.json"))}
G = json.load(open("graph.json"))
g6 = {x["subject"]: len(x["papers"]) for x in G["gaps"] if x["rule"].startswith(("G6", "G8"))}

M = [
 ("M1", "Misclassification transport", "One theorem family: with sensitivity/specificity (or PPV/NPV) known only in intervals, the bias of means, prevalences, regression coefficients and interactions has a common PPV+NPV-1 form with sharp bounds, delivered as one correction calculator.",
  ["GC01", "GC02", "GC17", "GC26", "GC61", "GC15"], 1, "Sharp bounds when misclassification is differential across groups"),
 ("M2", "Selection bounds for published estimates", "A single bounded-odds selection parameter gives sharp intervals for coverage, verification and audit selection, plus the MSE break-even for choosing between biased designs, all computable from published tables.",
  ["GC36", "GC35", "GC52", "GC22", "GC16", "GC09"], 1, "Sharpness after calibration weighting"),
 ("M3", "Operating characteristics of data-quality flags", "Specificity and false-flag rates of common quality flags (straightlining, interviewer-clustered item flags, rater and match rubrics, FDR flagging) derived without ground truth from response models.",
  ["GC03", "GC04", "GC19", "GC33", "GC46"], 2, "PRDS for cross-fitted z-scores; a common latent model across flag types"),
 ("M4", "Inference audit of the survey-methods literature", "One replication audit of recent POQ/JSSAM/JRSS A papers: multiplicity, few-cluster inference, equivalence of nulls, Monte Carlo error and ordinal-scale robustness, from published tables.",
  ["GC18", "GC24", "GC25", "GC32", "GC44"], 0, "None formal; the work is coding and recomputation"),
 ("M5", "Prior- and form-driven identification", "A diagnostic for which reported quantities are identified only by priors or functional form (MNAR GLMs, FNCH, death-only epidemics, spatial disaggregation, cure and policy models), paired with intervals that stay valid there.",
  ["GC30", "GC05", "GC50", "GC54", "GC49", "GC64", "GC06"], 3, "Uniform coverage under weak identification; multivariate FNCH monotonicity; a general prior-sensitivity measure"),
 ("M6", "Bounded reporting distortion", "Sharp intervals for prevalence, latent means and change when answers are distorted by a bounded amount (random answering, DIF, order effects, regression to the mean, aging, PNR), one partial-identification template.",
  ["GC20", "GC21", "GC14", "GC60", "GC37"], 1, "Joint bounds when two distortions act at once"),
 ("M7", "Breakdown values for causal designs", "Breakdown values (how much an assumption must fail to overturn a result) for before-after tests, MSM weighting, exclusion at cutoffs, common shocks and omitted confounders, reported from published estimates.",
  ["GC28", "GC29", "GC56", "GC59", "GC08", "GC62"], 2, "MSM closed form beyond Gaussian; correlation-set optimisation"),
 ("M8", "When model-based variance and utility claims fail", "Counterexamples and corrected formulas for variance, coverage and utility claims of model-based survey estimators (BART double robustness, Rubin's variance, bootstrap MSE, QRI linearisation, CIC, MC rates).",
  ["GC07", "GC38", "GC41", "GC31", "GC51", "GC48"], 2, "Non-vanishing BART bias; tree-imputer variance term"),
 ("M9", "Cost and design rules for fieldwork and pretesting", "Explicit cost-error rules for mail tracking, invitation volume, pretest stopping and item retention, calibrated to reported costs and counts.",
  ["GC10", "GC11", "GC13", "GC12"], 0, "None formal"),
]
W = [
 ("W1", "An error theory for survey data-quality decisions", "Flags, detectors and classifications are used everywhere but their error rates and downstream bias are rarely derived. This is the area GCX5 ('a theory of survey quality flags') pointed at and was rejected as too broad.",
  ["M1", "M3"], ["Classification error of flags, matches and detectors", "Bayes decision theory (PPV, error rates)", "Combining surveys with external data x Testing and decisions under error constraints"]),
 ("W2", "Partial identification as a reporting standard", "Most papers report point estimates under assumptions they cannot check. A direction: every headline estimate comes with the interval implied by a stated, bounded failure of its key assumption.",
  ["M2", "M5", "M6"], ["Partial identification / bounds", "Identifiability", "Sensitivity analysis"]),
 ("W3", "Inferential reliability of the survey-methods literature", "Meta-science for this field: how many published effects, coverage claims and nulls hold up under correct inference.",
  ["M4", "M8"], ["Valid hypothesis tests and multiplicity control", "Nominal interval coverage", "Multiple-testing correction (FWER, FDR)", "Adequate statistical power"]),
 ("W4", "Causal claims from survey and policy data under weak assumptions", "Survey-linked causal designs (cutoffs, before-after, diffusion, weighting) with sensitivity built in rather than added later.",
  ["M7"], ["Sensitivity analysis", "Causal interpretation"]),
 ("W5", "Computation for survey error models", "No paper in our set treats computation for mode, instrument, validity, selection or sensitive-question error. Empty cells may mean low interest, so this needs a check before trusting it.",
  ["M8"], ["Question and instrument design x Computation and approximation", "Selection / coverage x Computation and approximation", "Mode and device effects x Computation and approximation", "Respondent validity x Computation and approximation", "Sensitive questions and disclosure x Computation and approximation"]),
 ("W6", "Economics of fieldwork design", "Fieldwork choices are made on rules of thumb; cost-error models are rare.",
  ["M9", "M2"], ["Optimal design", "Efficiency (MSE) advantage"]),
]
out = {"note": "Test structure, 2026-12-01. Medium = 2-7 narrow cards sharing an assumption or technique, at most 3 open steps, verifiable without new surveys. Wide = direction built from medium gaps and graph-level evidence; must decompose into provable pieces.", "medium": [], "wide": []}
for mid, t, res, cards, lem, lemtxt in M:
    rs = [R[c] for c in cards]
    papers = set().union(*[set(r["papers"]) for r in rs])
    out["medium"].append(dict(id=mid, title=t, result=res, cards=cards, open_steps=lem, open_steps_text=lemtxt,
        papers=len(papers), best_value=max(r["value"] for r in rs), mean_value=round(sum(r["value"] for r in rs)/len(rs), 1),
        tiers="".join(sorted(r["tier"] for r in rs)), kinds=sorted({r["kinds"][0] for r in rs})))
mm = {m["id"]: m for m in out["medium"]}
for wid, t, why, meds, ev in W:
    cards = sorted({c for m in meds for c in mm[m]["cards"]})
    papers = set().union(*[set(R[c]["papers"]) for c in cards])
    out["wide"].append(dict(id=wid, title=t, why=why, medium=meds, cards=cards, papers=len(papers),
        evidence=[dict(subject=e, papers=g6.get(e)) for e in ev]))
json.dump(out, open("gapcards/hierarchy_test.json", "w"), indent=1)
for m in out["medium"]: print(m["id"], m["papers"], m["best_value"], m["mean_value"], m["tiers"], m["open_steps"], m["kinds"])
for w in out["wide"]: print(w["id"], w["papers"], len(w["cards"]), [(e["subject"][:30], e["papers"]) for e in w["evidence"]])
print(len(json.load(open('encodings/'+'poq-nfag003.json'))) )
