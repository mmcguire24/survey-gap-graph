---
paper_id: jrsssa-qnae089
doi: 10.1093/jrsssa/qnae089
title: Doubly robust machine learning-based estimation methods for instrumental variables with an application to surgical care for cholecystitis
authors: ["Kenta Takatsu", "Alexander W. Levis", "Edward Kennedy", "Rachel Kelz", "Luke Keele"]
journal: JRSS A
date: 2025-10
source_url: https://arxiv.org/pdf/2307.06269
source_version: arXiv preprint v1 (submitted version, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-9 are axis labels only; numeric values read from text", "supplementary material (proof of Lemma 3.2, identification of profiling densities, simulation scenarios 2 and 3) not in the text", "displayed equations partly garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can flexible machine-learning nuisance estimation be combined with influence-function based doubly robust estimation to give valid inference for the local average treatment effect (LATE) and conditional LATE in an instrumental variable design, and what does it say about surgery versus non-operative care for emergency cholecystitis?

## Setup and estimand
Observed data O=(Y,A,Z,X): binary adverse-event outcome, binary treatment (operative care), binary instrument (surgeon tendency to operate, TTO, above sample median), covariates. Targets: LATE chi0 = Gamma0/Delta0 (ratio of the instrument effect on outcome to the instrument effect on treatment), the conditional LATE chi0(v) for an effect-modifier subset V, covariate densities among compliers, always-takers and never-takers, and the LATE under a monotonicity violation parameterised by defier share delta1 and complier-defier effect gap delta2.

## Data
Merged AMA Physician Masterfile and all-payer hospital discharge claims from New York, Florida and Pennsylvania, 2012-2013, emergency and urgent inpatient admissions; patient demographics, frailty indicators, 31 Elixhauser comorbidities, surgeon identifier; surgeons with fewer than five operations per year for one of 51 EGS conditions excluded. Sample size is not stated in the text (histogram counts only). Proprietary / purchased, restricted access. Simulation data are synthetic.

## Methods
One-step estimator of chi0 as ratio of sample means of estimated uncentered efficient influence functions for Gamma and Delta, with nuisance functions (outcome mu, treatment lambda, instrument propensity pi) fitted by ML on one split and evaluated on another (cross-fitting); Wald interval from the efficient influence function of the ratio. DR-Learner for CLATE: regress the two pseudo-outcomes on V, take the ratio, bootstrap resampling of the second split only for intervals. Profiling by DR-weighted indicator or kernel density estimators. Sensitivity map (delta1, delta2) -> chi_hat + delta1*delta2 / Delta_hat from the Angrist-Imbens monotonicity-violation identity. Nuisance ensemble: GLM, GAM, random forest (application); rpart, rpartPrune, glm via SuperLearner (simulation).

## Assumptions (as stated or clearly required)
- SUTVA (consistency, no interference)
- Relevance, as-if random assignment of the instrument given X, exclusion restriction, monotonicity (no defiers)
- Positivity of the instrument propensity bounded away from 0 and 1
- Product-rate condition: instrument propensity error times max of outcome and treatment errors is o_P(n^-1/2), plus consistency of all nuisances, bounded outcome
- Surgeon TTO computed on a separate 20% split of each surgeon's patients and used as instrument for the other 80%; patients assigned to surgeons as-if randomly within hospital (hospital fixed effects)
- For CLATE intervals: nuisance estimation error negligible relative to bootstrap error (stated as an assumption, not proved)
- Independent and identically distributed observations (patients are clustered within surgeons and hospitals)

## Evaluation design
Simulation with X1 uniform, X2 Bernoulli(0.3), unobserved U uniform, binary Z and A, normal outcome; three scenarios of increasing nonlinearity (only scenario 1 reported, others in supplement); compare TSLS, DRML with linear nuisances, DRML with ensemble nuisances on bias and RMSE across sample sizes. Empirical application contrasts unadjusted, TSLS and DRML estimates; profiling, CLATE heatmaps and sensitivity frontier.

## Key results (with numbers)
- Simulation scenario 1: nonparametric DRML has minor bias that falls with n; TSLS bias is almost three times that of nonparametric DRML; parametric DRML sits in between. At sample size 500 the RMSE gap is small, from 1000 nonparametric DRML dominates.
- TTO: average surgeon operates 67% of the time; patients of below-median TTO surgeons are operated on 45% of the time, above-median 95%.
- Unadjusted risk of adverse event is nearly 8% lower with surgery; adjusted IV estimates (TSLS and DRML) are about 4% lower among compliers, nearly 50% smaller than unadjusted, with intervals excluding zero; DRML and TSLS do not differ significantly.
- Profiling: always-takers less often septic, less often disabled or on Medicare than compliers; never-taker estimates imprecise.
- CLATE: number of comorbidities alone does not explain heterogeneity; by sepsis, age and comorbidities, effects are minimal to protective for non-septic patients with benefit rising with age; authors call these exploratory.
- Sensitivity: with 25% defiers the sign of the LATE is unchanged if the complier-defier effect gap is below 10%; with defiers below 5% the sign holds for a gap of 50% or below; up to 10% defiers allowed if gap up to 20%.

## Stated limitations
- Bootstrap for CLATE does not refit first-stage nuisances; formal justification left open
- CLATE properties depend on the second-stage regression and are not established
- Profiling densities for continuous covariates lack valid inference because of smoothing bias
- Heterogeneity findings are exploratory and need a second data source
- Simulation covers limited settings; best learner ensemble unclear
- Methods require monotonicity; extension beyond it left to future work

## Stated future work
- Broader simulations and guidance on learner ensembles
- Formal properties of the DR-Learner for CLATE under different second-stage regressions
- Minimax rates for the CLATE
- IV methods without monotonicity, bounds on conditional effects

## Claims and support
DRML IV estimator is root-n normal with efficient variance under product-rate conditions | proof | Lemma 3.2 (proof in supplement), Lemma 3.1 cited
Nonparametric DRML reduces bias and RMSE relative to TSLS under nonlinear DGP | simulation | Section 5, Figure 1 (scenario 1 only in text)
DR-Learner bootstrap intervals for CLATE are valid | none | assumed that first-stage error is negligible
Sensitivity map inherits double robustness | argument | consistency of chi_hat via Section 4.2
Surgery lowers adverse events among compliers | application | Section 6.1, Figure 3
Sign of LATE robust to reasonable monotonicity violations | application | Section 6.4, Figure 9
Effect varies with sepsis, age and comorbidities | application | Section 6.3, Figure 8, exploratory
Patients over age 70 more susceptible to adverse events after surgery | none | stated in Conclusion only; Section 6.3 describes benefit rising with age for non-septic patients

## Reader notes
[reader note] The Conclusion says patients over 70 seemed more susceptible to adverse events after surgery, while Section 6.3 reports benefit increasing with age for non-septic patients and only septic patients showing harm; the two statements need reconciling.
[reader note] The simulation text says the RMSE gap is small at sample size 500, but Figure 1 axes start at 1000; the 500 result is not shown in the main text.
[reader note] Sensitivity text gives 'up to 10% of defiers if surgical effect up to 20% worse' while earlier text gives thresholds at 25% and 5% defiers; the figure frontier is not tabulated, so these cannot be rechecked.
[reader note] Monotonicity-violation identity: tau_c = chi + delta1*delta2/Delta0 where Delta0 = pi_c - pi_d is the net first stage, not the complier share. The sensitivity map plugs in the estimated Delta; with first stage near 0.5 (45% vs 95% operated), the scale of delta1 is moderate. Authors report a point-wise sign frontier only, no confidence band on it; the sensitivity bound ignores sampling uncertainty.
[reader note] Observations are treated as i.i.d. but patients cluster within surgeons and hospitals, and TTO is a surgeon-level instrument estimated from a held-out 20%; cluster-robust inference or surgeon-level cross-fitting is needed for the Wald interval and bootstrap (patient-level resampling understates variance).
[reader note] Dichotomising TTO at the median discards information and changes the complier definition; a continuous-instrument treatment (Kennedy et al. 2019 local IV curve) would be more efficient and the LATE then depends on the cutoff.
[reader note] The CLATE is a ratio of two regressions, so near-zero Delta(v) in subgroups (e.g., old patients where operation is decisive versus young where TTO matters little) makes the ratio unstable; the bootstrap percentile interval is not guaranteed to cover. Also no multiplicity control over the many subgroup cells in the heatmaps.
[reader note] Ratio estimator with cross-fitting and the Wald-style interval are standard (Chernozhukov et al. 2018; Hahn 1998 for the influence function); novelty is mainly packaging plus the profiling and sensitivity pieces. Weak-instrument behaviour of the ratio is not studied in simulation.
[reader note] Outcome definition (death or length of stay above the 75th percentile, hospital and operation specific) mixes surgical and non-surgical patients differently, so the 'adverse event' threshold itself may depend on treatment.
