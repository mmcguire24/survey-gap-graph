---
paper_id: jrsssa-qnag123
doi: 10.1093/jrsssa/qnag123
title: How reliable are self-reports of debt? Misclassification, selection, and measurement bias between survey and administrative data in the UK Household Longitudinal Study
authors: ["Eliud Kibuchi", "Daniel Kopasker", "Jonathan Stokes", "Alastair Leyland", "S Vittal Katikireddi"]
journal: JRSS A
date: 2026-11-04
source_url: https://eprints.gla.ac.uk/397021/3/397021.pdf
source_version: submitted version in institutional repository (CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figure 1 (flowchart) and Figure 2 (coefficient plot) not in text", "online supplementary Tables S1-S16 and Figure S1 not available", "Table 1 and Table 3 are flattened by extraction; Table 3 row labels read as printed"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Do people who consent to linkage with credit reference agency (CRA) records differ from those who do not, how well do self-reported and CRA-recorded debt agree, and do the differences change estimated debt-mental health associations?

## Setup and estimand
UKHLS Wave 4 adults are split into three samples: full analytical sample, nonconsenters, and linked consenters. Eight binary debt indicators (self-report vs CRA record in the 3 months before interview) are compared by agreement statistics, with CRA as reference. The estimands are the coefficient of debt status in a regression of SF-12 MCS (and PCS) on debt, and differences of these coefficients across samples and across data sources.

## Data
UK Household Longitudinal Study Wave 4 (fieldwork January 2012 to December 2013), 51,579 eligible adults aged 16 and older, of whom 43,326 gave individual interviews; analytical sample 37,167 respondents; nonconsenters 26,466; linked consenters 10,701. Linked to CRA records (monthly, 2009-2021) in April 2024 after consent asked in Wave 10 (2018-2019). Access: restricted (UK Data Service Secure Lab); analysis code on GitHub.

## Methods
Descriptive comparison of covariates and debt prevalence across samples. Misclassification, sensitivity, specificity, PPV and NPV with CRA as reference. Bayesian hierarchical linear models (brms/Stan) with household random intercept, weakly informative priors (coefficients N(0,1), intercept N(0,2^2), household SD half-normal 0.5, residual SD Exponential(1)), Model 1 unadjusted and Model 2 adjusted for age, sex, education, marital status, tenure, employment, location, country of birth. Wave 4 cross-sectional weights used. Pairwise coefficient differences with 95% credible intervals and posterior probabilities. Complete-case analysis. Sensitivity to 1-, 2-, 3-month CRA windows.

## Assumptions (as stated or clearly required)
- CRA record serves as reference classification for agreement statistics, while both sources are said to be imperfect
- Missing debt data are missing not at random, so complete cases are used
- Linear model with household random intercept is adequate for MCS
- Wave 4 cross-sectional weights adequately adjust for the selection in the linked samples (acknowledged as limited, no linkage weights)
- Debt categories in survey and CRA are comparable (acknowledged as imperfect)

## Evaluation design
Observational comparison of three samples and two measurement sources; no simulation and no external validation. Differences in coefficients between samples are read as selection effects, and between sources within linked consenters as measurement effects.

## Key results (with numbers)
- Household response rate 82%; 25,787 households interviewed; 43,326 respondents, 84% of 51,579 eligible adults.
- Linked consenters were older: 63.6% aged 40-69 vs 46.5% of nonconsenters; 14.4% aged 15-24 vs 30.3%; coupled 73.2% vs 60.2%; homeowners 80.1% vs 68.5%; employed 66.3% vs 53.0%; UK-born 91.6% vs 87.0%.
- Mean SF-12 MCS 50.2 (SD 9.4) for linked consenters vs 49.2 (SD 10.1) for nonconsenters.
- Self-reported any debt 36.8% in linked consenters vs 27.2% in nonconsenters and 30.0% in the full sample.
- Within linked consenters, CRA vs self-report prevalence: combined 44.6% vs 36.8%; other running debt 25.6% vs 5.2%; credit card 3.7% vs 18.3%; combined overdraft 4.9% vs 9.1%; personal loans 16.6% vs 13.9%; retail finance 9.8% vs 8.0%.
- Misclassification: unauthorized overdraft 6.6%, authorized overdraft 8.2%, combined overdraft 10.9%, personal loans 12.1%, retail finance 12.6%, other running debt 22.4%, combined debt 32.8%.
- Sensitivity as printed: combined debt 67.9%, credit card 97.2%; specificity: credit card 7.6%, unauthorized overdraft 4.8%, authorized overdraft 7.2%, other running debt 80.5%, personal loans 66.3%, combined debt 66.0%.
- Adjusted self-reported coefficients, nonconsenters vs linked consenters: combined debt -1.7 vs -1.0, other running debt -1.9 vs -1.3, combined overdrafts -2.4 vs -1.0, personal loans -1.2 vs -0.8, retail finance -0.8 vs -0.6, credit card -0.9 vs -0.9.
- Within linked consenters, self-report vs CRA coefficients: combined debt -1.0 vs -0.7, other running debt -1.3 vs -0.5, credit card -0.9 vs -2.9, combined overdraft -1.0 vs -3.1.
- Table 4 differences (linked self-report vs linked CRA): combined overdrafts 1.35 (95% CI 0.40, 2.33), credit card 1.46 (0.57, 2.38), combined debts -0.32 (-0.83, 0.20), other running debts -0.76 (-1.60, 0.07).
- Household random intercept variance approximately 6.0.
- Physical health coefficients much smaller, mostly near zero; 1-, 2-, 3-month windows gave no substantive differences.

## Stated limitations
- Debt categories in UKHLS and CRA are not equivalent
- Wave 4 cross-sectional weights used because linkage-specific weights were unavailable
- Differences between full and linked samples mix consent and longitudinal attrition
- Both sources have nonclassical measurement error
- Generalization to other survey modes uncertain
- Self-reported debt is binary only, no amounts

## Stated future work
- Linkage-specific weighting adjustments
- Use of monthly CRA histories for debt trajectories and temporal ordering of debt and health

## Claims and support
Consent to linkage is selective by age, partnership, tenure, employment, birthplace | application | Table 1
Linked consenters report more debt than nonconsenters | application | Table 2
Agreement between sources varies by debt type | application | Table 3
Self-report and CRA yield different debt-mental health associations, nonclassical error | application / argument | Figure 2, Table 4, Discussion
Debt-health coefficients differ between consenters and nonconsenters, indicating selection | application | Figure 2 and text
Results robust to 1-, 2-, 3-month CRA window | application | supplementary tables (not seen)

## Reader notes
[reader note] Table 3 does not appear consistent with Table 2. For credit card, self-report 18.3% vs CRA 3.7% with misclassification 19.2% implies a self-report-and-CRA overlap of only about 150 people (derived), so sensitivity near 97.2% and PPV 82.4% are impossible with CRA as reference. Back-solving 2x2 cells suggests the row printed as PPV is closer to specificity and the printed NPV row closer to sensitivity (derived, same pattern for other running debt: printed PPV 98.6 vs back-solved specificity about 98.7). The row labels or the reference direction appear swapped, and the text interpretation (sensitivity above 90%, underreporting) is built on them.
[reader note] Text and Table 4 disagree. The text gives credit card -0.9 vs -2.9 and combined overdraft -1.0 vs -3.1 (differences about 2.0 and 2.1, derived), but Table 4 prints 1.46 and 1.35 for linked self vs CRA; the credit card 1.46 also duplicates the full-sample column. The nonconsenter-vs-CRA credit card value 1.97 matches the text, so columns may be mislabelled.
[reader note] Table 1 weighted vs unweighted education is very different (GCSE and A levels 51.7% vs 35.5%; degree 35.9% vs 52.1%), contradicting the text that weighting had minimal effect. Counts differ by one between the text (37,167; 26,466) and tables (37,168; 26,467). Percentages of eligible respondents (56.9%, 22.7%) do not follow from the stated eligible total of 51,579 and the exclusions given.
[reader note] Selection inference: with Model 2 adjusting for all covariates on which consent depends, covariate-dependent selection alone does not bias the debt coefficient if the mean model is correct; coefficient differences between consenters and nonconsenters therefore reflect effect heterogeneity or selection on unmeasured factors, not demonstrated selection bias. The consent sample is also conditional on remaining in the panel to Wave 10, so it is not selection into consent alone, and weights from Wave 4 do not adjust for it. No test of interaction with consent is reported.
[reader note] Differences between estimates from overlapping samples (full vs linked) and from two debt measures in the same people are correlated; the paper does not state how covariance was handled for the difference intervals. Posterior probabilities are not a multiplicity control: 8 debt types, 3 comparisons, 2 outcomes with no adjustment.
[reader note] Priors look mismatched to the data: an intercept prior N(0,2^2) when MCS has mean about 50 and SD 10, and a household SD prior with scale 0.5 while the reported variance of about 6.0 implies SD about 2.4 (derived). With 37,000 observations the likelihood dominates, but the stated prior sensitivity analysis is absent. Also, how brms handled survey weights in a Bayesian likelihood (pseudo-likelihood, no design-based variance, clustering of households within PSUs) is unclear.
[reader note] CRA is used as reference for agreement statistics, yet the paper argues neither source is truth. With no gold standard, sensitivity and specificity are not identified; latent class models or bounds (Hui and Walter 1980; Oberski et al. 2017 style MTMM) would give an honest assessment. Binary indicators with a 3-month window and CRA debt measured 2012-13 from records retrospectively reported in 2024 add timing and coverage concerns. The mismatch of category definitions (store cards, authorized vs unauthorized overdraft) is acknowledged but not quantified.
[reader note] For a binary exposure with misclassification, OLS slope bias depends on differential error: nondifferential error attenuates by a factor involving sensitivity+specificity-1, but the sign flip is possible under differential error; with CRA credit card prevalence only 3.7% a small group drives the -2.9 estimate and variance is large. Causal language is avoided but reverse causation (poor mental health to debt) is not discussed.
