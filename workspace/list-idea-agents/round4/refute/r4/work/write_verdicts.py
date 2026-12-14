import json
W = "refute/r4/work/"
v = {
 "refuter": "r4",
 "known_answer_tests": [
  {"test": "Blair-Imai shares: listlp.type_ranges(d, blair_imai()) == blair_imai_shares(d) == hand formula", "lists": ["AALL1", "HM09", "BIL14", "ACCG15_1"],
   "result": "pass (max diff 1.4e-16); RIS16 refutes Blair-Imai (min share -0.031), so it has no ranges", "script": W + "k1_known_answer.py run 20261213T212544840713Z-0cf310ac"},
  {"test": "Li 2019 engine vs hand formula lambda = 1 - q1(J+1)/q0(J), upper = sum_y min(t_y/(1-lambda), q0(y)), lower = DiM",
   "lists": ["HM09", "FGMR16_2", "BIL14"], "result": "pass (lambda and both bounds equal to 1e-15). Keeps NoDesignEffect and NoFalseConfessions; liars relaxed with no design effect, so the held-out joint relaxation is not touched",
   "script": W + "k1_known_answer.py run 20261213T212544840713Z-0cf310ac"},
  {"test": "Li 2019 on bounds/data/m15_summary.csv via bounds/validate.py", "result": "not run: neither m15_summary.csv nor validate.py exists in sandbox/bounds (only data/lists.json)"},
  {"test": "coding: engine load of 'no' lists equals hand mirror; DiM(RIS16) + DiM(RIS16_yes) = 1", "lists": ["HM09", "MPY14_1", "MPY14_2", "RIS16", "RIS16_yes"],
   "result": "pass (mirror diff 0; sum 1.0). All assumptions here are written in engine coordinates (target = sensitive answer)", "script": W + "k1_known_answer.py run 20261213T212544840713Z-0cf310ac"},
  {"test": "BCM 2020 Table 4", "result": "not used by b4; not run"}
 ],
 "ideas": [
  {"id": "b4-OT1", "verdict": "survives",
   "headlines": [
    {"text": "Closed-form W1-budget bounds and W1min match the engine LP (31 datasets, 400 random instances, infeasible just below W1min; one-item and W1+Disp(k) closed forms match)",
     "implication_tested": "If the closed form is sharp, an LP over couplings of (Y0, Y1, Z) with treated report Y1 + Z and cost |Y1 - Y0| <= w, written without listlp or otlib, gives the same interval and emptiness at every w, for every J; and its minimum cost equals (W1(q0,q1) + W1(q0+1,q1) - 1)/2 and the sum of negative Blair-Imai shares.",
     "test": "r4 coupling LP vs the formula typed from ideas.json: 31 datasets x 7 budgets (W1min + 0..2); 600 random laws J = 1..6 (Dirichlet 0.3/0.7/2, a third near BI-consistent) x 5 budgets incl. w = 0, W1min and W1min - 0.01; 24 edge cases (pi = 0, pi = 1, point masses, empty cells)",
     "verdict": "survives",
     "reason": "Max diff 3e-10 on data, 1e-10 on edge cases; random: 1 feasibility mismatch and max diff 2.8e-8, all at w = W1min exactly on laws with a cell below 1e-7 (HiGHS tolerance, not the formula). W1min three ways agree to 3e-15; empty just below W1min in 456 of 456; 17 of 31 have W1min = 0.",
     "corrected": None, "script": W + "o1_closed_vs_lp.py run 20261213T212712788602Z-da99d564"},
    {"text": "At w = eta = W1min + 0.05 the W1 bounds equal the mean-shift bounds on 20 of 31 datasets, narrower on 11 (mean width 0.096 vs 0.104); 17 of 31 have W1min = 0, 1 has V_up > 0",
     "implication_tested": "If true (and proved for BI-consistent data), the r4 LP with |E[Y1-Y0]| <= w gives the same interval on every dataset with W1min = 0, and elsewhere the W1 lower end sits 2 V_dn above and the upper end 2 V_up below the mean-shift ends when unclipped; budgets on both sides are items per respondent.",
     "test": "r4 coupling LP, slacks 0.01-0.10; compare.implies (J = 3, 4): W1(b) => Mean(b) true, Mean(b) => W1(b) false",
     "verdict": "survives",
     "reason": "Reproduced 18/19/20/22 of 31 equal, mean widths 0.0958 vs 0.1037, no BI-consistent dataset unequal, shift = 2V to 1e-9. Units consistent. Caveat: the 11 'narrower' datasets are the ones with negative plug-in shares, which the Bonferroni test cannot tell from noise (1 of 31 rejects), so the count is a point-estimate fact, not a population one.",
     "corrected": None, "script": W + "o2_mean_tv.py run 20261213T212805024034Z-d0afc4c2; c1_compare_units.py run 20261213T213212918503Z-4ec6eb50"},
    {"text": "TV(eps) intervals are a median 2.8 times (2.2-4.7) as wide as one-item TV(eps) intervals; one-item = W1(eps) = k^2 on 31 of 31; placebo median 3.3 (2.1-9.9), so the ratio comes from the TV restriction itself, not from the lists",
     "implication_tested": "(a) If true, the r4 LP reproduces the ratio and the one-item = W1(eps) equality. (b) If the ratio is a property of the TV restriction and not of the lists, it is stable across count laws other than these lists' control laws. (c) If 'bounded above by about J for small eps' holds, no ratio exceeds J at small slack. (d) A TV(eps) vs W1(eps) comparison at the same number must pass units.same_scale.",
     "test": "o2 (31 datasets, 4 slacks, Disp(2) share, W1 budget with the same width as TV(eps)); o3 random no-design-effect laws J = 3, 4; independent placebo splits (r2); units.same_scale; compare.implies",
     "verdict": "survives_corrected",
     "reason": "(a) Reproduced: median 2.82 (2.22-4.73), one-item = W1(eps) and k^2 = W1 on 31 of 31; Disp(2) keeps a median 70% of the TV width, so 'two or more items' is right. (b) Fails: random laws give medians 1.66-3.72 depending on spread and J (10-90%: 1.05-4.0); the placebo splits reuse the lists' own control laws, so they cannot separate restriction from lists. (c) Fails: 12 of 31 datasets exceed J at slack 0.01 (max 11.5, J = 4), 37 of 93 placebo splits at 0.05 (max 9.9). (d) TV(eps) vs one-item TV(eps) is unit-consistent (both shares of respondents); TV(eps) vs W1(eps) is not (UnitError: share of respondents vs items per respondent). Unit-consistent form: TV(eps) is as wide as W1(2.8 eps) (median; range 2.1-4.0), with W1(b) in TV(b) in W1(J b).",
     "corrected": "At eps = max(TVmin, W1min) + 0.05 (a share of respondents), TV(eps) intervals are a median 2.8 times (2.2-4.7) as wide as TV(eps) intervals in which every mover moves one item; equivalently TV(eps) is as wide as a W1 budget of about 2.8 eps items per respondent. The ratio depends on the count laws (1.7-3.7 on random laws) and is not bounded by J near the minimum.",
     "script": W + "o2_mean_tv.py run 20261213T212805024034Z-d0afc4c2; o3_ratio_random.py run 20261213T213223991381Z-54bacb9a; r2_placebo_indep.py run 20261213T213140744067Z-7eb5a335; c1_compare_units.py run 20261213T213212918503Z-4ec6eb50"}
   ],
   "flip_numbers": [
    {"statement": "Median TV(eps)/one-item TV(eps) width ratio on random no-design-effect laws (type shares Dirichlet(0.3), J = 3), eps = max(TVmin, W1min) + 0.05, NoLiars + NoFalseConfessions",
     "expected": 1.66, "flips": "the clause 'a property of the TV restriction, not of these lists' (data median 2.8)", "script": W + "o3_ratio_random.py (key J3_a0.3.median)"},
    {"statement": "Datasets whose TV/one-item ratio exceeds J at slack 0.01", "expected": "12 of 31 (max 11.5)", "flips": "closed_form_attempt 'bounded above by about J for small eps'", "script": W + "o2_mean_tv.py (slack_0.01.ratio_tv_over_d1.n_above_J)"}
   ]},
  {"id": "b4-RB1", "verdict": "survives_with_one_headline_refuted",
   "headlines": [
    {"text": "GK 95% robust credible region pooled coverage 0.82 / 0.89 / 0.90 at w = 0 / 0.02 / 0.05 on kinked DGMs; GLYNN13 0.36 at 0.02, AMJ14_2 0.015 at 0; Bonferroni >= 0.995 at width 0.38 vs 0.21",
     "implication_tested": "If true, an independent GK implementation (own Dirichlet(n + 1/2) draws, exact shortest region by sorted scan, truth from the r4 LP on the K DGM) gives the same coverages within Monte Carlo error.",
     "test": "r1_gk.py, 31 datasets x 200 reps x R = 1000, K DGM",
     "verdict": "survives_corrected",
     "reason": "Reproduced 0.816 / 0.885 / 0.901, GLYNN13 0.355, AMJ14_2 0.010. Corrections: (1) 'where real lists sit' is built into the K DGM, which puts exact zeros where plug-in shares are negative; the data cannot tell a zero from a share about 1 SE above 0 (Bonferroni rejects 1 of 31), and the I DGM covers 0.92-0.94. (2) The loss also appears with no exact zero (BIL14, smallest share 0.001: 0.525 at w = 0). (3) Equal nominal level only; Bonferroni's actual coverage is >= 0.995, so the width ratio is not an efficiency comparison. (4) 14, not 15, datasets have an interior (kink) zero: ACCG15_1's zero is pi(0,0) = q1(0), an edge share with no kink.",
     "corrected": "On DGMs that set the negative plug-in shares to exactly 0, GK coverage is 0.82 / 0.89 / 0.90 (as low as 0.01-0.36 per list); whether real lists sit there is not identified by the data.",
     "script": W + "r1_gk.py run 20261213T212958678141Z-f0080a37"},
    {"text": "With w = 0, posterior P(set empty) > 0.95 occurs in 0.06, 0.23, 0.42 of samples for lists with 1, 2, 3 zero type shares, against P(Gamma(m,1) > log 20) = 0.05, 0.20, 0.42; pooled 0.082 vs 0.004 for Bonferroni",
     "implication_tested": "If the false-alarm rate follows P(Gamma(m,1) > log 20), each list's rate is close to the formula for its own m (not only the average over lists with that m), including m = 0 (formula 0) and placebo splits (m = J).",
     "test": "r1_gk.py: 1000 reps per dataset (SE about 0.015), m counted as interior zero shares; placebo splits by J (r1, r2)",
     "verdict": "refuted",
     "reason": "Per list the rate is not a function of m: m = 3: AMJ14_1 0.623 and AMJ14_2 0.281 vs 0.424 (both > 9 SE off; b4's own run 0.585 and 0.245); m = 1: 0.041-0.184 vs 0.05; m = 0: up to 0.154 vs 0. 14 of 31 lists are > 3 SE from the formula. Placebo splits (m = J): 0.28 / 0.33 at J = 3 / 4 vs 0.42 / 0.65. The pooled-by-m match comes from averaging two lists per m, and b4's m = 1 group includes ACCG15_1 (edge zero, rate 0.002); with interior zeros the m = 1 pooled rate is 0.075. Pooled 0.089 vs 0.005 (Bonferroni) reproduces.",
     "corrected": "With no design effect, the rule 'posterior P(design effect needed) > 0.95' fires in 8.9% of samples pooled (0-62% by list) against 0.5% for a Bonferroni type-share test; the rate grows with the number of zero or near-zero shares but has no closed form in m (correlated and near-zero shares).",
     "script": W + "r1_gk.py run 20261213T212958678141Z-f0080a37 (false_alarm.json, summary.false_alarm_by_m); r2_placebo_indep.py run 20261213T213140744067Z-7eb5a335"},
    {"text": "On the real data GK's posterior P(design effect needed) > 0.95 on 6 of 31 datasets (median 0.60) and on 30% of 155 placebo splits; Bonferroni rejects 1 of 31 (RIS16) and 5.8% of placebos",
     "implication_tested": "(a) Numbers reproduce. (b) If the comparator is at equal level, the two rules have the same false-alarm rate on placebo data. (c) The 155 placebo splits are independent draws from the null, so rates on them are null rates.",
     "test": "r1_gk.py (real, R = 4000; placebo seeds 100-104); r2_placebo_indep.py: rates by seed, 620 independent splits (SeedSequence per dataset and rep), GK threshold calibrated to the placebo rate",
     "verdict": "survives_corrected",
     "reason": "(a) Reproduced 6 of 31 (AMJ14_1, AMJ14_2, CRAN_mexico, GLYNN13, KCG97_1, RIS16), median 0.60, 30.3%, RIS16, 5.8%. (b) Not equal level: 30% vs 5.8% null rates. At the threshold giving GK a 5% placebo rate (0.9978) GK flags 1 of 31 (RIS16), the same as Bonferroni; at Bonferroni's own rate, 0 of 31. The 6-vs-1 gap is the level, not information. (c) artefact_check.placebo_split shuffles with default_rng(seed), and one seed skews every list's split the same way (seed 102: first half lower in 27 of 31 lists; seed 101: higher in 24). Bonferroni's 5.8% is 26% at seed 100 and 0% at seeds 102-104; on 620 independent splits it is 2.4%; GK stays 30.5%.",
     "corrected": "GK flags 6 of 31 datasets at 0.95, but its placebo false-alarm rate is 30% (independent splits) against 2.4% for the Bonferroni test; at equal placebo rate (5%) GK flags 1 of 31 (RIS16), as Bonferroni does.",
     "script": W + "r1_gk.py run 20261213T212958678141Z-f0080a37; r2_placebo_indep.py run 20261213T213140744067Z-7eb5a335"}
   ],
   "flip_numbers": [
    {"statement": "K DGM (Blair-Imai projection of AMJ14_1, negative shares set to 0, renormalised; fielded arm sizes), w = 0: share of 1000 samples whose Dirichlet(n + 1/2) posterior (R = 1000) gives P(W1min > 0) > 0.95. NoLiars + NoFalseConfessions",
     "expected": 0.62, "flips": "headline 2 (formula 0.424 for m = 3; AMJ14_2 gives 0.28)", "script": W + "r1_gk.py (false_alarm.json AMJ14_1.rate)"},
    {"statement": "Placebo splits with independent seeds (20 per dataset): share with posterior P(W1min > 0) > 0.95, J = 4", "expected": 0.33,
     "flips": "headline 2 (formula with m = J = 4 gives 0.65)", "script": W + "r2_placebo_indep.py (indep.gk_by_J.4)"},
    {"statement": "Real datasets with posterior P(W1min > 0) above the 95th percentile of the same statistic on 620 independent placebo splits (0.9978)", "expected": "1 of 31 (RIS16)",
     "flips": "headline 3's 6-vs-1 contrast as an equal-level comparison", "script": W + "r1_gk.py real.json + r2_placebo_indep.py rows.json"},
    {"statement": "Bonferroni type-share test rejection rate on 620 independent placebo splits", "expected": 0.024,
     "flips": "headline 3's 5.8% (seed artefact of placebo_split)", "script": W + "r2_placebo_indep.py (indep.bonf)"}
   ]}
 ]
}
json.dump(v, open("/mnt/project-files/list-idea-agents/round4/refute/r4/verdicts.json", "w"), indent=1)
print("ok")
