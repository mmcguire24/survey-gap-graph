"""Writes b2/ideas.json from the run folders named below (numbers are copied from those JSON files and checked)."""
import json, os
B2 = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
R = lambda s, f: json.load(open(os.path.join(B2, "results", s, f)))
RI, SIM, AV, AVE = ("20261213T201921244778Z-e7b12656", "20261213T201928521328Z-85e25f18",
                    "20261213T202547108308Z-f634e612", "20261213T203046030966Z-61f8c650")
MINP = "20261213T202352080620Z-565031a0"
ri, sim, av, ave = R(RI, "ri_real.json"), R(MINP, "sim_ri.json"), R(AV, "av_real.json"), R(AVE, "av_equal_power.json")
ris = [r for r in ri["rows"] if r["key"] == "RIS16"][0]
assert ris["movers_lcb95"]["total"] == 3 and ri["summary"]["exact_bonf_reject"] == 1
s = sim["summary"]; a = av["summary"]; e = ave["summary"]
minp_txt = ""
if MINP:
    m = R(MINP, "sim_ri.json")["summary"]
    minp_txt = (f"; the exact min-p permutation test reaches mean power {m['mean_power']['exact_minp']:.3f} "
                f"with max null rate {m['max_null_rate']['exact_minp']:.4f}")
