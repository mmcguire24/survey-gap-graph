---
paper_id: jrsssa-qnaf032
doi: 10.1093/jrsssa/qnaf032
title: Operation allied force: unintended consequences of the North Atlantic Treaty Organization bombing on children's outcomes
authors: ["Lara Lebedinski", "Giuseppe Migali", "Milos Popovic", "Suncica Vujic"]
journal: JRSS A
date: 2026-04
source_url: https://eprints.lancs.ac.uk/id/eprint/228466/1/bombing-draft_v18_JRSSA_version.pdf
source_version: submitted version (author draft dated February 26, 2025) from institutional repository, CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["all numbered tables (Tables 1-9) and figures (Figures 1-6) are absent from the extracted text; coefficients are known only from the prose", "Online Appendix / Supplementary Material (Tables A1-A8, Figures A1-A2, bombing data collection) not available", "equations (1)-(3) partly garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Does exposure in utero to the 1999 NATO bombing of Serbia worsen birth weight and stillbirth outcomes, and later primary-school grades and secondary-school track choice?

## Setup and estimand
Treated children were in utero for the whole 78-day bombing and born between June 10 and October 31, 1999. Short-term estimand: effect on binary birth-weight indicators and stillbirth, from a before/after contrast (June-October versus January to mid-March, 1999 versus 1998), a quasi difference-in-differences in which every child in Serbia is treated and there is no spatial control. Long-term estimand: ATE of in utero exposure on teacher marks and secondary school track, comparing the June-October 1999 cohort with the same months of 1998 or 2000 using inverse probability weighted regression adjustment.

## Data
(1) National birth registry of the Statistical Office of Serbia, whole population of births, individual level, birth weight in 11 categories, mother and (where available) father characteristics; main years 1998 and 1999, robustness back to 1996; restricted access (statistical office). Treated group 27,154 (23,536 with father data). Stillbirths recorded only after the 27th gestational week; 143 in the 1998 window and 108 in the 1999 window. (2) Serbian Ministry of Education data on all pupils finishing primary school (school cohort 2014), teacher marks 1-5 in mathematics, Serbian and behaviour, secondary track preference and enrolment; only gender and birth date/municipality as covariates; restricted. (3) Hand-coded bombing data from media reports for 4,721 settlements in 160 municipalities, days bombed 0 to 35; stated to be novel, access not stated. (4) MICS 2000 comparison of mothers (appendix). The birth and school files cannot be linked at individual level.

## Methods
Equation (1): linear probability regression of the outcome on treated-months x 1999 interaction, 1999 dummy, calendar-month and municipality fixed effects, child and parent covariates, municipality-clustered standard errors; father covariates multiply imputed (50 datasets). Equation (2): conditional before/after nearest-neighbour propensity score matching (probit on 1998 attributes), Abadie-Imbens analytical standard errors. Spatial variants: bombed versus non-bombed municipalities; bombed settlements versus most distant decile of non-bombed settlements; within-bombed analysis by minimum days of bombing. Robustness: widened birth windows, placebo years 1996-1997 and 2000-2002, event study. Education: IPWRA with probit propensity on gender, birth month and municipality, school-clustered errors; causal mediation through below-average birth weight using daily aggregated means merged on birth date; placebo cohort 1998 versus 1997 (1997 versus 1996 in appendix); Oster bounds.

## Assumptions (as stated or clearly required)
- Bombing was unforeseeable, so no selection into pregnancy
- Absent bombing, June-October 1999 births would follow the same trend as January to mid-March 1999 births relative to 1998 (parallel trends)
- Conditional independence and common support for matching and IPWRA
- No compositional change in births (fertility postponement, stillbirth selection) for the treated cohort
- Teacher marks are comparable across cohorts (teachers stable)
- Mediation: sequential ignorability, and aggregated daily data stand in for individual data

## Evaluation design
Observational quasi-experiment with whole-population registers; checks by alternative control groups, window changes, pre/post placebo years, covariate balance after matching, heterogeneity splits, intensity by days of bombing, Oster sensitivity.

## Key results (with numbers)
- Children in utero during the bombing were 2.1pp more likely to be born below 3500g and 1.0pp less likely to be born at 4000g or above (abstract: 2pp and 1pp)
- No effect on low birth weight (< 2500g) or stillbirth; only 5% of affected children had low birth weight
- Bombed versus non-bombed municipality or settlement contrasts show no difference; the authors read this as spillover contamination and a common war effect
- Within bombed settlements the below-average effect is 1.5pp (at least 1 day), 1.7pp (at least 2 days), 3pp (at least 5 days) and 3.8pp (10 days or more); for high birth weight about 1.2pp, peaking at -1.7pp after 5 days and then disappearing
- Continuous days-bombed interaction (triple difference) finds no effect
- Heterogeneity: larger adverse effects for male infants, married parents, higher birth order and urban settings
- Long term: mathematics grade about -0.9% (about -0.03 points) and Serbian about -0.6%, both about 0.03 SD; about 1pp lower preference for and enrolment in the 4-year track
- Mediation: indirect effect via below-average birth weight significant only for behaviour, with a negative sign offsetting a positive direct effect
- Oster: with R2max = 1 and delta = 1 no effect remains significant; mathematics and first choice stay significant up to delta = 0.254; effects stay significant for R2max up to 0.3 at delta = 1
- Cinelli-Hazlett robustness value RVq = 2% (not reported in detail)

## Stated limitations
- Not a standard difference-in-differences: no proper spatial variation in 1999
- Placebo tests for post-bombing years may be invalid because of compositional effects from delayed fertility
- Few covariates in the education data; test scores unusable (cohort fully exposed, 2013 exam leaked)
- Mechanism (maternal stress) is a residual, not tested; direct effect of bombing on education not decomposed
- Teacher assessments may flatter the cohort, so effects may be understated
- Birth and school data cannot be linked individually; no data on miscarriages

## Stated future work
None stated explicitly; the paper calls for policy to mitigate in utero harms after large-scale disasters.

## Claims and support
In utero exposure raised below-average birth weight by 2.1pp and cut high birth weight by 1.0pp | application | Table 3, Figure 3
No effect on low birth weight or stillbirth | application | Table 3
No spatial difference because all mothers are treated (common war effect) | argument | Tables A2-A6, Table 5 Panels C-D
Effect rises with bombing intensity | application | Table 5 Panels A-B
Parallel pre-trends hold | application | Figure 2, Figure 6 placebo
Lower mathematics and Serbian marks and fewer 4-year track choices | application | Table 8
Effects are robust to unobservables | application | Oster test, Table A8
Birth weight is not the main channel for educational effects | application | Table 9
Maternal stress is the transmission channel | citation | cited literature

## Reader notes
[reader note] The identifying contrast is one calendar window in one year against three other windows, so the design has effectively a single treated period; municipality-clustered standard errors do not capture common time shocks to that one cohort, and inference on 2 x 2 cell means with one treated year is fragile (cf. Bertrand-Duflo-Mullainathan 2004, Conley-Taber 2011). Randomisation or placebo-in-time distributions would be a more honest basis.
[reader note] The abstract says a 1pp decrease in preference for academic secondary schools while the introduction says a 1pp increase in preference for vocational schools relative to grammar; these are consistent only if the preference is binary, which the text implies but never states; the reporting should be checked against Table 8.
[reader note] The intensity result (rising effects with days bombed within bombed settlements) conflicts with the null on the continuous days-bombed interaction and with the null bombed versus non-bombed contrasts; the authors explain the nulls as spillover contamination, which makes the spatial test unfalsifiable. Restricting to settlements with at least k days changes the sample as well as the exposure, so the pattern could be composition (urban areas) rather than dose.
[reader note] The outcome '70% increase ... jumps to 3pp' compares 1.7pp to 3pp, which is closer to 76%; and the 10-day effect of 3.8pp is based on a shrinking, mostly urban sample with no reported standard errors in the text.
[reader note] Four outcomes, many subgroup splits, intensity thresholds 1 to 10 days and several specifications are reported without any multiplicity control; the heterogeneity finding that married-parent children are more affected is contrary to expectation and is explained post hoc.
[reader note] Seasonality: June-October births have different conception seasons and maternal characteristics from January to mid-March births; the year-differencing handles fixed seasonality but not a year-specific seasonal pattern, and the propensity score uses 1998 attributes only, so the counterfactual for 1999 is not checked on 1999 covariates (the text says covariate differences are small but statistically significant).
[reader note] The linear probability model for rare outcomes (stillbirth, 5% low birth weight) and the 11-category birth weight data are coarse; the thresholds 3500g and 4000g are chosen after inspecting the distribution (data-driven outcome definition), which inflates apparent significance.
[reader note] Education analysis: with a single exposed cohort (born June-October 1999) and controls from 1998 or 2000, any cohort-specific school-level shock (e.g. grade inflation, teacher assessment practice) confounds the estimate; the 1999 cohort is not compared to a within-cohort unexposed group. Standardised effect of about 0.03 SD is tiny and teacher marks are coarse integers 1 to 5; the percent effect is computed relative to the mean mark.
[reader note] The IPWRA propensity model uses gender, birth month and municipality only; with birth month in the propensity model and treated defined by month window, positivity is near-violated by construction (treatment is a deterministic function of birth date within the pooled sample), so IPWRA adds little beyond regression adjustment.
[reader note] Mediation on daily aggregated means is an ecological regression (about a few hundred dates) with an exposure that is perfectly collinear with period; sequential ignorability for birth weight is not plausible, and the cited offsetting indirect effect for behaviour is uninterpretable. The Oster delta bound is formally an omitted-variable heuristic and with R2max = 1 and delta = 1 the effects vanish, so the 'robust' conclusion rests on a more lenient choice of R2max.
[reader note] Survivorship: stillbirths are only recorded from week 27 and miscarriages are unobserved; a fall in stillbirths in the treated window (143 versus 108) is a selection signal that is dismissed, yet if frail fetuses were lost the birth weight effect would be biased in an unknown direction (bounds in the spirit of Lee 2009 are available).
[reader note] Multiple imputation of father characteristics uses a multivariate normal model for binary and ordinal variables and parental marital status; treated and control windows are pooled in imputation.
