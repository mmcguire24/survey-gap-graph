---
paper_id: jrsssa-qnae095
doi: 10.1093/jrsssa/qnae095
title: Estimating racial disparities in emergency general surgery
authors: ["Eli Ben-Michael", "Avi Feller", "Rachel Kelz", "Luke Keele"]
journal: JRSS A
date: 2025-10
source_url: https://arxiv.org/pdf/2209.04321
source_version: arXiv preprint (submitted version, v2, 9 Nov 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-3 and S1-S9 (only axis labels and legends extracted)", "supplement has no numeric simulation tables; results are only described in prose and figures", "garbled equation typesetting in places and '??' cross-references", "Table 2 CI for adverse event within hospital is garbled ('0.-1')"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How large are Black-white differences in adverse events and length of stay after emergency general surgery (EGS) admission once patients are made comparable on covariates, how much of the gap shrinks when comparisons are made within hospital, and does the decision to operate add to the gap?

## Setup and estimand
Statistical (not causal) estimand: the mean outcome of group g with covariates V drawn from a target distribution P*, i.e. the integral of m(v,g)=E[Y|V=v,G=g] over P*. Main case: white patients standardized to the covariate distribution of Black patients, compared with the observed Black mean (adjusted difference and adjusted risk ratio). Adjustment sets: age and sex only, all patient covariates, all covariates plus hospital indicator (within-hospital). Two decompositions of the gap by surgery decision: a stochastic-intervention decomposition (Jackson) and an unconditional four-part decomposition (Yu and Elwert: baseline, prevalence, effect, selection). Key assumption: overlap, P(G=1|V=v)<1.

## Data
All-payer hospital discharge claims from New York, Florida and Pennsylvania, 2012-2013; patients admitted emergently or via the ED with an acute general surgical condition (124 ICD-9-CM codes, 51 specific conditions in nine categories). 133,174 Black and 556,331 white patients (self-reported race, Hispanic excluded) across 432 hospitals; almost 60% have surgery. Covariates include 31 Elixhauser comorbidities, a frailty measure and a sepsis indicator. Outcomes: adverse event within 30 days (death, complication or prolonged stay) and length of stay top-coded at 30 days (affects 2.8% of sample). Access: restricted/proprietary state agency data (limited data sets), not public.

## Methods
Linear weighting estimators for the group mean. Regularized Kitagawa-Oaxaca-Blinder (ridge, hospital-specific coefficients shrunk to a common mean, lambda penalty). Equivalent weights come from a quadratic program that minimizes within-hospital covariate imbalance plus lambda times the sum of squared weights, with constraints for overall covariate balance and hospital weight shares; weights unrestricted (regression) or non-negative (restricted, no extrapolation). Lambda is set to the residual variance from an outcome regression. Basis: spline in age plus interactions picked by a random forest on a 2.5% training split that is then discarded. Variance: residualized variance estimator (sum of squared weights times squared residuals), normal intervals, delta method for risk ratio. QP solved with OSQP (ADMM). Comparison with optimal refined-covariate-balance matching exact on hospital.

## Assumptions (as stated or clearly required)
- Overlap: no covariate profile deterministically predicts Black race
- Patient tuples sampled i.i.d. from a distribution P
- Weights independent of outcomes
- For the decompositions, the identifying assumptions of Jackson and of Yu and Elwert hold only if a causal reading is wanted; the paper treats them as statistical estimands
- Homoskedastic errors for the lambda heuristic
- Remaining imbalance bias small relative to standard error for valid intervals
- Share of patients with surgery treated as known in the unconditional decomposition standard errors
- Race, diagnosis and outcome coded correctly in claims

## Evaluation design
Application to the claims data with diagnostics: balance (root-mean-squared imbalance within hospital), share of negative weights in unrestricted weights as a measure of extrapolation, comparison with matching on balance, estimates and computation time. Supplement: two simulation studies with five Gaussian covariates, sample size 1000, repeated 1000 times, good vs poor overlap; study 1 varies lambda and tracks bias reduction and effective sample size against IPW; study 2 compares RVE and HC2 standard errors and coverage.

## Key results (with numbers)
- Unadjusted, full EGS population: adverse event rate 27% for Black and 29.1% for white patients, risk difference -0.021 (95% CI -0.024, -0.018), risk ratio 0.93 (0.92, 0.94); length of stay difference -0.0005
- Table 1 age and sex adjusted: risk difference 0.017 (0.011, 0.023), risk ratio 1.07, length of stay 0.58 (0.47, 0.68)
- Table 1 fully adjusted: risk difference 0.011 (0.007, 0.015), risk ratio 1.04, length of stay 0.47
- Table 1 fully adjusted within hospital: risk difference 0.004 (-0.003, 0.011), risk ratio 1.01 (1, 1.03), length of stay 0.2 (0.09, 0.31); re-weighted white adverse event rate 26.6% and length of stay 5.9 days
- Surgery subset (Table 2): unadjusted risk difference -0.002, adjusted 0.02, within hospital 0.01; length of stay 0.84, 0.62 and 0.25 (0.13, 0.37)
- Odds of surgery for Black vs comparable white patients 0.83 (95% CI 0.81, 0.84)
- Table 3: disparity reduction from equalizing surgery odds -0.0014 (-0.006, 0.003) for adverse events and -0.008 (-0.08, 0.06) for length of stay; residual disparity 0.0187 and 0.58
- Table 4 unconditional decomposition, adverse event: total -0.022, base -0.029, prevalence 0.00019, effect 0.006, selection 0.00071 (-0.003, 0.004)
- Table 4 length of stay: total -0.009, base -0.007, prevalence 0.001, effect 0.013, selection -0.016 (-0.0321, 0.0001)
- Lambda values range from 0.13 to 0.19
- Unrestricted weights: 15.2% of weights negative overall; some hospitals exceed 100% effective extrapolation, concentrated in hospitals with few Black patients
- Imbalance reduction within hospitals: 19.7% for matching versus 60.2% for weighting
- Matching estimates: risk difference of adverse events 2.5 percentage points, length of stay difference 0.51 days
- Computation: matching 190 minutes, weights 7 minutes; exact match on states exceeded 24 hours and was stopped

## Stated limitations
- Estimands are statistical, not causal; the choice of adjustment set drives conclusions
- Hospital adjustment cannot address differences in which patients are admitted to which hospital (patients have some choice even in emergencies)
- Intervention-style estimands rely on a parametric (logistic) model for the surgery probability
- Balancing high-dimensional features remains open; a random-forest basis is one choice
- Only linear weighting estimators; augmented estimators left for future work
- Some interactions remain hard to balance

## Stated future work
- Alternative learned bases for balancing
- Augmented weighting estimators combining outcome modeling and weights
- Account for patient sorting across hospitals

## Claims and support
- Adjusting for hospital shrinks estimated disparities substantially | application | Tables 1 and 2
- Decision to operate has little bearing on disparities | application | Tables 3 and 4
- Restricted weights avoid extrapolation that regression needs | application | Section 4.2, Figure 2
- Weights balance better than matching and are faster | application | Section 4.3.1, Figure 3
- MSE of the Kitagawa-Oaxaca-Blinder estimator splits into estimation and approximation error | proof | Proposition 3.1 and supplement proof
- Unrestricted balancing weights equal the regularized KOB weights | proof | supplement section 1.1
- Residualized variance estimator is consistent and intervals valid | citation | Hirshberg et al. 2019, Ben-Michael et al. 2021
- HC2 and RVE intervals are conservative with good or medium overlap but can undercover with poor overlap and large lambda | simulation | supplement section 2.2

## Reader notes
- [reader note] The hospital count is given as 432 hospitals in the introduction and data section but 406 hospitals in Section 3.1.2; the two are not reconciled. The 45,066 coefficient count is stated for 406.
- [reader note] The introduction says the unadjusted risk of an adverse event after surgery is 7% lower with risk ratio 0.93, but Table 2 (surgery subset) gives risk ratio 0.99; 0.93 is the full-population value in Table 1.
- [reader note] The text says the age and sex adjusted white rate is 25% for a gap of 1.7 percentage points, but 27% minus 25% is 2.0; rounding of the 25% likely explains it. Table 4 total (-0.022) differs from Table 1 and Table 2 unadjusted values because the sample is restricted to hospitals with at least 15 Black patients; the size of that restriction is not given. Table 3 and Table 4 notes call length-of-stay estimates risk differences, which is a label error.
- [reader note] Checked from the printed Table 4: base plus prevalence plus effect plus selection reproduces the total for both outcomes, and Table 3 reduction plus residual reproduces the disparity (derived by reader).
- [reader note] Selection is obtained as a residual (total minus other terms), so its standard error depends on how the covariances among component estimates are handled; the paper says the decompositions are linear combinations and standard errors are computed analogously, without saying whether the shared weights are accounted for. The share of surgery is treated as known.
- [reader note] The residualized variance estimator conditions on the estimated weights and covariates and ignores that the weights, lambda and the random-forest basis are chosen from data. The supplement simulation (five covariates, sample size 1000, 1000 repetitions) finds conservative coverage with good or medium overlap but undercoverage with poor overlap and large lambda, so the main text claim that HC2 is conservative holds only partly. Within-hospital intervals for risk differences near zero depend on remaining imbalance bias, which lambda between 0.13 and 0.19 only partly removes (60.2% bias reduction).
- [reader note] Setting lambda to the residual variance of the outcome is a variance-matching heuristic; with binary outcomes the residual variance is bounded by 0.25 and the lambda has no stated optimality. Cross-validated or minimax lambda (Hirshberg and Wager 2021) would be a check.
- [reader note] No multiplicity control across the many adjustment sets, outcomes and subsets, and the 'no effect of the decision to operate' conclusion rests on non-significance; an equivalence test or minimum detectable effect is needed (the length-of-stay selection CI of -0.0321 to 0.0001 is not narrow).
- [reader note] Adjusting for hospital conditions on a post-race mediator (where one is treated reflects segregation and insurance), so the within-hospital gap is a 'residual after sorting', not evidence that hospital quality causes the gap; the paper partly acknowledges this. Insurance is treated as non-allowable in the decomposition but is included in the full adjustment.
- [reader note] Outcome 'adverse event' mixes death, complication and prolonged stay; the prolonged-stay component is mechanically tied to the length-of-stay outcome, and complications coded in claims may be recorded differently across hospitals (differential outcome measurement).
- [reader note] Overlap is stated in population terms, but the finite-sample diagnostic (negative weights, effective sample size) is the relevant check; the paper reports effective extrapolation but not effective sample size in the main text.
- [reader note] Data are restricted, so tables cannot be reanalyzed beyond the printed figures.
- [reader note] Supplement tables look mistyped: Table S3 complication Xy-adjusted estimate 0.492 (CI 0.487, 0.498) is implausible next to the other columns, and the S3 prolonged-length-of-stay within-hospital estimate 0.007 has CI -0.007, 0.006 that excludes the point estimate. The supplement covariate list includes a Hispanic indicator although Hispanic patients are excluded, and the proof refers to 'Proposition ??'. The simulation has only five covariates and no hospital structure, so it does not test the hospital-level estimator used in the application.