STD = ["NoLiars", "NoFalseConfessions"]
CR = "complete randomization of the fielded arm sizes (design-based, finite population of respondents)"
ideas = [
 {
  "id": "B2-RI",
  "title": "No design effect as a bounded null on individual list effects: exact Fisher cell tests and an exact lower bound on the number of respondents who moved",
  "tag": "import",
  "statement": ("Treat the respondents in a list experiment as a fixed finite population with two potential counts each, "
    "Y_i(0) (short list) and Y_i(1) (long list), and only the random assignment as random. With nobody lying and nobody "
    "falsely confessing, no design effect holds for the sample exactly when each individual list effect Y_i(1)-Y_i(0) lies "
    "in {0,1}; the testable content is the bounded null 0 <= tau_i <= 1. Each of the 2J Blair-Imai inequalities becomes a "
    "one-sided Fisher exact (hypergeometric) test of arm against a count threshold, valid for the bounded null in finite "
    "samples, and inverting it gives an exact lower confidence bound on how many sample respondents must have a list effect "
    "outside {0,1}. This replaces the asymptotic, superpopulation Blair-Imai test with exact randomization inference and a "
    "count of movers rather than a p-value."),
  "formal": ("Engine coordinate (sensitive answer adds 1). Prop RI-1: under NoLiars+NoFalseConfessions, the data-consistent "
    "minimum number of respondents with a design effect equals #{i: tau_i not in {0,1}}; any science with tau_i in {0,1} for "
    "all i is reproduced with no design effect (z_i = tau_i). Prop RI-2 (deflation cell y, y=0..J-1): C'_y = #{Y(0)>=y+1, "
    "Y(1)<=y} wrong-way crossers; with oc, ot the observed control and treated counts at or below y, U* = oc+ot-j and "
    "p*(j) = P(Hyp(N,U*,n0) <= oc) is a valid p-value for C'_y <= j by stochastic monotonicity of the hypergeometric in its "
    "success count; inflation cells y=1..J symmetric with C_y = #{Y(0)<=y-1, Y(1)>=y+1}, U* = oc+ot+j, upper tail. Movers "
    "LCB = max over deflation cells + max over inflation cells of the cell LCBs at level alpha/(2J) (crossers of different "
    "directions are disjoint sets). Prop RI-3: the cell statistic is monotone in outcomes, so the Fisher test at the sharp "
    "nulls tau=0 and tau=1 is valid for the bounded null (Caughey, Dafoe, Li and Miratrix 2023, Thm 1a); a min-p over cells "
    "by permutation keeps that property."),
  "headlines": [
   {
    "value": f"at least 3 of 1319 RIS16 respondents ({ris['movers_lcb95_share']*100:.2f}%) have a list effect outside {{0,1}}, 95% exact lower confidence bound; 0 in each of the other 30 datasets",
    "estimand": "number of sample respondents whose individual list effect Y_i(1)-Y_i(0) is not 0 or 1 (finite-population count of design-effect movers)",
    "denominator": "respondents",
    "comparator_at_equal_slack": "the round-3 superpopulation lower confidence bound on the minimum design effect (LE.r3.epsmin_lcb, NoLiars+NoFalseConfessions, 95%), positive only for RIS16 as here; the plug-in eps_min (3.06% for RIS16, positive in 14 of 31) is a point estimate and not a comparator at equal slack",
    "conditional_on": STD + [CR],
    "dgp_builds_in": [],
    "tested_assumption": ["no design effect (bounded null 0 <= tau_i <= 1)"],
    "search_bounds": "deflation cells y=0..J-1 and inflation cells y=1..J, each at alpha/(2J); j searched 0..N by bisection",
    "estimator": "inversion of exact one-sided hypergeometric cell tests at the worst-case table (Prop RI-2)",
    "sampling": "with uncertainty",
    "sided": "one-sided",
    "scope": "31 of 31 datasets in listdata.datasets() (first list of each dataset); positive bound in 1 of 31",
    "closed_form_attempt": "closed form p*(j) = P(Hyp(N, oc+ot-j, n0) <= oc) per cell; monotone in j; proof in NOTES.md Prop RI-2; coverage checked by brute-force enumeration over 240 small populations (scripts/check_exact.py, run 20261213T200813305185Z-60e68732, max noncoverage 0.048 at alpha 0.2)",
    "source_reproduced": "n/a for the bound (new computation); the Blair-Imai test on RIS16 (published p=.003) re-computed as 0.0030 with a port of R list::ict.test in scripts/b2lib.py",
    "script": f"b2/scripts/ri_real.py, run {RI}"
   },
   {
    "value": "the exact Fisher cell test (Bonferroni over 2J cells) rejects no design effect at 5% in 1 of 31 datasets (RIS16, p=0.016); the port of R list::ict.test rejects 2 of 31 (KCG97_1 p=0.044, RIS16 p=0.003); placebo false-positive rates 1.6% and 1.3% (exact) vs 2.3% and 2.4% (ict.test) over 620 placebo splits each",
    "estimand": "number of datasets whose test of the no-design-effect null has p < 0.05",
    "denominator": "datasets",
    "comparator_at_equal_slack": "Blair-Imai ict.test (GMS, chi-bar-squared, as in R list) at the same 5% level and the same null under the same assumptions; also Blair-Imai with Bonferroni (rejects 1 of 31)",
    "conditional_on": STD + [CR],
    "dgp_builds_in": [],
    "tested_assumption": ["no design effect (bounded null 0 <= tau_i <= 1)"],
    "search_bounds": "n/a",
    "estimator": "exact one-sided Fisher (hypergeometric) cell tests, Bonferroni over 2J cells; comparator: Welch t per inequality with GMS screening and chi-bar-squared LR",
    "sampling": "with uncertainty",
    "sided": "one-sided",
    "scope": "31 of 31 datasets in listdata.datasets(); placebos: 20 random splits of each dataset's control arm (tau=0) and 20 shifted splits (tau=1), 620 each, via artefact_check.placebo_split",
    "closed_form_attempt": "exact hypergeometric tails, no simulation needed for the real-data p-values",
    "source_reproduced": "yes: ict.test port gives KCG97_1 0.0443 (published kict 0.0439, which used z not Welch) and RIS16 0.0030 (published .003), scripts/b2lib.py",
    "script": f"b2/scripts/ri_real.py, run {RI}"
   },
   {
    "value": f"exactness costs power: mean power {s['mean_power']['exact_bonf']:.3f} (exact Bonferroni) vs {s['mean_power']['bi_ict']:.3f} (ict.test port) over 81 simulated design-effect alternatives; max null rate {s['max_null_rate']['exact_bonf']} vs {s['max_null_rate']['bi_ict']} over 36 null cells; exact LCB max noncoverage {s['lcb_max_noncover']}{minp_txt}",
    "estimand": "rejection rate over re-randomizations of fixed finite populations (power under design-effect alternatives, size under nulls)",
    "denominator": "none",
    "comparator_at_equal_slack": "R list::ict.test port at the same nominal 5% level on the same populations and assignments",
    "conditional_on": STD + [CR],
    "dgp_builds_in": STD + [CR, "fixed finite populations built from control shapes of KCG97_1, AMJ14_1, RIS16, GLYNN13"],
    "tested_assumption": [],
    "search_bounds": "N in {200,500,1000}; alternatives A1 deflation, A2 floor, A3 inflation at movers share e in {0.03,0.06,0.10}; nulls tau=0, tau=1, Blair-Imai boundary",
    "estimator": "exact Fisher cell tests (Bonferroni), exact min-p permutation test, ict.test port, z-based Bonferroni",
    "sampling": "with uncertainty",
    "sided": "one-sided",
    "scope": "4 source datasets x 3 N x 12 configurations, 2000 complete re-randomizations each (500 for the LCB)",
    "closed_form_attempt": "size is bounded by alpha by Prop RI-2/RI-3; power has no closed form (sum over randomizations of a discrete statistic), hence simulation",
    "source_reproduced": "n/a",
    "script": f"b2/scripts/sim_ri.py, run {MINP or SIM}"
   }
  ],
  "known_check": ("Closest: Caughey, Dafoe, Li and Miratrix (2023, arXiv 2101.09195), randomization inference beyond the sharp "
    "null, bounded nulls and quantiles of individual effects; 'Sharp design-based inference for quantiles of individual "
    "treatment effects' (arXiv 2611.00607); Rosenbaum's attributable effects for binary outcomes; Fisher's exact test. "
    "List side: Blair and Imai (2012) design-effect test (asymptotic, superpopulation); Aronow et al. (2015); round-3 "
    "LE.r3.epsmin_lcb (superpopulation LCB on eps_min), LE.r3.cox_shi_prevalence_set, LE.r3.bi_test_published. OpenAlex "
    "searches for list experiment / item count technique with randomization inference, permutation, exact test, "
    "finite-population or design-based found finite-population ICT estimators (e.g. Shaw 2015, 2016) but no exact or "
    "randomization test of the design-effect null and no count-of-movers bound."),
  "ademp": {
   "aims": "Size and power of exact finite-population tests of no design effect against the R list ict.test, and coverage of the exact movers LCB, under complete randomization.",
   "data_generating_mechanisms": "Fixed populations of N in {200,500,1000} with control counts drawn once from the control shapes of KCG97_1, AMJ14_1, RIS16, GLYNN13; nulls N0 tau=0, N1 tau=1, N2 Blair-Imai boundary (pi=0.2 holders); alternatives A1 deflation (movers lower their count), A2 floor-type, A3 inflation, at movers share 0.03, 0.06, 0.10; no liars, no false confessions; arms re-randomized 2000 times.",
   "estimands": "rejection probability of each test at 5%; noncoverage of the 95% movers LCB (true count known by construction).",
   "methods": "exact Fisher cell tests with Bonferroni; exact min-p permutation test (B=400); ict.test port (GMS, chi-bar-squared); z-based Bonferroni; the 'kict-style' 2*min z p-value (dropped as invalid: up to 0.124 null rate; this is my emulation, not the package). Hypotheses evaluated and dropped: exact CI for the number of holders by type tables (too heavy, Wald near-exact); Neyman variance identified under BI (about 3% SE reduction, minor); universal-inference robust bounds (overlap round-3 moment inequalities).",
   "performance_measures": "rejection rate with MCSE; count of null cells above 0.05+2 MCSE; mean power over the 81 alternative cells and by N; max LCB noncoverage."
  },
  "leads": ["exact movers LCB within covariate cells (LE.ei2 superadditivity) with Bonferroni over cells",
            "studentized or KS-type cell statistics to recover power while staying exact (Caughey et al. 2023 Thm 1a)",
            "report counts of movers instead of p-values in replication archives"],
  "builds_on": ["LE.r3.epsmin_lcb", "LE.r3.bi_test_published", "LE.r3.cox_shi_prevalence_set", "LE.dx2.rejection_location", "LE.dx3.power"]
 },
 {
  "id": "B2-AV",
  "title": "Anytime-valid design-based e-processes for list experiments: existence claims and design-effect monitoring with optional stopping",
  "tag": "import",
  "statement": ("When list answers arrive one respondent at a time, with each assigned to the long list with known probability, "
    "an inverse-probability (AIPW) pseudo-outcome built with means from earlier respondents has conditional mean equal to that "
    "respondent's list effect, whatever the outcomes. Betting on it gives a nonnegative supermartingale under the null of no "
    "positive list effects, so the fieldwork can be checked after each respondent and stopped early, with the false-positive "
    "rate still at most alpha (Ville). Under the standard assumptions (no design effect, no liars, no false confessions) a "
    "rejection says that someone in the sample holds the trait. A second e-process averages 2J cell processes for the "
    "design-effect null 0 <= tau_i <= 1."),
  "formal": ("phi_t = m1_t - m0_t + W_t (g(Y_t) - m1_t)/p - (1-W_t)(g(Y_t) - m0_t)/(1-p), m_{a,t} predictable; "
    "E[phi_t | F_{t-1}] = g(Y_t(1)) - g(Y_t(0)) with randomness from W_t ~ Bernoulli(p) only. K_t = prod (1 + lambda_s phi_s), "
    "lambda_s predictable in [0, 0.5/|L|] (aGRAPA), |phi| <= L, so K_t >= 0 and, under H0: tau_s <= 0 for all s, K_t is a "
    "test supermartingale; P(sup_t K_t >= 1/alpha) <= alpha. E1 uses g(y)=y; E2 averages the 2J cell indicator processes "
    "(deflation g = 1{Y<=y}; inflation g = -1{Y<=y} treated, -1{Y<=y-1} control), each a supermartingale under the bounded null."),
  "headlines": [
   {
    "value": f"expected sample size of the anytime-valid existence test, capped at the fielded N, divided by the fixed-n sample with the same power: median {e['ratio_median']:.2f} (range {e['ratio_min']:.2f}-{e['ratio_max']:.2f}; below 1 in {e['n_ratio_below_1']} of {e['n']} datasets with an observed one-sided z > 1.645)",
    "estimand": "E[min(stopping time, N)] / n_fixed(power of the e-process at N), per dataset",
    "denominator": "none",
    "comparator_at_equal_slack": "fixed-n one-sided difference-in-means z test at 5% with the same power, same assumptions",
    "conditional_on": STD + ["no design effect", "Bernoulli(1/2) assignment"],
    "dgp_builds_in": ["respondents i.i.d. from each dataset's observed arm distributions (selected datasets have their observed effect as the truth)", "Bernoulli(1/2) assignment"],
    "tested_assumption": [],
    "search_bounds": "n/a",
    "estimator": "AIPW betting e-process E1 (aGRAPA, c=0.5) stopped at 1/alpha; fixed n from the normal approximation 2(v1+v0)(z_0.95+z_power)^2/dim^2 with power capped at 0.995",
    "sampling": "bootstrap",
    "sided": "one-sided",
    "scope": f"{e['n']} of 31 datasets in listdata.datasets() with observed one-sided z > 1.645; 400 resampled sequences each",
    "closed_form_attempt": "fixed-n side closed form (normal approximation); the stopping-time law of a betting martingale has no closed form, hence simulation",
    "source_reproduced": "n/a",
    "script": f"b2/scripts/av_equal_power.py, run {AVE}, from b2/scripts/av_real.py, run {AV}"
   },
   {
    "value": f"to reach 80% power without a fixed horizon, the e-process needs a median {a['n80_ratio_median']:.2f} times the fixed-n sample for 80% power (range {a['n80_ratio_range'][0]:.2f}-{a['n80_ratio_range'][1]:.2f}, {a['n_ratio']} of 31 datasets); mean power at the fielded N {a['e1_power_at_N_mean_claims']:.2f} vs {a['fixed_power_at_N_mean_claims']:.2f} fixed-n",
    "estimand": "80th percentile of the E1 stopping time / fixed-n sample size for 80% power",
    "denominator": "none",
    "comparator_at_equal_slack": "fixed-n one-sided difference-in-means z test at 5%, 80% power, same assumptions",
    "conditional_on": STD + ["no design effect", "Bernoulli(1/2) assignment"],
    "dgp_builds_in": ["respondents i.i.d. from each dataset's observed arm distributions", "Bernoulli(1/2) assignment"],
    "tested_assumption": [],
    "search_bounds": "E1 horizon 3N",
    "estimator": "AIPW betting e-process E1; fixed n from normal approximation",
    "sampling": "bootstrap",
    "sided": "one-sided",
    "scope": f"{a['n_ratio']} of 31 datasets in listdata.datasets() with observed one-sided z > 1.645; 400 sequences each",
    "closed_form_attempt": "the price of anytime validity scales like log(1/alpha) vs z_alpha^2 plus the betting regret; no closed form for this discrete betting rule",
    "source_reproduced": "n/a",
    "script": f"b2/scripts/av_real.py, run {AV}"
   },
   {
    "value": f"under a placebo with no list effect, checking a fixed-n z test every 50 respondents gives a false-positive rate of {a['null_mean']['peek50']*100:.1f}% on average (max {a['null_mean']['peek50_max']*100:.1f}%) over 31 datasets; the e-process E1 stays at or below {a['null_max']['e1']*100:.2f}% (E2: {a['null_max']['e2_tau0']*100:.2f}% at tau=0, {a['null_max']['e2_tau1']*100:.2f}% at tau=1)",
    "estimand": "probability of ever claiming a positive list effect during fieldwork under tau=0",
    "denominator": "none",
    "comparator_at_equal_slack": "the same fixed-n one-sided z test at 5% with interim looks every 50 respondents (what optional stopping does to it)",
    "conditional_on": ["Bernoulli(1/2) assignment"],
    "dgp_builds_in": ["tau=0 placebo: both arms drawn from the dataset's control distribution", "tau=1 placebo for E2: treated = control + 1", "Bernoulli(1/2) assignment"],
    "tested_assumption": [],
    "search_bounds": "looks every 50 respondents up to N; E1 horizon 3N, E2 horizon N",
    "estimator": "E1/E2 AIPW betting e-processes; repeated one-sided z",
    "sampling": "bootstrap",
    "sided": "one-sided",
    "scope": "31 of 31 datasets in listdata.datasets(), 400 sequences each",
    "closed_form_attempt": "E1/E2 validity proved (Ville's inequality); the peeking inflation is the known repeated-significance-test result (Armitage), computed here for list data",
    "source_reproduced": "n/a",
    "script": f"b2/scripts/av_real.py, run {AV}"
   },
   {
    "value": f"design-effect monitoring by e-process is weak: mean power at the fielded N {a['de_power_mean']['e2']:.3f} (E2) vs {a['de_power_mean']['ict']:.3f} (ict.test port, fixed n) and {a['de_power_mean']['exact']:.3f} (exact Fisher cells) over 31 datasets resampled at their observed distributions; RIS16 0.405 vs 0.868 and 0.662",
    "estimand": "probability of flagging a design effect by the fielded N when data follow the observed arm distributions",
    "denominator": "none",
    "comparator_at_equal_slack": "ict.test port and exact Fisher cell test at fixed n = fielded N, 5% level, same null and assumptions",
    "conditional_on": STD + ["Bernoulli(1/2) assignment"],
    "dgp_builds_in": ["respondents i.i.d. from each dataset's observed arm distributions", "Bernoulli(1/2) assignment"],
    "tested_assumption": [],
    "search_bounds": "n/a",
    "estimator": "E2 (average of 2J cell betting e-processes); ict.test port; exact Fisher cells (Bonferroni)",
    "sampling": "bootstrap",
    "sided": "one-sided",
    "scope": "31 of 31 datasets in listdata.datasets(), 400 sequences each",
    "closed_form_attempt": "none: power depends on the observed cell gaps, which are near zero in most datasets",
    "source_reproduced": "n/a",
    "script": f"b2/scripts/av_real.py, run {AV}"
   }
  ],
  "known_check": ("Closest: Howard, Ramdas, McAuliffe and Sekhon (arXiv 1810.08240) confidence sequences; Waudby-Smith and Ramdas "
    "betting (arXiv 2010.09686); Waudby-Smith et al. design-based anytime-valid causal inference (arXiv 2103.06476); "
    "'Anytime-Valid Inference in Conjoint Experiments' (arXiv 2610.28979, early stopping savings >25%); 'Design-based "
    "anytime-valid inference with delayed outcomes' (arXiv 2603.25971); Ham (2024) design-based confidence sequences. "
    "OpenAlex searches for list experiment / item count technique with sequential, e-value, anytime-valid, confidence "
    "sequence returned nothing on lists."),
  "ademp": {
   "aims": "Validity under optional stopping and sample-size cost of anytime-valid e-processes for list experiments, against fixed-n tests at equal power.",
   "data_generating_mechanisms": "Respondents arriving i.i.d. from each dataset's observed control and treated count distributions (alternatives), or from the control distribution in both arms (tau=0) or control shifted by one in treated (tau=1); Bernoulli(1/2) assignment; 400 sequences per dataset.",
   "estimands": "probability of ever rejecting (size, power at N), distribution of the stopping time, fixed-n sample size at equal power.",
   "methods": "E1 existence e-process (AIPW, aGRAPA betting); E2 design-effect e-process (average of 2J cells); fixed-n one-sided z; repeated z every 50 respondents; ict.test port and exact Fisher cells at fixed n. Dropped: adaptive Neyman allocation (about 0.3% gain); design-based CS for the SATE of a holder share (generic, adds nothing list-specific). Limitation: alternatives use the selected datasets' observed effects as truth (winner's curse inflates power on both sides equally).",
   "performance_measures": "rejection rates with MCSE; mean and 80th percentile of stopping times; ratios to fixed-n sample sizes."
  },
  "leads": ["confidence sequences for the finite-sample count of holders under standard assumptions",
            "mixture or KS-type e-processes for the 2J design-effect cells to recover power",
            "pre-registered stopping rules for costly list surveys"],
  "builds_on": ["LE.dx3.power", "LE.des1.de_test_power", "LE.r3.bi_test_published"]
 }
]
json.dump(ideas, open(os.path.join(B2, "ideas.json"), "w"), indent=1)
print("wrote", len(ideas))
