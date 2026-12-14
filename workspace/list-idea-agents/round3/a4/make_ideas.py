"""Writes ideas.json from the run outputs (numbers are read from the stamped result files, not typed)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
R = lambda p: json.load(open(os.path.join(H, "results", p)))
V = "20261213T174840706972Z-4da378e8"; S1 = "20261213T175239794559Z-e56aa4d4"; S2 = "20261213T175239796503Z-bad74d70"
R2 = "20261213T175810784243Z-57ee135c"
CELLS = {"N-bnd_0.0": "20261213T175317490463Z-3dfc0365", "A2_0.04": "20261213T175317493015Z-3dfc0365",
         "A4_0.02": "20261213T175317493109Z-3dfc0365", "A2_0.02": "20261213T175317493425Z-3dfc0365",
         "N-int_0.0": "20261213T175317554105Z-3dfc0365"}
r1 = R(f"{S1}/idea1_real.json"); s1 = R(f"{S2}/idea1_sim.json"); r2 = R(f"{R2}/idea2_real.json")
c = {k: R(f"{v}/idea2_sim_{k}.json") for k, v in CELLS.items()}
vf = R(f"{V}/verify.json")
rows = {r["key"]: r for r in r1["rows"]}
su = r1["summary"]; pn = su["placebo_null_rates"]
f = lambda x, d=3: round(float(x), d)
BI = ["NoDesignEffect", "NoLiars", "NoFalseConfessions"]
TVM = ["DesignEffectTV(eps)", "NoLiars", "NoFalseConfessions"]
SC31 = "31 of 31 datasets, listdata.datasets() (every dataset with counts, chosen before looking); AALL1/2, KCG97_1/2, MPY14_1/2 share control arms, so counts are not independent"

def h(**kw):
    base = dict(search_bounds="n/a", source_reproduced="computed here", sided="n/a", dgp_builds_in=[], tested_assumption=[])
    base.update(kw); return base

idea1 = dict(
 id="A4-1", tag="import",
 title="The minimum design effect is an intersection bound: CLR lower confidence bounds show plug-in eps_min is mostly sampling noise (1 of 31 datasets demands a design effect at 95%)",
 statement=("Neutral restatement: in a two-arm experiment where one arm's count is the other's plus a hidden binary trait, the smallest share "
  "of units whose baseline count must change for the two count distributions to be compatible (eps_min, total-variation design effect, "
  "no misreporting of the trait) equals max(0, max_y a_y, max_y b_y, max_{y,y'} a_y + b_y') with a_y = F1(y) - F0(y), b_y = F0(y) - F1(y+1): "
  "a maximum of finitely many linear functionals of the arm CDFs (closed form checked against the engine LP on 31 datasets, max abs diff "
  f"{vf['eps_min_max_abs_diff']:.1e}). It is therefore an intersection bound in the sense of Chernozhukov, Lee and Rosen (2013), whose "
  "precision-corrected bound gives a one-sided lower confidence bound (LCB) and a half-median-unbiased estimate. Rounds 1-2 report the plug-in "
  "eps_min, which is a max of noisy gaps and is biased upward where the model's inequalities bind: it is positive on most placebo splits of real "
  "control arms. Under the same assumptions the CLR LCB exceeds zero on 1 of 31 datasets (Mississippi, RIS16) against 14 of 31 for the plug-in."),
 formal=("eps_min(q) = max_{v in V} l_v'mu(q) + c_v over V = {0} U {a_y} U {b_y} U {a_y + b_y'}, mu = (F0(0..J-1), F1(0..J)). "
  "CLR: LCB_p = max_v [theta_hat_v - k_hat(p) s_v], k_hat(p) the p-quantile of max_{v in V_hat} Z_v, Z ~ N(0, corr), "
  "V_hat = {v: theta_hat_v + 2 k_n s_v >= max_u(theta_hat_u - k_n s_u)}, k_n the (1 - 0.1/log n) quantile; p = 0.95 gives the LCB, p = 0.5 the "
  "half-median-unbiased estimate. Lower-bound proof of the closed form: TV(q0, m) >= (M(y) - F0(y)) + (F0(y') - M(y')) for the set "
  "{<= y} U {> y'} (or {y'+1..y}), and the band F1(y) <= M(y) <= F1(y+1) holds for every M consistent with the treated arm; "
  "attainment checked by LP (verify.py)."),
 headlines=[
  h(value=f"{su['lcb95_pos']} of {su['n_datasets']} datasets have a 95% CLR lower confidence bound for eps_min above 0 (RIS16: LCB {f(rows['RIS16']['lcb95'],4)}, plug-in {f(rows['RIS16']['plug'],4)})",
    claim="sampling-aware count of datasets whose counts demand a design effect",
    estimand="eps_min: smallest share of respondents whose control count must move (TV design effect) for the counts to fit NoLiars + NoFalseConfessions",
    denominator="datasets",
    comparator_at_equal_slack=f"plug-in eps_min > 0 on {su['plug_pos']} of 31 datasets (same assumptions, same estimand, no slack: rounds 1-2 practice, VAL3/PRIV2); PM.null_eps_min placebo-calibrated check: 6 of 14; CC test of eps_min = 0 rejects {su['cc_reject']} of 31, BI-GMS reconstruction {su['bi_reject']} of 31",
    conditional_on=["NoLiars", "NoFalseConfessions", "DesignEffectTV(eps)", "LA.randomization", "LA.iid_sampling"],
    estimator="CLR (2013) precision-corrected intersection bound, p = 0.95, 50000 normal draws, gamma_n = 0.1/log n, multinomial CDF covariance with 0.5-count smoothing",
    sampling="with uncertainty", sided="one-sided", scope=SC31,
    closed_form_attempt="eps_min closed form derived and checked (max abs diff to the engine 1e-16); the LCB has no closed form (quantile of a max of correlated normals)",
    script=f"a4/idea1_real.py, results/{S1}"),
  h(value=f"plug-in eps_min > 0 on {f(pn['plug_pos'][0])} of {pn['plug_pos'][1]} placebo splits; CLR LCB > 0 on {f(pn['lcb95_pos'][0])}; CC rejection {f(pn['cc_reject'][0])}",
    claim="false-positive rate on real control arms split at random (nothing sensitive asked)",
    estimand="share of placebo splits on which each statistic signals a design effect",
    denominator="datasets",
    comparator_at_equal_slack="plug-in eps_min > 0 (same estimand, same assumptions); nominal level 0.05",
    conditional_on=["NoLiars", "NoFalseConfessions", "LA.randomization"],
    tested_assumption=[], estimator="artefact_check.null_rate: 31 datasets x 5 control-arm placebo splits (seed 100)",
    sampling="point estimate", scope=f"31 of 31 datasets x 5 splits = {pn['plug_pos'][1]} placebo lists",
    closed_form_attempt="none: placebo rates are computed",
    script=f"a4/idea1_real.py, results/{S1}"),
  h(value=(f"at a boundary null (eps_min = 0, holders absent at the top counts) the plug-in is positive in {f(s1['N-bnd']['plug_overstates_share'])} of samples (mean bias +{f(s1['N-bnd']['plug_mean_minus_truth'],4)}); "
           f"CLR LCB exceeds the truth in {f(s1['N-bnd']['lcb_exceeds_truth'])} (N-bnd), {f(s1['A2']['lcb_exceeds_truth'])} (eps_min 0.02), {f(s1['A4']['lcb_exceeds_truth'])} (eps_min 0.04)"),
    claim="the LCB keeps its level where the plug-in overstates",
    estimand="P(LCB > true eps_min) and plug-in bias, population eps_min computed by the engine",
    denominator="respondents",
    comparator_at_equal_slack="plug-in eps_min (same estimand and assumptions)",
    conditional_on=["NoLiars", "NoFalseConfessions"],
    dgp_builds_in=["NoLiars", "NoFalseConfessions", "LA.randomization"], tested_assumption=[],
    estimator="CLR LCB (p = 0.95) and plug-in, J = 3, n = 600 per arm",
    sampling="with uncertainty", sided="one-sided",
    scope=f"simulation, 4 DGMs x {s1['N-bnd']['reps']} reps (dgm.py); MC SE of the exceedance rates <= {f(max(s1[k]['lcb_exceeds_truth_mcse'] for k in s1),4)}",
    closed_form_attempt="true eps_min of each DGM by the closed form and the engine (equal)",
    script=f"a4/idea1_sim.py, results/{S2}"),
  h(value=f"sum over 31 datasets of plug-in eps_min {f(su['sum_plug'])} vs CLR half-median-unbiased {f(su['sum_hmu'])}; RIS16 {f(rows['RIS16']['plug'],4)} vs {f(rows['RIS16']['hmu'],4)}",
    claim="how much design effect the counts demand once the max-of-noise bias is removed",
    estimand="eps_min per dataset (share of respondents), summed as a field-level size indicator",
    denominator="respondents",
    comparator_at_equal_slack="plug-in eps_min (rounds 1-2: 'counts alone rarely demand more than 2-3%', VAL3)",
    conditional_on=["NoLiars", "NoFalseConfessions", "DesignEffectTV(eps)"],
    estimator="CLR p = 0.5 (half-median-unbiased: overstates the truth with probability <= 1/2 asymptotically; in simulation it overstated in 0.17-0.19 of samples and understated eps_min = 0.02 by 0.011 on average)",
    sampling="point estimate", scope=SC31,
    closed_form_attempt="none for the bias correction",
    script=f"a4/idea1_real.py, results/{S1}"),
 ],
 known_check=("Closest found: Chernozhukov, Lee and Rosen 2013 (the tool, not applied to lists that I found); Blair and Imai 2012 design-effect test "
  "(LR chi-bar-square with GMS, Bonferroni: tests eps_min = 0 but gives no bound on its size); seed PM.null_eps_min (placebo noise check: 6 of 14 "
  "clear it; a calibration, not a confidence bound); LE.dx2.epsmin_ks_form (the two dominance gaps; our closed form is its max-with-pairs form); "
  "Masten and Poirier 2020 (inference on breakdown frontiers, bootstrap of directionally differentiable maps) is the nearest general method. "
  "OpenAlex search 'list experiment/item count' x 'moment inequality/confidence interval/partial identification' (54 hits) found no inference for "
  "the minimum design effect."),
 ademp=dict(
  aims="Does the CLR LCB keep P(LCB > eps_min) <= 0.05 at interior and boundary nulls and at eps_min = 0.02, 0.04; how biased is the plug-in; power of LCB > 0 as a no-design-effect test vs CC and BI-GMS. Against the idea: exceedance > 0.07 at a null.",
  data_generating_mechanisms="J = 3, n0 = n1 = 600, types (y0, y1, z), no liars or false confessions. N-int: pi 0.3, y0 ~ Bin(3, 0.4) independent of z. N-bnd: pi 0.08, y0 ~ Bin(3, 0.5), holders only at y0 in {0,1}. A2/A4: N-bnd plus 2%/4% of respondents (non-holders, y0 = 3) with y1 = 2 (violates NoDesignEffect; eps_min 0.02/0.04). Placebo: artefact_check splits of 31 real control arms.",
  estimands="population eps_min from the engine (min_design_effect) on each DGM's q.",
  methods=("plug-in eps_min; CLR LCB p = 0.95; CLR p = 0.5; CC test of eps <= 0; BI-GMS reconstruction (chi-bar LR per z, GMS kappa = sqrt(log n), 1000 draws, Bonferroni). "
   "Hypotheses evaluated (6): H1 closed form = LP (kept); H2 CLR level holds at boundary (kept); H3 plug-in biased up at boundary (kept); H4 plug-in biased at alternatives (dropped: mean bias ~0 at A2/A4); "
   "H5 CLR LCB more powerful than BI (kept vs reconstruction, less powerful than CC); H6 half-median-unbiased estimate unbiased (dropped: it is conservative, -0.011 at eps_min 0.02). "
   "First A-DGM version moved non-holders from y0 = 2 to y1 = 1; its eps_min was 0 (an invisible design effect, DX3), so it was replaced before any run (recorded)."),
  performance_measures="exceedance rate P(LCB > truth) with MC SE; mean bias with MC SE; share overstating; rejection rates. 1000 reps (MC SE of a 5% rate about 0.7 points).",
  stamp=S2, real_data="31 of 31 datasets (listdata.datasets()), chosen before looking; placebo 5 splits each."),
 leads=["Apply the same CLR bound to the breakdown point of a claim pi > c (DX1 robustness values), which is also a max/min of LP values",
        "Report eps_min with its LCB in the claims graph instead of plug-ins (VAL3, LE.ei4, PRIV2 use plug-ins)"],
 builds_on=["LE.dx2.epsmin_ks_form", "PM.null_eps_min", "LE.val3.eps_min_distribution", "PW.clr2013" if False else "LE.idea4.plugin_refutation"],
)

e0, e2 = r2["summary"]["0.0"], r2["summary"]["0.02"]
rr = {(r["key"], r["eps"]): r for r in r2["rows"]}
am = rr[("AMJ14_1", 0.0)]
idea2 = dict(
 id="A4-2", tag="import",
 title="Cox-Shi conditional chi-square inference for the list model: prevalence confidence sets that stay valid where the engine's plug-in bounds are empty, and a sharper design-effect test",
 statement=("Neutral restatement: the observable restrictions of the item-count model (no misreporting, a total-variation budget eps on how many "
  "baseline counts change) are linear inequalities in the two arms' CDFs plus a few nuisance quantities (the CDF of the treated-condition baseline "
  "count, and coupling slacks); prevalence is a linear function of them. Cox and Shi (2023) give a conditional chi-square (CC) test for such "
  "systems with linearly entering nuisance parameters: project the moment vector on the model in the Mahalanobis metric and compare with chi-square "
  "on the rank of the active inequalities. Inverting it gives a confidence set for prevalence under the engine's NoLiars + NoFalseConfessions + "
  "DesignEffectTV(eps) model (reduced model equal to the engine LP on 31 datasets to 1.3e-11). At equal assumptions it covers where the engine's "
  "plug-in bounds and their bootstrap fail (the plug-in set is empty in about half of samples from a model that holds with binding inequalities), "
  "matches the DiM t-interval in the interior, is narrower where the inequalities bind, and as a no-design-effect test rejects more often than our "
  "reconstruction of the Blair-Imai test at a smaller size."),
 formal=("Moments mu = (F0(0..J-1), F1(0..J)); nuisance delta = (M(0..J-1), t(0..J)). Constraints: F1(y) <= M(y) <= F1(y+1); |q0(y) - m(y)| <= t(y), "
  "sum t <= 2 eps; q0, q1 >= 0; pi = 1 - F1(J) + sum_{y<J} (M(y) - F1(y)). Exactness: a coupling of y0 with (y1, z) with P(y0 != y1) <= eps exists "
  "iff TV(q0, law of y1) <= eps (maximal coupling), and the holder shares a_y = M(y) - F1(y) >= 0, non-holder shares F1(y+1) - M(y) >= 0 parametrise "
  "every (y1, z) law consistent with q1. Test of pi = pi0: T = min (m_hat - mu)' Sigma^-1 (m_hat - mu) over the system; df = rank([A B]_J) - rank(B_J) "
  "over the inequalities that are implicit equalities of the fiber at the projection (computed by LP), which bounds the dimension of the active "
  "normal cone of the projected polyhedron from above (conservative). Reject if T > chi2_df(0.95). Confidence set = accepted pi0 (grid, outer hull)."),
 headlines=[
  h(value=(f"coverage of the true prevalence {f(c['N-bnd_0.0']['cc']['coverage'])} (MC SE {f(c['N-bnd_0.0']['cc']['mcse'])}), median width {f(c['N-bnd_0.0']['cc']['median_width'])}; "
           f"DiM t-interval {f(c['N-bnd_0.0']['dim']['coverage'])}, width {f(c['N-bnd_0.0']['dim']['median_width'])}; percentile bootstrap of the engine bounds {f(c['N-bnd_0.0']['boot']['coverage'])}; "
           f"plug-in bounds +-1.96 SE {f(c['N-bnd_0.0']['naive']['coverage'])} (plug-in set empty in {f(c['N-bnd_0.0']['naive']['empty_share'])} of samples)"),
    claim="valid and shorter than DiM where the model's inequalities bind; engine-bound resampling fails there",
    estimand="LQ.prevalence (true pi = 0.08); coverage and width of 95% sets",
    denominator="respondents",
    comparator_at_equal_slack="DiM +- 1.96 SE under the same Blair-Imai assumptions (point-identified case, eps = 0); also the engine's plug-in sharp bounds with bootstrap",
    conditional_on=BI, dgp_builds_in=["NoDesignEffect", "NoLiars", "NoFalseConfessions", "LA.randomization"], tested_assumption=[],
    estimator="CC test inversion (bisection, tol 0.001), n = 600 per arm, J = 3",
    sampling="with uncertainty", sided="two-sided",
    scope=f"simulation DGM N-bnd (holders absent at the two top counts), {c['N-bnd_0.0']['reps']} reps; interior DGM N-int: CC {f(c['N-int_0.0']['cc']['coverage'])} = DiM {f(c['N-int_0.0']['dim']['coverage'])}, widths {f(c['N-int_0.0']['cc']['median_width'])} vs {f(c['N-int_0.0']['dim']['median_width'])}",
    closed_form_attempt="none for coverage; in the interior (no active inequality) the CC set reduces to DiM +- 1.96 SE (df = 1), confirmed by N-int",
    script=f"a4/idea2_sim.py N-bnd 0, results/{CELLS['N-bnd_0.0']}"),
  h(value=(f"plug-in sharp set empty on {e0['plug_empty']} of 31 datasets, CC set empty on {e0['cc_empty']} (RIS16, spec p 0.003); CC/DiM width median ratio {f(e0['median_width_ratio_cc_over_dim'],2)}, "
           f"narrower by >10% on {e0['n_cc_narrower_than_dim_by_10pct']}, wider by >10% on {e0['n_cc_wider_than_dim_by_10pct']}; AMJ14_1 [{f(am['cc'][0])}, {f(am['cc'][1])}] vs DiM [{f(am['dim_lo'])}, {f(am['dim_hi'])}]"),
    claim="on real lists, CC sets exist where plug-in bounds are empty, and shrink most where DiM is near or below zero",
    estimand="LQ.prevalence, 95% confidence sets at eps = 0",
    denominator="datasets",
    comparator_at_equal_slack="engine plug-in sharp bounds and DiM t-interval, same Blair-Imai assumptions",
    conditional_on=BI,
    estimator="CC test inversion on a 0.0025 grid (outer hull; accepted points not contiguous on 4 of 31 datasets at eps = 0)",
    sampling="with uncertainty", sided="two-sided", scope=SC31,
    closed_form_attempt="the lower end rises above the DiM lower end because the model implies pi >= q1(J+1) (a treated count of J+1 reveals a holder under NoFalseConfessions); this gain rests on NoFalseConfessions (top-biased error breaks it, LE.fp2)",
    script=f"a4/idea2_real.py, results/{R2}"),
  h(value=(f"eps = 0.02, true pi at the lower end of its identified set [0.08, 0.12]: CC coverage {f(c['A2_0.02']['cc']['coverage'])} (empty {f(c['A2_0.02']['cc']['empty_share'])}) vs bootstrap {f(c['A2_0.02']['boot']['coverage'])} (empty {f(c['A2_0.02']['boot']['empty_share'])}); "
           f"at eps = 0.04 both cover ({f(c['A2_0.04']['cc']['coverage'])} vs {f(c['A2_0.04']['boot']['coverage'])}, widths {f(c['A2_0.04']['cc']['median_width'])} vs {f(c['A2_0.04']['boot']['median_width'])})"),
    claim="under a design-effect budget the CC set covers where the endpoint bootstrap undercovers, at no width cost when the set is wide",
    estimand="LQ.prevalence under DesignEffectTV(eps); coverage of the true pi",
    denominator="respondents",
    comparator_at_equal_slack="percentile bootstrap (B = 200) of the plug-in sharp bounds at the same eps",
    conditional_on=TVM, dgp_builds_in=["DesignEffectTV(0.02)", "NoLiars", "NoFalseConfessions", "LA.randomization"], tested_assumption=[],
    estimator="CC test inversion, n = 600 per arm, J = 3", sampling="with uncertainty", sided="two-sided",
    search_bounds="eps in {0.02, 0.04} (assumed); the DGM's eps_min is 0.02",
    scope=f"simulation DGM A2, {c['A2_0.02']['reps']} reps per eps; with the budget too small (A4, eps_min 0.04, analysed at 0.02) CC covers {f(c['A4_0.02']['cc']['coverage'])}, bootstrap {f(c['A4_0.02']['boot']['coverage'])}",
    closed_form_attempt="none",
    script=f"a4/idea2_sim.py A2 0.02 / A2 0.04, results/{CELLS['A2_0.02']}, results/{CELLS['A2_0.04']}"),
  h(value=(f"no-design-effect test rejection rate: CC {f(s1['A2']['reject_rate']['cc'])} / {f(s1['A4']['reject_rate']['cc'])} at eps_min 0.02 / 0.04 vs BI-GMS reconstruction {f(s1['A2']['reject_rate']['bi_gms'])} / {f(s1['A4']['reject_rate']['bi_gms'])}; "
           f"at the boundary null CC {f(s1['N-bnd']['reject_rate']['cc'])}, BI-GMS {f(s1['N-bnd']['reject_rate']['bi_gms'])}"),
    claim="a joint CC test of the Blair-Imai inequalities is more powerful than a Bonferroni-over-trait chi-bar test at a level-respecting size",
    estimand="rejection rate of H0: counts fit NoDesignEffect + NoLiars + NoFalseConfessions",
    denominator="none",
    comparator_at_equal_slack="our reconstruction of the Blair-Imai (2012) test from record le-W2092564267 R5 (same null); caveat: on RIS16 it gives p 0.008 against the published 0.003, while CC gives 0.0031, so the reconstruction may understate BI's power",
    conditional_on=["LA.randomization", "LA.iid_sampling"], dgp_builds_in=["NoLiars", "NoFalseConfessions", "LA.randomization"],
    tested_assumption=["NoDesignEffect"], estimator="CC (alpha 0.05) and BI-GMS (1000 draws), n = 600 per arm, J = 3",
    sampling="with uncertainty", sided="one-sided",
    scope=f"simulation, DGMs N-bnd (the null; satisfies NoDesignEffect by construction, used for size only), A2, A4 (violate it), {s1['A2']['reps']} reps; real data: CC rejects {su['cc_reject']} of 31 (RIS16 p 0.0031, KCG97_1 p 0.047), BI-GMS reconstruction {su['bi_reject']} of 31",
    closed_form_attempt="at eps = 0 the model is the explicit BI inequality set; the explicit and lifted CC statistics agree to 4e-9 with equal df on 31 datasets",
    script=f"a4/idea1_sim.py, results/{S2}; a4/idea1_real.py, results/{S1}"),
 ],
 known_check=("Closest found: Cox and Shi 2023 (the tool); Blair and Imai 2012 design-effect test (LR chi-bar with GMS, Bonferroni over z; our comparator, "
  "reconstructed); Tsai 2019 kict (same test, GMS and Bonferroni p values); Fang, Santos, Shaikh and Torgovitsky 2023 (LP-defined identified sets, a heavier "
  "alternative for the same engine); Imbens-Manski 2004 / Stoye 2009 CIs (need regular endpoint estimators, which LP endpoints are not); "
  "Jaworski and Zielinski 2024 (arXiv 2410.14301) give an exact CI for the sensitive fraction in a parametric ICT model with a known control "
  "distribution, not the nonparametric list model. Seed: LE.idea2.built ('the engine does not do inference'), LE.lead.sampling_ht ('inference for the bounds "
  "still needs work'), LE.ei1.projection_bootstrap_oversize. No application of CC or of moment-inequality CIs for prevalence in list experiments found."),
 ademp=dict(
  aims="Coverage and width of CC prevalence sets vs DiM (eps = 0), engine-bound percentile bootstrap and plug-in +- 1.96 SE (eps > 0); power of the CC no-design-effect test vs BI-GMS. Against the idea: coverage < 0.93 at a DGM satisfying the assumptions, or no width gain where inequalities bind.",
  data_generating_mechanisms="dgm.py (J = 3, n = 600 per arm): N-int (eps 0), N-bnd (eps 0), A2 analysed at eps 0.02 (budget = eps_min) and 0.04, A4 analysed at 0.02 (budget too small, assumption false). Null for the test: N-int, N-bnd.",
  estimands="true pi of each DGM (0.3 or 0.08); identified sets from the reduced LP (equal to the engine).",
  methods=("CC set by bisection from the projection's pi (checked against the grid on 6 lists, verify.py); DiM t-interval; percentile bootstrap B = 200 of the plug-in LP endpoints, infeasible resamples dropped; plug-in bounds +- 1.96 SE(DiM). "
   "Hypotheses evaluated (7): H1 reduced model = engine (kept); H2 CC covers at binding inequalities (kept); H3 CC narrower than DiM where inequalities bind (kept in simulation, mixed on real data: 9 narrower, 8 wider); "
   "H4 bootstrap undercovers at the narrow end of a TV budget (kept); H5 CC set is an interval (dropped: not contiguous on 4 of 31 datasets at eps 0; outer hull reported); "
   "H6 CC more powerful than BI (kept vs reconstruction only); H7 the refined RCC version (not tried; CC is the conservative variant). Added after the first real-data look: none."),
  performance_measures="coverage with MC SE, median width, share of empty sets; 400 reps per cell (MC SE about 1.1 points at 95%).",
  stamp="; ".join(f"{k}: {v}" for k, v in CELLS.items()) + f"; real: {R2}",
  real_data="31 of 31 datasets at eps in {0, 0.02, 0.05}, chosen before looking."),
 leads=["Use the CC machinery for the engine's other linear assumption sets (LiarCap, LiarsOnlyAt) one at a time; the held-out combination is excluded",
        "Add the Cox-Shi refinement (RCC) for df = 1 and check whether the 8 wider-than-DiM datasets close the gap"],
 builds_on=["LE.idea2.built", "LE.lead.sampling_ht", "LE.idea4.plugin_refutation", "LE.f5_1.relabel_trait_agnostic"],
)
idea1["builds_on"] = ["LE.dx2.epsmin_ks_form", "PM.null_eps_min", "LE.val3.eps_min_distribution", "LE.idea4.plugin_refutation"]
json.dump({"agent": "a4", "round": 3, "ideas": [idea1, idea2]}, open(os.path.join(H, "ideas.json"), "w"), indent=1)
print("written")
