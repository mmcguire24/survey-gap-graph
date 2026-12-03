---
paper_id: jrsssa-qnae106
doi: 10.1093/jrsssa/qnae106
title: Does ad hoc language training improve the economic integration of refugees? Evidence from Germany's response to the Syrian refugee crisis
authors: ["Moritz Marbach", "Ehsan Vallizadeh", "Niklas Harder", "Dominik Hangartner", "Jens Hainmueller"]
journal: JRSS A
date: 2025-10
source_url: https://researchonline.lse.ac.uk/id/eprint/126883/1/qnae106.pdf
source_version: accepted version as served by the LSE institutional repository (the file header says published version), CC BY-NC; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["online supplementary material (Tables S1-S6, Figures S1-S16) not in the text file", "Figures 1-4 are images; only captions were read", "the doubly robust DID formula is garbled in extraction", "Table 1 running-variable row is split across lines"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Did Germany's rapidly built, short ad hoc language course for refugees (2015-2016 arrivals) raise employment, and is a null result specific to that programme or general to language training during a mass-arrival crisis? A pre-existing, longer programme is used as contrast.

## Setup and estimand
Ad hoc programme: eligibility for the course depended on registration on or before 31 December 2015, so a sharp-in-eligibility regression discontinuity compares arrivals just before and after the date. Estimand is the intention-to-treat effect of eligibility on monthly employment, separately for months 6 to 22 after arrival. Programme participation is not observed in the register. Pre-existing programme: staggered-adoption difference-in-differences with enrolment month as treatment timing; estimand is the ATT by months since enrolment.

## Data
Integrated Employment Biographies (IEB) combined with Statushistorik Zuwanderung (SHZ), administrative social-security and migration records of the Federal Employment Agency, held by IAB. Monthly panel of refugees from Syria, Iran, Iraq and Eritrea, registered June 2015 to June 2016, aged 18-35 at arrival: 210,369 refugees, 5,487,256 person-months. For the DID analysis a random person sample of 50,000 refugees (1,335,073 person-months) restricted to those eligible for the ad hoc programme. Outcome 'Has job' (full-time or marginal employment), plus two alternative outcomes. Covariates: age, education indicator, origin, gender. Restricted access: on-site at IAB only; replication code promised on Harvard Dataverse.

## Methods
RDD: local linear regression with triangular kernel on distance in days from the cut-off, MSE-optimal bandwidth (Calonico et al., 2014), heteroskedasticity-robust plug-in variance, run month by month. One-sided inferiority tests against a prespecified effect size. Robustness: outcome types, covariates, attrition imputed as zero, bandwidth and specification, one-sided doughnut, excluding pre-existing programme enrollees, subgroups. DID: imputation estimator with interactive fixed effects (two factors, Bai 2009; Liu et al. 2024), block bootstrap clustered by refugee; and the Callaway and Sant'Anna doubly robust estimator with never-treated and not-yet-treated controls.

## Assumptions (as stated or clearly required)
- RDD: no manipulation of the registration date and continuity of potential outcomes at the cut-off; supported by covariate balance placebo tests (supplement)
- RDD: eligibility affects employment only through the programme (ITT interpretation); no other policy changes at the same date
- DID imputation: correct factor-augmented model for untreated outcomes and strict exogeneity of the error to treatment assignment, implying conditional parallel trends
- CS DR: conditional parallel trends or a correct propensity model for cohort membership
- No anticipation and no spillovers (implicit)
- Attrition (about 3.2%) is ignorable or handled by zero imputation

## Evaluation design
Observational quasi-experimental analysis of administrative data; no simulation. RDD validated with covariate balance at the threshold and a take-up check from a secondary dataset; DID validated by pre-treatment F-tests and event-study plots.

## Key results (with numbers)
- About 230,000 refugees, approximately 38% of the eligible arrival population in 2015, enrolled in the ad hoc programme, at a cost of about 400 million Euros
- Estimated participation rate drops by about 21 percentage points at the cut-off
- Average MSE-optimal bandwidth is 28 days
- RDD, month 7: estimate 0.03, 95% CI -0.34 to 0.40; month 12: -0.00, CI -0.75 to 0.75; month 17: -0.92, CI -2.17 to 0.33; month 22: -2.01, CI -4.14 to 0.12
- Months 19 and 20 are negative and significant at 95% but not robust across specifications; authors read the result as a null, not a negative effect
- Inferiority tests reject effects of 1.5 percentage points or larger with p-values <0.05 for all months except 21
- Pre-existing programme, month 12 after enrolment, all jobs: imputation estimator 4.8 percentage points (SE 0.9); CS DR 4.4 percentage points (SE 0.9)
- Mean of 'has job' is 0.07 in the ad hoc sample; the pre-existing programme enrolment mean is 0.02

## Stated limitations
- No variation in programme components, so the relative contribution of duration, certification and quality cannot be separated
- Only employment outcomes are observed, not linguistic, psychological, political or social integration
- Selection into the pre-existing programme (slightly higher share of Syrians and educated refugees) may contribute to the contrast
- Participation in the ad hoc courses is not observed in the register

## Stated future work
- Disentangle programme features (duration, certification, class composition)
- Determine the optimal level of programme comprehensiveness
- Study other integration dimensions

## Claims and support
- Ad hoc programme had no discernible effect on employment 6 to 22 months after arrival | application | Section 5, Figure 3, supplement
- Null is not due to lack of power; effects of 1.5 percentage points or larger can be rejected | application | inferiority tests, Section 5
- Null is not due to low take-up | application | take-up drop of about 21 percentage points, supplement Figure S2
- Pre-existing programme raised employment by about 4 to 5 percentage points 12 months after enrolment | application | Section 6, Figure 4
- Language courses are not generally ineffective in crises | argument | Discussion, from one contrast
- Differences are due to duration, certification and standards | argument | Discussion, untested
- No manipulation at the cut-off | argument | incentive argument plus balance placebo tests in supplement

## Reader notes
[reader note] The text calls the month-7 CI of -0.34 to 0.40 'narrow', and reports month-22 estimate -2.01 where the mean employment rate is 0.07; the units (percentage points versus proportion) are not stated in the text and must be percentage points for the numbers to be plausible. Units should be stated.
[reader note] The inferiority test rejects 1.5 pp for all months except 21, yet the CIs at months 17 and 22 are several points wide. The test is one-sided, so rejection reflects upper bounds only. The threshold of 1.5 is not justified by a policy-relevant effect size, and no multiplicity control is applied across 17 monthly tests; the 'significant' months 19 and 20 are exactly what one expects from this many tests.
[reader note] The RDD is an ITT of eligibility with a take-up jump of about 21 pp. A fuzzy (Wald) rescaling would multiply effects by roughly five, which makes the bounds on the effect of participation far looser; this is not reported, and take-up comes from a secondary dataset without sampling variance.
[reader note] The running variable is the registration date. Dates cluster near holidays and the end of year when the cut-off sits at 31 December; registration backlogs in the mass-arrival period can shift the recorded date (registration vs arrival date), so a McCrary-type density test is needed. Only covariate balance is cited.
[reader note] Table 1 gives running variable min -152 and max 212 for the ad hoc sample but min 0 and max 212 for the sample said to contain only arrivals before 31 December 2015; the coding of the running variable for the DID sample is inconsistent with the text.
[reader note] The DID treatment (ever enrolled) is self-selected and enrolment is only 2% in the sample. Never-treated and not-yet-treated controls differ in unobserved motivation; interactive fixed effects with two factors (r=2) is a chosen number with no selection criterion reported. Pre-trend F-tests with one significant difference out of nine are weak evidence. Rambachan and Roth (2023) sensitivity bounds on parallel-trend violations would be the standard check.
[reader note] 'Nearly doubled' employment in the conclusion compares 4 to 5 pp against a base of about 0.07 to 0.08; the base is for all months, not the pre-enrolment mean of enrollees.
[reader note] The sample is a random person sample of 50,000 from a register population; clustered bootstrap by refugee ignores regional clustering (state of residence, local labour markets), which likely understates uncertainty.
[reader note] The contrast between the two programmes mixes different identification strategies, estimands (ITT of eligibility vs ATT of enrolment) and populations (all eligible vs self-selected enrollees); the paper's main policy claim that comprehensiveness explains the difference is not identified by this comparison.
