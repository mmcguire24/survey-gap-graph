---
paper_id: jrsssa-qnae059
doi: 10.1093/jrsssa/qnae059
title: Data-integration with pseudoweights and survey-calibration: application to developing US-representative lung cancer risk models for use in screening
authors: ["Lingxiao Wang", "Yan Li", "Barry I. Graubard", "Hormuzd A. Katki"]
journal: JRSS A
date: 2025-01
source_url: https://arxiv.org/pdf/2310.16650
source_version: arXiv preprint (submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 and 2 (flow chart, incidence-rate plots) not in text", "Supplementary Materials A-D and Tables S.1-S.6, Figures S.1-S.3 (derivations, consistency proof, jackknife steps) not available", "Equations are garbled by extraction; read for meaning only", "Table 3 last rows are split by a page break in the text file"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can a lung cancer incidence pure-risk model fitted in a volunteer cohort (PLCO) be made representative of the US population by combining it with a national health survey (NHIS) that has only cancer-specific mortality, plus registry incidence rates, without assuming equal hazard ratios in cohort and population?

## Setup and estimand
Finite population of M people; target is the pure risk r(t,z)=P(T<=t | z, FP) from a Cox model, i.e. the finite-population log hazard ratios, cumulative baseline hazard and resulting pure risk. The cohort has incidence and mortality, the survey has weights and mortality but no incidence, and vital statistics give group-level incidence and mortality rates. Cohort participation probabilities are unknown; the survey is a probability sample.

## Data
PLCO cohort: 149,905 volunteers aged 55-74, recruited 1993-2001 at 10 centers, followed to 2015 (median follow-up 12.4 years); access not stated in text (likely restricted). NHIS 1997-2000, aged 55-74, 30,204 respondents, multistage stratified cluster design with 339 strata of two PSUs each, linked to the National Death Index through 2006; public-use design, linkage restricted. CDC registry lung cancer incidence, mortality and all-cause mortality rates 1999-2006 by age/sex/race (aggregate, public). Simulation: synthetic finite population of 300,000.

## Methods
Five steps. (1) Estimate IPW pseudoweights for the cohort by a propensity model fitted to cohort plus weighted survey, adding the mortality indicator and its interactions with covariates as propensity predictors. (2) Combine cohort and survey with composite weights (Korn-Graubard scalars). (3) Build calibration auxiliary variables from influence functions of Cox log-hazard ratios. CIPW uses influence functions of the cancer-mortality Cox model; CIPW-I first imputes incidence time for survey mortality cases from a gap-time regression fitted in the cohort, then uses influence functions of the imputed-incidence Cox model. (4) Chi-squared-distance calibration of cohort pseudoweights so weighted totals of the auxiliary variables match those in the combined sample. (5) Fit weighted Cox model, estimate the baseline hazard by a population attributable risk estimator that borrows registry composite incidence rates, and compute pure risk. Optional poststratification to registry incidence by age/sex/race. Variance by delete-a-group / delete-a-PSU jackknife repeating all steps.

## Assumptions (as stated or clearly required)
- Correctly specified propensity model for consistency (IPW, CIPW, CIPW-I)
- Survey is a probability sample with positive selection probabilities; cohort participation probabilities positive
- Censoring independent of incidence time given covariates
- Mortality is strongly associated with incidence (highly fatal disease)
- For CIPW-I: gap time between incidence and death is unrelated to risk factors, otherwise censoring of surviving cases is informative
- Registry rates and NDI links are correct; all links presumed correct
- Registry composite rates treated as known (small-order variability)

## Evaluation design
Simulation with population size M=300,000, three normal covariates, exponential (Weibull shape 1) incidence, cohort n=3,000 and survey n=6,000 drawn with PPS, noninformative and informative cohort participation, three gap-time scenarios; compare naive, IPW, CIPW, CIPW-I by relative bias, variance, MSE and jackknife 95% coverage. Application to PLCO plus NHIS plus CDC rates, checked against CDC incidence rates by group (ratio of expected to observed 7-year risk).

## Key results (with numbers)
- Simulated 15-year incidence in the population was 19%; disease-specific mortality was 17.3%, 5.8% and 7.0% in scenarios 1, 2 and 3.
- Noninformative participation, scenario 1, beta_1: IPW variance 3.10 (x10^-4), CIPW 0.89, CIPW-I 0.65; coverage 0.94 for all three.
- Noninformative, scenario 2: CIPW-I relative bias -13.7 and -25.1 percent for beta_1 and beta_2, coverage 0.42 and 0.32; CIPW stays near unbiased (0.4, -0.2).
- Informative participation, scenario 2, beta_2: naive relative bias -83.5 (naive row shared across scenarios); IPW -47.8, CIPW -53.5, CIPW-I -52.4, coverage 0.30, 0.06, 0.02, so no method removes the bias when disease is less fatal.
- Informative, scenario 1, beta_2: IPW -3.8, CIPW -5.6, CIPW-I -1.8 relative bias; MSE 9.20, 4.42, 2.72.
- Pure risk, noninformative, scenario 1, t=15: IPW variance 88.94, CIPW 29.19, CIPW-I 22.64; naive relative bias 33.9 and coverage 0.00.
- PLCO application, Table 4: NH Black hazard ratio 1.28 (naive), 1.27 (IPW), 0.89 (CIPW), 0.88 (CIPW-I); Hispanic 0.64, 0.34, 0.56, 0.55; age 1.07, 1.08, 1.06, 1.06; current smoker cig/day>20 9.99, 9.98, 8.92, 9.68.
- IPW interval for NH Black 1.27 (0.98, 1.66) versus CIPW-I 0.88 (0.81, 0.95); IPW for Hispanic 0.34 (0.13, 0.90) versus CIPW-I 0.55 (0.49, 0.61).
- Pure risk at t=7 for the high-risk NH Black current smoker: naive 160.77, IPW 107.35 with jackknife SD 16.96, CIPW 83.54 (SD 8.55), CIPW-I 81.61 (SD 8.76). Quoted CIPW-I risks at t=7 are 0.302%, 0.775% and 8.161%.
- Table 6 ratio of expected to observed 7-year incidence: overall 1.06 naive, 1.08 IPW, 1.03 CIPW and CIPW-I; NH Black 1.73 naive, 1.63 IPW, 1.05 CIPW and CIPW-I; Hispanic IPW 0.68 versus 1.04.

## Stated limitations
- Efficiency gain only for predictors available in both cohort and survey
- Needs enough disease-specific deaths in the survey; weak for non-fatal diseases such as breast cancer
- CIPW-I biased when gap time depends on risk factors; better imputation needed
- Bias from propensity misspecification mitigated but not eliminated when participation is informative
- Competing risk of other-cause mortality not yet modelled, so absolute risk not yet obtained

## Stated future work
- Competing-risk model for other-cause mortality, via existing survey models or by applying CIPW again
- Apply to the Lung Cancer Cohort Consortium
- Better imputation of incidence time for less fatal diseases

## Claims and support
- CIPW and CIPW-I are consistent for finite-population HRs, baseline hazard and pure risk under a correct propensity model | proof (sketched, supplement) | Section 3.3, Supplementary B
- Calibration on influence functions is more efficient than IPW | simulation | Tables 2 and 3
- Calibration reduces sensitivity to propensity misspecification | simulation | Tables 2 and 3, informative scenarios; bias is only partly removed
- Jackknife variance gives near-nominal coverage | simulation | Section 4.2, Tables 2 and 3; fails when point estimator is biased
- CIPW-I is biased when gap time is associated with predictors | simulation and argument | Section 4.2, scenario 2
- PLCO overstates HRs for NH Black and heavy smoking; calibrated estimates match CDC incidence closely | application | Tables 4 and 6, Figure 2
- Both methods work regardless of disease fatality | none (contradicted by scenario 2 in own simulations) | Discussion

## Reader notes
- [reader note] Discussion states that both methods improve robustness and efficiency regardless of participation mechanism or fatality, but Tables 2 and 3 show CIPW-I with large bias and coverage far below nominal in scenario 2, and under informative participation no method fixes the bias.
- [reader note] Table 2 is titled log-odds ratios, while the estimand is a log hazard ratio; and Table 3 text splits across a page break so the last rows are out of place. Naive informative MSE at t=7 (31978) looks inconsistent with its relative bias and variance compared with the other columns (likely a typographical error); uncheckable without the supplement.
- [reader note] Table 6 gives identical rows for CIPW and CIPW-I; this is expected from poststratification to the same registry rates, so close agreement with CDC rates is partly by construction and is not independent validation. A held-out comparison (e.g. a cohort not used in poststratification, or non-fatal outcomes) is needed.
- [reader note] Informative participation depends on incidence D, which is unobserved in the survey, so mortality is substituted into the propensity model. This is a proxy assumption (A.proxy_valid) that is untestable; sensitivity analysis on the incidence-mortality link is missing.
- [reader note] Calibration to combined-sample totals treats the survey-based totals as fixed, but they are estimated; the jackknife includes this, yet no analytical variance or proof is given in the main text. Calibration on estimated totals is akin to regression estimation with estimated control totals (Dever and Valliant 2016 style), with efficiency gain only through the correlation with the target.
- [reader note] Simulation has one population, one cohort size (n=3,000), 3 covariates, and PPS draws; number of replications and Monte Carlo error not reported in the text, and the survey is PPS rather than clustered like NHIS, so the jackknife PSU behaviour is untested.
- [reader note] The comparison CDC registry as gold standard ignores registry misclassification and age/race coding differences; coverage claims for pure risk of individuals (Table 5) are for model-based risks and are not tested against realised outcomes.
- [reader note] No multiplicity control is needed for the main tables, but the HR comparisons across four methods in Table 4 are descriptive; intervals for CIPW are much narrower than IPW partly because the calibration conditions on the combined sample, which is an estimand-relevant change in conditioning.
