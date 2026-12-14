"""Writes ideas.json from the result files of the d1-d4 scripts (run those first).  python make_ideas.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
ld = lambda f: json.load(open(os.path.join(H, f)))
r1, r1f, r2, r2c, r3, r3f, r4 = (ld(f) for f in ("d1_results.json", "d1_free_results.json", "d2_results.json",
    "d2_correlated_results.json", "d3_results.json", "d3_frontier_results.json", "d4_results.json"))
syn = {o["scenario"]: o for o in r1["synthetic"]}
s0, sd = syn["no design effect, 5% liars"], syn["topic-driven deflation 4%, 5% liars"]
mc = r1["monte_carlo"]["topic-driven deflation 4%, 5% liars"]
w = lambda b: None if b is None else round(b[1] - b[0], 3)
rb = lambda b: None if b is None else [round(b[0], 3), round(b[1], 3)]

ideas = [
 {"id": "DES1", "title": "Mirror arm: a second treated list with the negated sensitive item ('I did NOT do X')",
  "angle": "new arm", "tag": "extend",
  "statement": "Add (or substitute for the control arm) a treated arm whose sensitive item is the negation. Because the "
   "sensitive topic is on both treated lists, a design effect that the topic causes is shared, and E[T+] + E[T-] = 2E[y1] + 1 "
   "identifies the control-item mean under treatment. The reported share (muP - muM + 1)/2 is then free of the design "
   "effect, and the identified set shrinks from width ~J*eps-type terms to the liar term only. The difference "
   "is invariant to whether liars behave consistently across framings. Two arms (T+, T-) suffice; a control arm adds a "
   "mean design-effect test.",
  "formal": "Types (y0, yP, yM, z, wP, wM). C observes y0; T+ observes yP + (z XOR wP); T- observes yM + 1 - (z XOR wM). "
   "Constraints: P(yP!=y0)<=eps, P(yM!=y0)<=eps; framing invariance P(yP!=yM)<=kappa (kappa=2eps is implied, so "
   "kappa<2eps is the only new assumption); no false confessions; P(z=1,w=1)<=delta P(z=1) per arm; optional wP=wM. "
   "Estimand pi=P(z=1). Closed form at kappa=0: pi in [Es, Es/(1-delta)], Es=(muP-muM+1)/2.",
  "test": {"scripts": ["d1_mirror.py", "d1_free.py", "mlp.py"],
           "dgp": "J=4 independent control items p=(.2,.4,.6,.8), pi=0.3 independent of controls; 5% of holders omit the "
                  "item in both framings; topic-driven deflation: 4% of everyone lower the control count by 1 when the "
                  "sensitive topic is on the list (both framings, not the placebo list). Real-list-calibrated: for each "
                  "of 31 lists a type distribution that reproduces its counts exactly (midpoint of the engine's extreme "
                  "solutions at eps=max(.05, eps_min+.01), delta=.1), mirror arm generated with yM=y1, consistent liars. "
                  "Finite samples: N=1500 total, 200 replications, plug-in bounds with eps and kappa raised to the "
                  "sample minimum when the sample refutes them."},
  "numbers": {
   "synthetic_no_DE_width": {"standard": w(s0["standard"]), "mirror_k0": w(s0["mirror3_k0.0"]),
       "mirror_k0.02": w(s0["mirror3_k0.02"]), "mirror_k0.05": w(s0["mirror3_k0.05"]),
       "mirror_k0.10_no_extra_assumption": w(r1f["no design effect, 5% liars"]["0.1"])},
   "synthetic_deflation_width": {"standard": w(sd["standard"]), "mirror_k0": w(sd["mirror3_k0.0"]),
       "mirror_k0.10_no_extra_assumption": w(r1f["deflation 4%, 5% liars"]["0.1"])},
   "width_slope_per_unit_kappa_approx": 4.1, "standard_width_slope_per_unit_eps_approx": 7.2,
   "two_arm_mirror_equals_three_arm_at_kappa0": True,
   "inconsistent_liars_change_bounds": False,
   "real_31_lists_median_width": {"standard": round(r1["real_summary"]["median_width_standard"], 3),
       "mirror_k0": round(r1["real_summary"]["median_width_mirror_k0"], 3),
       "mirror_k0.02": round(r1["real_summary"]["median_width_mirror_k0.02"], 3),
       "median_ratio_k0": round(r1["real_summary"]["median_ratio_k0"], 3),
       "median_ratio_k0.02": round(r1["real_summary"]["median_ratio_k0.02"], 3)},
   "finite_sample_N1500_deflation": {"standard_mean_width": round(mc["standard"]["width_mean"], 3),
       "mirror2_mean_width": round(mc["mirror2"]["width_mean"], 3), "mirror3_mean_width": round(mc["mirror3"]["width_mean"], 3),
       "mirror2_plugin_covers_pi": mc["mirror2"]["covers_pi"], "mirror3_plugin_covers_pi": round(mc["mirror3"]["covers_pi"], 2),
       "mirror3_sample_feasible_share": mc["mirror3"]["feasible"],
       "sd_DiM": round(mc["sd_dim"], 4), "sd_mirror_estimator": round(mc["sd_mirror_est"], 4),
       "mean_DiM": round(mc["mean_dim"], 3), "mean_mirror_estimator": round(mc["mean_mirror_est"], 3),
       "target_reported_share": 0.285, "pi": 0.3},
   "mean_design_effect_test_power_N1500": round(r1f["de_test"]["power_5pct"], 3)},
  "results_text": "Under framing invariance (kappa=0) the width falls from 0.39 to 0.03 (synthetic) and the median over 31 "
   "real-list-calibrated populations from 0.304 to 0.029; with 2 points of framing slack (kappa=0.02) to 0.10-0.12. With no "
   "assumption beyond the standard one (kappa=2eps) the gain is data-dependent: none in the no-design-effect population, "
   "18% (0.379 to 0.310) under deflation. Finite samples (N=1500): the two-arm mirror design (no control arm) gives mean "
   "plug-in width 0.126 vs 0.366, and its point estimator has SD 0.027 vs 0.050 for the difference in means (variance "
   "ratio 0.29) and is not pulled down by the deflation (0.287 vs 0.243; target reported share 0.285). The three-arm "
   "plug-in is fragile (7% of samples refute eps, plug-in covers pi in 88%). The mean design-effect test has only 12% power "
   "for a 4% deflation at N=1500.",
  "prior_work": {"searches": ["OpenAlex semantic: list experiment negated/reversed sensitive item two treatment lists",
     "OpenAlex semantic: item count technique sensitive item and its complement",
     "web: list experiment mirror/reversed sensitive item 'did not' two treatment groups",
     "web: list experiment negated sensitive item affirmative and negative version",
     "web + fetch: Hussain, Shah & Shabbir 2012; Quatember 2023 (METRON) full texts"],
   "closest": ["Warner 1965 randomized response (asks A or its complement A^c; the complement device, not in a list)",
     "Hussain, Shah & Shabbir 2012, Revista Colombiana de Estadistica 35(1) (single-sample ICT with known-prevalence items; no complement)",
     "Quatember 2023, METRON 81 (efficient ICTs with one or two lists; reviews DL, SSC; no complement design)",
     "Petroczi et al. 2011 single sample count; Droitcour et al. 1991 / Glynn 2013 double list",
     "Riambau & Ostwald 2021 placebo items; Agerberg & Tannenberg 2021 mixed control list"],
   "status": "not found: no list-experiment paper found that randomises a negated version of the sensitive item as a "
     "second treated arm or uses it to cancel design effects; the complement trick exists in randomized response."},
  "paper_claim": "A negated-item treated arm identifies the prevalence of reported holders whatever topic-driven design "
   "effect the sensitive item causes, cutting sharp-bound width by about 90% under framing invariance and the sampling "
   "variance of the point estimate by about 70%, and it replaces the control arm.",
  "main_risk": "Negated items cause misresponse (Weijters & Baumgartner 2012: reversed/negated item bias); the framing "
   "may change the design effect (kappa > 0) or what respondents find sensitive; 'did not' may read as a different "
   "statement (e.g., for non-voters). The gain is entirely an assumption on kappa; kappa is untestable from these arms. "
   "Needs a field pilot.",
  "verdict": "survives", "verdict_reason": "Largest gain of the five, a clean closed form, a cheap design change, and no prior list-experiment version found; plausibility of kappa near 0 must be shown in the field."},

 {"id": "DES2", "title": "Double list experiment under design effects and liars, with the within-person joint counts",
  "angle": "multiple lists", "tag": "extend",
  "statement": "Sharp bounds for the double list design when the sensitive item can move control answers and holders can "
   "lie, using the within-person joint distribution of the two list counts and modelling the order of lists (list B in "
   "arm 1 is an 'exposed control', answered after the sensitive item appeared in list A).",
  "formal": "Types (a0, a1, bx, b1, z, w). Arm 1 observes the joint of (a1 + s, bx), arm 2 the joint of (a0, b1 + s), s = z XOR w. "
   "P(a1!=a0)<=eps (classic design effect on A); P(b1!=bx)<=kappa (B with S vs B after S elsewhere); no false confessions; liar cap delta.",
  "test": {"scripts": ["d2_double_list.py", "d2_correlated.py"],
           "dgp": "A items p=(.3,.5,.7), B items p=(.4,.5,.6), independent; pi=0.3; 5% liars; 4% deflation by 1 when S is on "
                  "the list, spilling to the later list B (spill) or not (no spill); supplement with a latent class making "
                  "A, B and the trait correlated."},
  "numbers": {"single_list_A_width": w(r2[0]["single_list_A"]),
     "DL_kappa_eps_margins": w(r2[0]["DL_kappa0.05_margins"]), "DL_kappa_eps_joint": w(r2[0]["DL_kappa0.05_joint"]),
     "DL_kappa0.02_joint": w(r2[0]["DL_kappa0.02_joint"]), "DL_kappa0_joint": w(r2[0]["DL_kappa0.0_joint"]),
     "no_spill_kappa0_bounds": rb(r2[2]["DL_kappa0.0_joint"]), "pi": 0.3,
     "strong_correlation_kappa_eps": {"single": w(r2c[0]["single_list_A"]), "margins": w(r2c[0]["kappa0.05_margins"]),
                                      "joint": w(r2c[0]["kappa0.05_joint"])}},
  "results_text": "The joint distribution adds nothing in the independent-list populations (identical widths to 3 decimals) "
   "and cuts width only 6% (0.259 to 0.243) under a strong latent class. Agnostic DL (kappa=eps) is 0.297 vs 0.313 for one "
   "list. The large gains (0.158 at kappa=0.02, 0.032 at kappa=0) come from the exposed-control comparison on list B, "
   "which is the mirror logic in disguise, and it is valid only if the design effect spills to the later list: without "
   "spill, kappa=0 gives [0.250, 0.278], excluding pi=0.30.",
  "prior_work": {"searches": ["OpenAlex semantic: double list experiment assumptions test validity design effect order effects",
     "web: list experiment negated sensitive item double list"],
   "closest": ["Droitcour et al. 1991 (double list)", "Glynn 2013 POQ (double list, negatively correlated controls)",
     "Diaz 2023 JEPS, Assessing the validity of prevalence estimates in double list experiments"],
   "status": "partly done: DL assumptions are tested by Diaz 2023; sharp LP bounds under eps/delta with order-aware types not found."},
  "paper_claim": "Within-person joint counts of a double list carry almost no identifying information about prevalence "
   "under design effects; the double list's robustness comes from an order-dependent exposed-control comparison.",
  "main_risk": "Conclusion shown for a few DGPs only; a structured assumption on the cross-list correlation (e.g. independence of "
   "A and B) could make the joint informative.",
  "verdict": "weak", "verdict_reason": "Mainly a negative result (the joint is nearly useless); the positive part duplicates DES1 with an order assumption that is less plausible."},

 {"id": "DES3", "title": "Choosing control items on a robustness-privacy frontier",
  "angle": "optimal control-item choice from the engine's bounds", "tag": "extend",
  "statement": "Under a TV design effect, moved respondents can carry their count from the bottom of the control "
   "distribution to J or from the top to 0, so the eps-part of the width scales roughly with J plus the spread of the "
   "tails. Concentrated (negatively correlated) control counts and short lists narrow the sharp bounds, but the same "
   "property makes the treated count more revealing. Choose control items by minimising the engine's width under a "
   "privacy budget I(Z; Y_treated).",
  "formal": "For candidate control lists with count distribution q0 (pilot or registry data) and target prevalence guess pi: "
   "minimise width of [mu1 - m_max(eps), (mu1 - m_min(eps))/(1-delta)] computed by the engine on the implied (q0, q1), "
   "subject to I(Z;Y1) <= m bits (and floor+ceiling share <= c).",
  "test": {"scripts": ["d3_control_design.py", "d3_frontier.py"],
           "dgp": "pi=0.3 independent of controls, no true design effect or liars; bounds at eps=0.05, delta=0.1. "
                  "One-parameter dispersion family (binomial mixed with mid-point mass or with 0/J mass), J=2..6. Pool of 8 "
                  "items (two mutually exclusive pairs, a correlated triple, one independent), all 70 four-item lists. "
                  "Real lists: slope of the width in eps above eps_min."},
  "numbers": {"J4_independent_width": 0.417, "J4_concentrated_width": 0.26, "J3_vs_J6_independent": [0.338, 0.534],
     "pool_corr_width_privacy_loss": round(r3["c"]["corr_width_mi"], 2),
     "pool_best_floorceiling_ok": {"items": r3["c"]["best_ok"]["items"], "width": round(r3["c"]["best_ok"]["width"], 3),
                                   "mi_bits": round(r3["c"]["best_ok"]["mi_bits"], 3)},
     "pool_median_width": round(r3["c"]["median_width_all"], 3), "mi_bits_independent_J4": round(r3["c"]["mi_ref_binomial4"], 3),
     "frontier_width_at_MI_le_0.20": r3f["frontier"]["0.2"],
     "real_lists_slope_range": [round(x, 2) for x in r3["b_summary"]["slope_range"]],
     "real_corr_slope_tail_predictor": round(r3["b_summary"]["corr_slope_tail"], 2),
     "real_corr_slope_J": round(r3["b_summary"]["corr_slope_J"], 2)},
  "results_text": "At J=4 a concentrated count cuts width 38% (0.417 to 0.260); J=3 vs J=6 is 0.338 vs 0.534. But across the "
   "70 pool lists width and privacy loss correlate -0.90: the narrowest list meeting a floor+ceiling cap (two exclusive pairs) "
   "has a constant count, so the treated answer reveals the trait (0.647 bits vs 0.144 for four independent items). At a "
   "fixed privacy budget the shortest feasible list wins (budget 0.20 bits: J=3 0.334, J=4 0.404, J=5 0.419, J=6 0.502). "
   "On the 31 real lists the width grows 2.9 to 7.2 per unit eps; the tail predictor explains it only partly (r=0.49).",
  "prior_work": {"searches": ["web: list experiment choosing control items trade-off privacy bias negatively correlated design effects",
     "OpenAlex (budget exhausted mid-way); web result: Agerberg & Tannenberg 2021"],
   "closest": ["Glynn 2013 POQ (negatively correlated control items for variance and ceiling effects)",
     "Blair & Imai 2012 (design advice on ceiling/floor)", "Agerberg & Tannenberg 2021 Research & Politics (choosing the control list design under measurement error)",
     "Ahlquist 2018 Political Analysis (list design and non-strategic error)"],
   "status": "partly done: control-list choice is discussed for variance, ceiling effects and inattention; choice by "
     "identified-set width under design effects, and the explicit width-privacy frontier, not found."},
  "paper_claim": "Robustness of list estimates to design effects is bought with privacy: the control list that narrows the "
   "sharp bounds is the one that makes answers more revealing, and at a fixed disclosure budget shorter lists dominate.",
  "main_risk": "Privacy measured by mutual information is a proxy for what drives lying; the frontier uses one-parameter "
   "families and a trait independent of controls; liars may rise as privacy falls, which the fixed delta ignores.",
  "verdict": "survives", "verdict_reason": "Useful, computable design criterion with a clear trade-off; modest novelty (a new rationale for a known design choice)."},

 {"id": "DES4", "title": "Benchmark arm: a known-prevalence sensitive item on the same control list to calibrate design effect and lying",
  "angle": "known-prevalence item", "tag": "import",
  "statement": "Add an arm whose sensitive item V has a prevalence known from records (a referendum share, validated "
   "turnout). Its arm calibrates the design effect and the liar rate; the target item is assumed to share them up to slack "
   "(kappa for the design effect, tau for the liar rate). Imports calibration against reference standards from measurement.",
  "formal": "Types (y0, yT, yV, zT, wT, zV, wV). Arms C: y0; T: yT + (zT XOR wT); V: yV + (zV XOR wV). P(zV=1)=pV; "
   "P(yT!=y0)<=eps, P(yV!=y0)<=eps; P(yT!=yV)<=kappa; P(zV=1,wV=1)=lam pV, (lam-tau)P(zT=1) <= P(zT=1,wT=1) <= min(lam+tau,delta)P(zT=1); "
   "union of LP bounds over a grid of lam in [0, delta].",
  "test": {"scripts": ["d4_benchmark.py"],
           "dgp": "J=4 items p=(.2,.4,.6,.8); target pi=0.3; benchmark pV=0.5 (or 0.1), independent; 4% common deflation; liars 10% "
                  "in both (or 5% in V). Bounds at eps=0.05, delta=0.15. Real: Mississippi 2011 (RIS16) with its official share."},
  "numbers": {"standard_width": w(r4["synthetic"][0]["standard"]),
     "bench_k0_t0": w(r4["synthetic"][0]["bench_k0.0_t0.0"]), "bench_k0_t0.05": w(r4["synthetic"][0]["bench_k0.0_t0.05"]),
     "bench_k0.02_t0.02": w(r4["synthetic"][0]["bench_k0.02_t0.02"]), "bench_k0.05_t0.05": w(r4["synthetic"][0]["bench_k0.05_t0.05"]),
     "liar_transfer_off_tau0_bounds": rb(r4["synthetic"][1]["bench_k0.0_t0.0"]),
     "liar_transfer_off_tau0.05_bounds": rb(r4["synthetic"][1]["bench_k0.0_t0.05"]),
     "rare_benchmark_pV0.1_k0_t0": w(r4["synthetic"][2]["bench_k0.0_t0.0"]),
     "mississippi_eps_needed_by_delta": {str(x["delta"]): round(x["eps_needed"], 4) for x in r4["mississippi"]["rows"]}},
  "results_text": "With exact transfer the width falls from 0.404 to 0.032, and to 0.065 with 5 points of liar-rate slack; it "
   "also narrows the liar part, which DES1 cannot. A design-effect slack of 0.02 already leaves 0.22, and kappa=eps leaves no "
   "gain. If liar rates differ by 0.05 and tau=0, the bounds [0.259, 0.295] exclude 0.30; tau=0.05 restores coverage. "
   "Mississippi as a benchmark: the official NO share needs a design effect of at least 5.9% of respondents with no liars, "
   "4.2% at delta=0.1, and 3.06% (eps_min) once delta>=0.2, so any other item on that list needs eps of that order.",
  "prior_work": {"searches": ["OpenAlex semantic: list experiment validation item with known prevalence to calibrate bias",
     "web: list experiment known prevalence sensitive item benchmark calibrate misreporting"],
   "closest": ["Chou, Imai & Rosenfeld 2020 Sociological Methods & Research (auxiliary aggregate truth for the same item)",
     "Rosenfeld, Imai & Shapiro 2016 AJPS (validation against referendum results)",
     "Moshagen et al. 2013 Experimental Psychology (experimental validation with known prevalence)"],
   "status": "partly done: known truths are used to validate methods or sharpen the same item's estimate; a benchmark arm "
     "whose calibrated design effect and liar rate are transferred, with explicit slack, to another item was not found."},
  "paper_claim": "A benchmark arm turns the unidentified (eps, delta) into calibrated quantities, and the transfer slack "
   "(kappa, tau) is the honest sensitivity parameter.",
  "main_risk": "Credible benchmarks of similar sensitivity are rare; design effects are item-specific, and kappa of a "
   "few points erases the gain.",
  "verdict": "survives", "verdict_reason": "Large gain under tight transfer, and the only design here that calibrates lying, but it is fragile to the design-effect transfer slack; conditional on a credible benchmark."},

 {"id": "DES5", "title": "Placebo-item arm as a design-effect calibrator: silent failure under topic-driven design effects",
  "angle": "placebo arm (comparator for DES1)", "tag": "fill",
  "statement": "Encode the placebo arm (Riambau & Ostwald 2021: control list plus a necessarily false item) in the LP with "
   "transfer P(yP != yL) <= kappa. The placebo arm identifies the list-length part of a design effect only.",
  "formal": "Types (y0, yP, yL, z, w); arms C: y0, T: yP + (z XOR w), placebo: yL; P(yP!=y0)<=eps, P(yL!=y0)<=eps, P(yP!=yL)<=kappa.",
  "test": {"scripts": ["d1_mirror.py"], "dgp": "As DES1; the placebo list has no design effect, the sensitive lists have 4% topic-driven deflation."},
  "numbers": {"no_DE_width_k0": w(s0["placebo_k0.0"]), "no_DE_width_k0.02": w(s0["placebo_k0.02"]),
     "mirror_k0.02_for_comparison": w(s0["mirror3_k0.02"]),
     "deflation_k0_bounds": rb(sd["placebo_k0.0"]), "deflation_kappa_min": sd["placebo_kappa_min"], "pi": 0.3},
  "results_text": "When the design effect is a length effect the placebo arm matches the mirror at kappa=0 (width 0.032), but "
   "at kappa=0.02 it is wider (0.191 vs 0.116). Under topic-driven deflation the placebo arm sees nothing, the data do not "
   "refute the transfer (smallest consistent kappa = 0), and the bounds [0.247, 0.274] exclude pi=0.30.",
  "prior_work": {"searches": ["OpenAlex semantic (as DES2) returned Riambau & Ostwald 2020/2021", "web (as DES3) returned Agerberg & Tannenberg 2021"],
   "closest": ["Riambau & Ostwald 2021 PSRM placebo statements", "Agerberg & Tannenberg 2021 (placebo does not remove inattention bias)",
     "Kiewiet de Jonge & Nickerson 2014"],
   "status": "done (placebo design known); the LP transfer analysis and the silent-failure example are new but small."},
  "paper_claim": "Placebo items calibrate only length effects; when the sensitive topic itself moves control answers, the "
   "placebo transfer is untestable and silently biased, which a topic-matched comparison arm (DES1) avoids.",
  "main_risk": "Depends on topic-driven rather than length-driven design effects being common; that is an empirical question.",
  "verdict": "weak", "verdict_reason": "Known design; value is as a cautionary comparator for DES1."}
]
json.dump(ideas, open(os.path.join(H, "ideas.json"), "w"), indent=1)
print("wrote", len(ideas), "ideas")
