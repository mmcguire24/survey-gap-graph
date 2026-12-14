"""Reclassify the graph's F4 'rejections' of no design effect / no liars by what each diagnostic can implicate."""
import json
rows = [
 # list, diagnostics in graph, what the evidence implicates (our reading), significant?
 ("le-W2020103480 L2", "placebo_split", "DE among direct admitters OR admitters omit the item in the list (liars among admitters); joint with DQ truthfulness", "yes (p=0.021)"),
 ("le-W2020103480 L5", "placebo_split", "same as L2", "yes (p=0.034)"),
 ("le-W2092564267 L1 (KCG97_1)", "design_effect_test", "no design effect ALONE (liars and false confessions cannot create negative type shares); eps_min 0.017", "borderline (eps_min lo95 0)"),
 ("le-W2294293221 L1 (AUT08 turnout)", "design_effect_test, validation", "DE test: DE alone. Validation vs official population: gap -0.066 on nonvoting, z=-0.74: not a rejection", "validation no"),
 ("le-W2294293221 L2 (AUT13 turnout)", "validation", "joint {DE, liars, sample selection}: direct question 0.928 vs official 0.749 shows sample turnout far above population", "yes vs population, confounded"),
 ("le-W2294293221 L3 (AUT13 FPOe)", "validation", "joint {DE (deflation), liars}: under-report 0.133; liars alone need 65% of FPOe voters lying; sample not short of FPOe voters (direct 0.233)", "yes (z=-2.9)"),
 ("le-W2913316735 L1 (RAJ17 abortion)", "design_effect_test, validation vs direct", "DE alone (BI test); vs DQ lower bound liars alone impossible (needs >100% of holders)", "yes"),
 ("le-W3156234285 L1 (KV NZ)", "validation (partition)", "vs validated sample: OVER-report of nonvoting -> liars excluded; needs eps>=0.013 (upward) or FC>=0.040. vs population truth the sign flips (sampling)", "yes (eps q05 0.007)"),
 ("le-W3156234285 L2 (KV London)", "validation (partition)", "vs validated sample: over-report 1 point, eps 0.003, bootstrap q05 0: prevalence not rejected (accuracy is)", "no for prevalence"),
 ("le-W3215582806 L2 (CH zero-prev organ)", "validation vs zero", "over-report 0.096 -> liars excluded; FC>=0.096 or upward DE (mean shift 0.096)", "yes (as reported)"),
 ("le-W7216671835 L3 (LK WTP)", "design_effect_test", "DE alone", "as reported"),
 ("le-W7223667245 L1 (UA bribery)", "design_effect_test", "DE alone", "as reported"),
 ("le-W7223705709 L1 (ES pay sex)", "design_effect_test, placebo_split", "DE alone (BI); placebo: DE or liars among admitters", "as reported"),
]
summary = {
 "no_design_effect": {"graph_count": 13, "implicated_alone_by_data": 6, "implicated_jointly_only": 6, "not_significant": 1},
 "no_liars": {"graph_count": 11, "singled_out": 0, "possible_jointly_with_DE": 3,
              "excluded_by_direction (over-report)": 3, "rejection_was_DE_test_only (cannot implicate liars)": 4,
              "not_significant": 1},
}
json.dump({"rows": rows, "summary": summary}, open("reclassification.json", "w"), indent=1)
for r in rows: print(" | ".join(r))
print(json.dumps(summary, indent=1))
