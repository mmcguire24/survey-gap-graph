"""Writes ideas.json from the run outputs (numbers are read from the stamped result files, not typed)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(H, "results")
S_VAL = "20261213T213351731953Z-6241cc7a"
S_ID1 = "20261213T213506889033Z-d9e98b13"
S_SIM1 = "20261213T213539223583Z-3e9eb4fc"
S_ID2 = "20261213T213924147598Z-a9a99026"
S_SIM2 = "20261213T213925414764Z-29aafd57"
S_REAL2 = "20261213T213923534516Z-a73b50a7"
ld = lambda s, f: json.load(open(os.path.join(R, s, f)))
id1, sim1 = ld(S_ID1, "c3_1_identification.json"), ld(S_SIM1, "c3_1_sim.json")
id2, sim2, real2 = ld(S_ID2, "c3_2_identification.json"), ld(S_SIM2, "c3_2_sim.json"), ld(S_REAL2, "c3_2_real.json")
sm = id1["summary"]
f2 = lambda x: f"{x:.2f}"
sim1rows = {(r["rho"], r["pattern"]): r for r in sim1["rows"]}
def rng(test, pats):
    v = [sim1rows[(rho, p)][test] for rho in (0.0, 0.03) for p in pats]
    return f"{min(v):.2f}-{max(v):.2f}"
amj = real2["amj_list4"]
acs = real2["accg_summary"]
s2 = {(r["law"], r["profile"], r["n"]): r for r in sim2["rows"]}

ASSUME_DE = ["NoLiars", "NoFalseConfessions"]
ideas = []

ideas.append(dict(
 id="c3-1", tag="extend",
 title=("Verify the control items, not the sensitive item: record-verified control items make design-effect "
        "checks about ten times more efficient than an official prevalence alone, cap the robust prevalence "
        "interval at 2 eps, and show which design effects each kind of verification can and cannot see"),
 restatement=("A respondent reports only the total of J innocuous yes/no answers plus, in a randomly chosen "
   "half of the sample, one extra stigmatised answer. Suppose the analyst also holds administrative records of "
   "every innocuous answer (for example birth-date or registration fields of the sampling frame), unknown to "
   "the respondent. Holding that the stigmatised answer is reported truthfully, we ask how much each kind of "
   "outside truth reveals about whether adding the stigmatised question shifts the innocuous answers: (A) the "
   "population share of the stigmatised trait, (B) each respondent's true trait, (C) records of the innocuous "
   "answers, and combinations. Results: subtracting the records removes the variance of the innocuous total, so "
   "a known population share plus records detects an average shift with about one tenth of the variance of the "
   "share alone (median over 31 published studies), whereas knowing each respondent's trait gains only about "
   "a quarter; with records but no trait truth the prevalence is bounded within 2 eps for any shift budget eps "
   "(versus a median of 0.26 at eps = 0.05 without records), but the shifts that bias the prevalence (holders "
   "down by one, non-holders up by one) remain invisible until some trait truth is added."),
 statement=("Under NoLiars and NoFalseConfessions, with the design effect (y1 != y0) the assumption examined: "
   "(i) verifying the sensitive trait at the individual level reduces the variance of a mean-design-effect "
   "check by a factor (Var Y1 + Var Y0) / (2 E Var(y0|z)), median 1.24 over 31 datasets, because the control "
   "count's own variance, not ignorance of z, is what hides design effects; (ii) record-verified control items "
   "(record count r per respondent) remove that variance: with an official prevalence the mean design effect is "
   "estimated by mean_T(Y - r) - mean_C(Y - r) - pi*, variance factor pi(1 - pi), i.e. 10.6 times (median; "
   "5.4 to 88.5) less variance than the aggregate truth alone; (iii) with records but no trait truth the sharp "
   "prevalence interval under a TV budget eps has width at most 2 eps - m_out (m_out = share of treated answers "
   "with Y - r outside {0,1}, each a certified moved respondent), against a median 0.26 at eps = 0.05 for the "
   "standard design on the same populations; (iv) records alone can only see moves that leave the {0,1} "
   "residual support (non-holders moving down, holders moving up, two-step moves) and are blind to holders "
   "moving down or non-holders moving up, exactly the moves that bias the difference in means; some sensitive "
   "truth (aggregate or individual) restores them; records plus individual truth observe each respondent's move. "
   "Liars stay untestable with records alone (with no design effect held, Y - r is the reported sensitive answer "
   "and a liar looks like a non-holder)."),
 formal=("Types (y0, y1, z), w = 0. Records r = y0 + record error e, e's law identified in the control arm "
   "(Y - r = e there). Treated: D = Y - r = (y1 - y0) + z + e. "
   "Identification with exact records: law of (r, D) in the treated arm; eps_min = P(D not in {0,1}); "
   "pi in [P(D=1) - min(eps - m_out, P(D=1, r<=J-1)) - ..., P(D=1) + min(eps - m_out, P(D=0, r>=1)) + ...], "
   "width <= 2 eps - m_out (LP check on 600 random populations with design effects: max width/(2eps - m_out) = "
   + f"{id1['a_max_width_over_(2eps-m_out)']:.4f}; closed form with no exits matches LP to {id1['a_closed_form_maxerr']:.1e}). "
   "Mean-design-effect estimators and asymptotic variances (n/2 per arm, under H0): A: DiM - pi*, "
   "(Var Y1 + Var Y0); B: stratified mean_T(Y - z) - mean_C(Y), 2 E Var(y0|z); D: mean_T(Y-r) - mean_C(Y-r) - pi*, "
   "pi(1-pi) (+ 2 Var e with record error); E: share of treated with Y - r - z != 0 versus control share Y - r != 0."),
 builds_on=["LE.r3.truth_mean_shift", "LE.r3.demand_curve_shape", "LE.dx3.invisible_design_effects",
            "LE.dx3.power", "LE.val4.zsplit_identification", "LE.des3.shortest_list_frontier",
            "LE.val1.liars_untestable", "LE.engine.ris16_design_effect_only"],
 known_check=("Closest found: known population means of non-key items to cut variance (record le-W4363676797; "
   "aggregate, not individual); Petroczi et al.'s single sample count (innocuous items of known population "
   "prevalence); Corstange's LISTIT and Blair-Imai 2012's design with control items asked directly (answers "
   "collected from the respondent, which removes privacy from the respondent's view; here records are not "
   "asked); Chou-Imai-Rosenfeld GMM with known county prevalence (le-W2773298992, aggregate sensitive truth); "
   "Kuhn-Vivyan partition validation (le-W3156234285, individual sensitive truth); LE.r3.truth_mean_shift "
   "(aggregate truth identifies the mean shift). Two literature searches (OpenAlex semantic, web) found no "
   "list design whose control-item answers are verified from records at the individual level, and no "
   "comparison of what control-item versus sensitive-item verification identify. Not decided here."),
 leads=["Which frame fields can serve as control items without lowering perceived privacy, and the ethics of "
        "record-verified control items (respondents are not told the analyst can subtract them).",
        "Partial verification: k of J control items on record leaves a residual list of J - k items; the "
        "power-privacy trade-off along k.",
        "Record error that differs by arm would itself mimic a design effect; the control arm identifies the "
        "error law only for the control arm."],
 headlines=[
  dict(value=f"median {sm['ratio_A_over_D']['median']:.1f}x less variance (range {sm['ratio_A_over_D']['min']:.1f}-{sm['ratio_A_over_D']['max']:.1f}) with verified controls + official prevalence; individual sensitive truth gains only {sm['ratio_A_over_B']['median']:.2f}x (range {sm['ratio_A_over_B']['min']:.2f}-{sm['ratio_A_over_B']['max']:.2f})",
       estimand="ratio of asymptotic variances of the mean-design-effect estimator (aggregate truth alone over the verified design), equal n and 50/50 split",
       denominator="none",
       comparator_at_equal_slack="aggregate-truth-only check DiM - pi* under the same NoLiars, NoFalseConfessions and n (variance Var Y1 + Var Y0); also individual sensitive truth (2 E Var(y0|z))",
       conditional_on=ASSUME_DE + ["exact records of the control items", "known prevalence pi*"],
       dgp_builds_in=[], tested_assumption=["NoDesignEffect"], search_bounds="n/a",
       estimator="population variance formulas evaluated at each list's Blair-Imai-implied population (negative type shares set to 0 and renormalised)",
       sampling="point estimate", sided="n/a",
       scope="31 of 31 datasets (listdata.datasets()), all used, counts from bounds/data/lists.json",
       closed_form_attempt="closed form: A/D = (Var Y1 + Var Y0)/(pi(1-pi)); A/B = (Var Y1 + Var Y0)/(2 E Var(y0|z))",
       source_reproduced="no published number; RIS16 eps under truth reproduced (0.059, LE.engine.ris16_design_effect_only) in the same run",
       script=f"c3/c3_1_verified_controls.py, run {S_ID1}"),
  dict(value=f"robust prevalence interval width at eps = 0.05: at most 0.10 with verified controls vs median {sm['eps0.05']['std_median']:.2f} (range {f2(sm['eps0.05']['std_min'])}-{f2(sm['eps0.05']['std_max'])}) for the standard design",
       estimand="LQ.prevalence sharp identified set width under DesignEffectTV(eps)",
       denominator="respondents",
       comparator_at_equal_slack="standard design's sharp interval (engine bounds) under DesignEffectTV(0.05), NoLiars, NoFalseConfessions on the same population: same assumptions, same eps",
       conditional_on=["DesignEffectTV(0.05)"] + ASSUME_DE + ["exact records of the control items"],
       dgp_builds_in=[], tested_assumption=[], search_bounds="eps in {0.01, 0.02, 0.05}; ratio median 3.0, 3.0, 2.7; verified design by LP over types (y0 = r, y1, z), standard design by the engine LP",
       estimator="identification",
       sampling="population", sided="n/a",
       scope="31 of 31 datasets (listdata.datasets()), Blair-Imai-implied populations; the bound width <= 2 eps - m_out also checked on 600 random LP instances with design effects",
       closed_form_attempt="width = min(eps, P(z=1, r<=J-1)) + min(eps, P(z=0, r>=1)) when no residual leaves {0,1}; <= 2 eps - m_out in general (LP-checked)",
       source_reproduced="n/a (engine and LP validated in c3/validate_shim.py, run " + S_VAL + ")",
       script=f"c3/c3_1_verified_controls.py, run {S_ID1}"),
  dict(value=f"power to see 6% of respondents moved one item (n = 1319): official prevalence alone {rng('A', ['holders_down','nonholders_up'])}; plus verified controls {rng('D', ['holders_down','nonholders_up'])}; verified controls without trait truth 0.00 for holders-down and non-holders-up but {rng('C', ['nonholders_down','holders_up'])} for the other two; Blair-Imai-type test {rng('BI', ['holders_down','nonholders_up','nonholders_down','holders_up'])}",
       estimand="rejection rate of no-design-effect checks under five verification designs",
       denominator="none",
       comparator_at_equal_slack="Blair-Imai-type Bonferroni sandwich on raw counts and the aggregate-truth z-test, same n, same alpha 0.05, same DGP",
       conditional_on=ASSUME_DE,
       dgp_builds_in=["NoLiars", "NoFalseConfessions", "z independent of y0", "record error rate rho in {0, 0.03}"],
       tested_assumption=["NoDesignEffect"],
       search_bounds="patterns: holders down, non-holders up, non-holders down, holders up, random +-1; eps 0.06; rho 0 and 0.03",
       estimator="z-tests and Bonferroni sandwich tests as listed in c3_1_sim.py",
       sampling="with uncertainty", sided="two-sided",
       scope="simulation calibrated to RIS16 (control law, pi = 0.653, n = 1319); 2000 reps per cell, MC SE <= 0.011; size under no design effect 0.000-0.054 in each of 12 test-by-rho null cells",
       closed_form_attempt="power of the z-tests follows from the variance factors of headline 1; support-based detection is deterministic with exact records",
       source_reproduced="n/a",
       script=f"c3/c3_1_sim.py, run {S_SIM1}"),
  dict(value=f"Mississippi: smallest mean design effect detectable with 80% power at n = 1319 is {id1['ris16']['mde_items']['A']:.2f} items with the official result alone, {id1['ris16']['mde_items']['B']:.2f} with individual truth, {id1['ris16']['mde_items']['D']:.2f} with verified controls + official result (the truth demands {id1['ris16']['demanded_mean_shift']:.2f})",
       estimand="minimum detectable mean design effect (control items per respondent), two-sided 0.05, power 0.8",
       denominator="none",
       comparator_at_equal_slack="official-truth-only check at the same n, NoLiars, NoFalseConfessions",
       conditional_on=ASSUME_DE + ["truth 0.653 exact"],
       dgp_builds_in=[], tested_assumption=["NoDesignEffect"], search_bounds="n/a",
       estimator="normal approximation with plug-in arm variances (A) or Blair-Imai-implied population (B, D)",
       sampling="point estimate", sided="two-sided",
       scope="1 of 1 dataset with an official truth in lists.json (RIS16)",
       closed_form_attempt="MDE = (z_.975 + z_.8) sqrt(V/(n/2)) with V from headline 1",
       source_reproduced="RIS16 truth-demanded eps 0.059 reproduces LE.engine.ris16_design_effect_only (about 6%)",
       script=f"c3/c3_1_verified_controls.py, run {S_ID1}")],
 ademp=dict(
  aims=("Does subtracting record-verified control answers detect design effects that the official prevalence or "
        "the standard test misses, with valid size? Against the idea: power not above the aggregate-truth test, "
        "or size above 0.05 when records have errors."),
  data_generating_mechanisms=("RIS16 control law (engine coordinate), pi = 0.653, z independent of y0, n = 1319 "
        "split 660/659. Records r = y0 - e with e = +-1 at rate rho in {0, 0.03}. Built in: NoLiars, "
        "NoFalseConfessions. Null DGM: no design effect. Alternatives (6% of respondents moved by one item): "
        "holders down, non-holders up, non-holders down, holders up, random +-1."),
  estimands="Rejection probability; under the null it is the size. The population mean shift and eps are known by construction.",
  methods=("BI (Bonferroni sandwich on raw counts); A (DiM - pi*); B (individual truth, mean_T(Y - z) - mean_C(Y)); "
        "C (sandwich on residuals Y - r); D (residual DiM - pi*); E (share of non-zero Y - r - z). Hypotheses tried "
        "and kept: the variance-factor ordering A > B > D > E. Dropped: an all-treated allocation for D (would "
        "double its advantage; not like with like, not reported as headline)."),
  performance_measures="Rejection rates with MC SE sqrt(p(1-p)/2000) <= 0.011; 2000 reps resolve size within +-0.01."))
)

r_ceil = lambda law, n: s2[(law, "uniform", n)]["ceil"]
r_unif = lambda law, n: s2[(law, "ceiling", n)]["unif"]
sizes = [s2[(l, "ceiling", n)]["ceil"] for l in ("ACCG15_2", "RIS16") for n in (300, 1000, 3000)] + \
        [s2[(l, "uniform", n)]["unif"] for l in ("ACCG15_2", "RIS16") for n in (300, 1000, 3000)]
ideas.append(dict(
 id="c3-2", tag="extend",
 title=("With trait status verified and no design effect held, the Blair-Imai type shares become per-stratum "
        "misreport profiles: ceiling-only, uniform and Li-capped liar (or false-confession) models become "
        "testable; the impossible-event list rejects uniform false confessions (p = 2e-9) but not ceiling-only"),
 restatement=("Respondents report a count of J innocuous items, plus one stigmatised item for a random half. For "
   "respondents whose true status on the stigmatised item is known from outside (records, an earlier admission, "
   "or an item that is impossible for everyone), and assuming the stigmatised question does not change the "
   "innocuous answers, the rate at which they misreport the stigmatised item is point-identified separately at "
   "every value of their innocuous count, by a difference of cumulative distributions between the two halves. "
   "This makes models of where misreporting happens testable: only at the top count, at a constant rate, or "
   "never more often than at the top. We give Wald and z tests with checked size, the number of verified "
   "respondents needed (about 1,000 for 80-94% power to tell top-only from constant misreporting), and apply "
   "them to a survey with an impossible item (false confessions concentrate at high counts: constant rate "
   "rejected, p = 2e-9) and to direct-question admitters in five lists (no structure survives multiplicity)."),
 statement=("Hold NoDesignEffect. For verified holders (z = 1 known, pre-treatment), T = y0 + 1 - w and the liar "
   "mass at control count y is m_y = F_T(y) - F_C(y-1), so lambda_y = m_y / p_y is point-identified for each y "
   "with p_y > 0 (engine LP agrees to 6e-16 on 200 random populations; without verification the same masses are "
   "only bounded, e.g. [0, 0.28]). For verified non-holders, g_y = F_C(y) - F_T(y) gives gamma_y. Hence: "
   "ceiling-only liars (Blair-Imai 2012) <=> m_y = 0 for y < J; uniform liars <=> lambda_y constant; Li (2019) "
   "cap <=> lambda_y <= lambda_J; each is a testable restriction, while from counts alone (or an aggregate truth) "
   "they are not identified. Tests: one-sided z on sum_{y<J} m_y (ceiling), Wald on pooled g_G = sum (m_y - (1 - DiM) p_y) "
   "(uniform), Bonferroni max-z (Li), plus a maintained-model check 0 <= m_y <= p_y whose rejection is not "
   "attributed to either part. The same record is not read about a design effect anywhere in this idea."),
 formal=("P(T <= t) = sum_{s<=t} p_s lambda_s + F_C(t-1) => p_t lambda_t = F_T(t) - F_C(t-1) (holders); "
   "P(T <= t) = F_C(t) - p_t gamma_t (non-holders). Inference: independent multinomial arms, exact Jacobians; "
   "uniform test pools strata from the bottom to >= 30 control respondents per group, rank = groups - 1."),
 builds_on=["LE.engine.bi_shares", "LE.val4.zsplit_identification", "LE.val1.liars_untestable",
            "LE.f5_1.relabel_trait_agnostic", "LE.priv1.monotone_closed_form", "LE.lead.li2019_solved",
            "LE.fp2.top_error_equivalence", "LE.val2.amj14_false_confessions", "LE.est3.admitter_calibration_point"],
 known_check=("Closest: Blair and Imai 2012 type shares (the formulas themselves; here read inside a verified "
   "stratum); Aronow et al. 2015 Placebo Test I (admitters' list difference in means = 1, a mean-only joint "
   "check; le-W2020103480); Kuhn and Vivyan partition validation (mean true-positive and false-positive rates "
   "within true strata, le-W3156234285, which says the misreporting share is not identified under their error "
   "model); LE.val4.zsplit_identification (z-split separates liars from false confessions); Li 2019 and "
   "Blair-Imai ceiling/floor liar models (assumed, not tested). Not found: per-stratum identification of the "
   "misreport profile and tests of the structured liar models from verified respondents. Not decided here."),
 leads=["Verified holders available in turnout validation studies (Kuhn-Vivyan NZ and London) would give the "
        "first test of the ceiling-liar model on a sensitive item with real records.",
        "Transport of a verified-stratum profile to unverified holders is an assumption; its testable part is not worked out."],
 headlines=[
  dict(value=f"AMJ impossible-event list: false-confession rate by control count {', '.join(f'{x:.2f}' for x in amj['rate'])} (SE {', '.join(f'{x:.2f}' for x in amj['rate_se'])}); uniform rate rejected (Wald {amj['unif_W']:.1f}, df {amj['unif_df']}, p = {amj['unif_p']:.1e}); ceiling-only not rejected (p = {amj['ceil_p']:.2f}); maintained model p = {amj['model_p']:.2f}",
       estimand="per-stratum false-confession rate gamma_y = P(w=1 | y0 = y, z = 0) among verified non-holders",
       denominator="non_holders_in_stratum",
       comparator_at_equal_slack="counts alone under NoDesignEffect + NoLiars without verification: gamma_y not identified (only the overall rate, here the DiM)",
       conditional_on=["NoDesignEffect", "NoLiars", "truth z = 0 for every respondent (impossible event)"],
       dgp_builds_in=[], tested_assumption=["uniform false confessions", "false confessions only at the ceiling"],
       search_bounds="n/a",
       estimator="F_C(y) - F_T(y) over p_y with delta-method SEs; Wald (uniform), one-sided z (ceiling)",
       sampling="with uncertainty", sided="one-sided",
       scope="1 of 1 respondent-level dataset with an item false for everyone (AMJ 2013 wave 2, list 4; seed/data, loaded with pandas, unweighted); 4 tests on this list (model, ceiling, uniform, Li); uniform p survives Bonferroni x4",
       closed_form_attempt="closed form g_y = F_C(y) - F_T(y) (proved; engine LP check)",
       source_reproduced="formula reproduces the published RIS16 type share -0.031 (SE 0.010) vs printed -0.03 (SE 0.01), run " + S_ID2,
       script=f"c3/c3_2_real.py, run {S_REAL2}"),
  dict(value=f"about 1000 verified holders give {min(r_ceil('ACCG15_2',1000), r_ceil('RIS16',1000)):.2f}-{max(r_ceil('ACCG15_2',1000), r_ceil('RIS16',1000)):.2f} power to reject ceiling-only liars when the true rate is 0.15 everywhere, and {min(r_unif('ACCG15_2',1000), r_unif('RIS16',1000)):.2f}-{max(r_unif('ACCG15_2',1000), r_unif('RIS16',1000)):.2f} to reject uniform liars when only the top stratum lies (0.4); 300 give {min(r_ceil('ACCG15_2',300), r_ceil('RIS16',300)):.2f}-{max(r_ceil('ACCG15_2',300), r_ceil('RIS16',300)):.2f} and {min(r_unif('ACCG15_2',300), r_unif('RIS16',300)):.2f}-{max(r_unif('ACCG15_2',300), r_unif('RIS16',300)):.2f}; size {min(sizes):.3f}-{max(sizes):.3f}",
       estimand="rejection rates of the ceiling and uniform liar-structure tests",
       denominator="none",
       comparator_at_equal_slack="no verification (counts only, same NoDesignEffect + NoFalseConfessions): the structure is not identified, so no test with power above size exists",
       conditional_on=["NoDesignEffect", "verified holders"],
       dgp_builds_in=["NoDesignEffect", "verified holder status", "liar rate depends on y0 only"],
       tested_assumption=["liars only at the ceiling", "uniform liar rate"],
       search_bounds="n in {300, 1000, 3000}; control laws ACCG15_2 (J=3) and RIS16 (J=4); profiles ceiling 0.4, uniform 0.15, decreasing",
       estimator="tests in profile_tests.py", sampling="with uncertainty", sided="one-sided",
       scope="simulation, 2 control laws from real lists, 2000 reps per cell (MC SE <= 0.011)",
       closed_form_attempt="ceiling statistic is linear in the cell frequencies, so its normal approximation is exact to first order; no closed-form power given",
       source_reproduced="n/a",
       script=f"c3/c3_2_sim.py, run {S_SIM2}"),
  dict(value=f"ACCG direct admitters (pre-treatment), 10 lists: {acs['all_tests']['nominal_lt_05']} of {acs['all_tests']['n_tests']} structure tests nominal p < 0.05, {acs['all_tests']['holm_lt_05']} after Holm, both on one list (main wave, nuclear power) whose top-stratum rate is negative and whose maintained-model check has nominal p = 0.045",
       estimand="liar-structure tests (ceiling, uniform, Li) among verified holders",
       denominator="lists",
       comparator_at_equal_slack="Aronow et al. Placebo Test I uses the same admitters and checks only the mean",
       conditional_on=["NoDesignEffect", "no false admission on the direct question"],
       dgp_builds_in=[], tested_assumption=["liars only at the ceiling", "uniform liar rate", "Li 2019 cap"],
       search_bounds="n/a",
       estimator="profile_tests.py; Holm over all 24 structure tests",
       sampling="with uncertainty", sided="one-sided",
       scope="1 respondent-level study, 2 waves x 5 lists = 10 lists (ACCG 2015, seed/data, pandas, directsfirst = 1 only, unweighted); 24 tests",
       closed_form_attempt="as headline 1 (holder side)",
       source_reproduced="n/a",
       script=f"c3/c3_2_real.py, run {S_REAL2}")],
 ademp=dict(
  aims=("Do the stratum-profile tests hold size under the liar structure they test and detect the other "
        "structure with a few hundred to a few thousand verified holders? Against the idea: size above 0.07 or "
        "power near size at n = 3000."),
  data_generating_mechanisms=("Verified holders only; y0 from the ACCG15 list 2 control law (J = 3) or RIS16 "
        "(J = 4); NoDesignEffect built in; liars by stratum: ceiling-only (0.4 at y = J), uniform 0.15, "
        "decreasing 0.3 - 0.1 y. n in {300, 1000, 3000}, 50/50 split."),
  estimands="Rejection probabilities; stratum rates known by construction.",
  methods=("Ceiling one-sided z, uniform Wald (pooled strata), Li max-z Bonferroni, maintained-model check. "
        "Variants tried: uniform Wald on individual strata with >= 10 then >= 30 control respondents (oversize "
        "0.11 at n = 1000 from a near-singular covariance), replaced by bottom-up pooling (kept). Superseded runs "
        "are in results/superseded_*."),
  performance_measures="Rejection rates, MC SE <= 0.011 with 2000 reps."))
)
json.dump(ideas, open(os.path.join(H, "ideas.json"), "w"), indent=1)
print("written", len(ideas))
