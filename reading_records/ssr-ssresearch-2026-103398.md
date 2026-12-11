---
paper_id: ssr-ssresearch-2026-103398
doi: 10.1016/j.ssresearch.2026.103398
title: 'Reading between the lies': Reading achievement, socioeconomic inequality, and adolescents' resistance to misinformation
authors: ["Mobarak Hossain", "Jason Jabbari"]
journal: Social Science Research
date: 2026-09
source_url: https://researchonline.lse.ac.uk/id/eprint/140232/1/1-s2.0-S0049089X26000918-main.pdf
source_version: repository copy (LSE Research Online, CC BY), flagged as submittedVersion in the index but the file header says published version; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-4 (only captions and the authors' description seen)", "Online Supplement Tables S1-S4", "minus signs appear lost in the extracted tables (interaction coefficients and some constants print without sign)", "Table 2 Model 4 country-level variance and constant look garbled or on a different scale"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How is reading achievement associated with adolescents' self-reported resistance to online misinformation across countries, and does the association differ by socioeconomic status?

## Setup and estimand
Outcome: a standardized first principal component of eight four-point Likert items on checking, comparing, discussing, flagging and sharing online information (two reverse-coded). Predictor: PISA 2022 reading score (divided by 100) and within-country ESCS quintiles. Estimands are conditional associations: reading slope, SES gaps, and their interaction. Authors call findings descriptive.

## Data
PISA 2022 student questionnaire and achievement data, 49 countries, 232,901 students in 11,221 schools, age 15; country covariates from WIID (Gini), World Bank (log GDP per capita) and V-Dem liberal democracy index. Public access.

## Methods
Three-level linear mixed model (student, school, country) with random intercepts; stepwise covariate blocks; country fixed-effects two-level model; OLS with school fixed effects; SES quintile by reading interaction; robustness with mathematics and science scores and a PCA general achievement score (supplement). Cronbach alpha for the index.

## Assumptions (as stated or clearly required)
- Index is unidimensional and comparable across countries
- Self-reports reflect actual behaviour
- Linear reading effect with common slope within SES quintile
- Random intercepts independent of covariates and normal
- Sampling design (weights, clustering, plausible values) can be ignored or is handled as stated
- Index scale is interval, so interactions are meaningful

## Evaluation design
Observational regression on one cross-section; robustness by alternative estimators and alternative achievement measures; no sensitivity analysis for omitted variables; no weights, variance combination over plausible values or design-based variance described.

## Key results (with numbers)
- Most students compare sources and check accuracy (about 70 percent each); about half flag made-up information; fewer than 40 percent say they trust what they read online
- Model 2: a 100-point rise in reading is associated with a 0.09 standard deviation rise in resistance
- Fully adjusted multilevel coefficients range between 0.05 and 0.06; country fixed effects give 0.05
- Model 9: 5th quintile about 0.30 standard deviations above 1st among the lowest-achieving readers; 5th by reading interaction 0.02 (p < 0.001)
- Predicted Q5-Q1 gap about 0.27 at low reading, roughly 0.06 at the top where the interval includes zero
- Cronbach's alpha = 0.82
- Variance mostly at student level; school variance 0.01, student variance 0.78 in later models

## Stated limitations
- Unobserved characteristics such as personality and political ideology; findings are descriptive
- Cross-sectional data
- Self-reported behaviours may differ from actual ability (discussion)

## Stated future work
- Longitudinal data on change over time
- Additional student characteristics
- Linking behaviours to actual tests of misinformation resistance

## Claims and support
Reading achievement is positively associated with resistance | application | Table 2
SES gap is largest at low reading and not significant at the top | application | Table 3, Fig. 4
Gains in reading help disadvantaged students more (compensatory model) | argument | Discussion
Most variation is at student level, country context matters little | application | variance components Tables 2-3
Results hold for mathematics and science | application | Supplement Table S3 (not seen)
Results are not driven by index construction (additive index) | none | stated, no table shown

## Reader notes
[reader note] No mention of PISA final student weights, replicate weights (BRR/Fay) or two-stage school sampling; mixed-model standard errors assume model-based clustering, and school sampling probabilities in PISA are informative (Rutkowski et al. 2010; Pfeffermann et al. 1998).
[reader note] Reading is given as ten plausible values, but the text does not say how they were used (single, averaged or combined by Rubin rules); averaging or using one value understates uncertainty and biases interactions (Wu 2005; von Davier et al. 2009).
[reader note] The SES by reading interaction is tested on an index built from four-point ordinal items by PCA; interactions are not invariant to monotone transformations of the outcome (Loftus 1978), and ceiling compression at high resistance can mimic a narrowing gap. No latent-variable or ordinal model is tried.
[reader note] Alpha of 0.82 does not establish unidimensionality or cross-country invariance (A.invariance); the index mixes verification, discussion and sharing behaviours, and country comparisons in descriptives rest on invariance that is not tested.
[reader note] Table 3 main SES effect for the 5th quintile is at reading score zero, which is outside the data unless reading is centred; the text then quotes about 0.30 and about 0.27 as the low-reading gap. The paper does not say whether reading was centred, so Table 3 main effects are hard to interpret. Also, [derived, not in paper] a gap of about 0.30 shrinking by 0.02 per 100 points would not reach about 0.06 at the top of the range unless the printed interaction is heavily rounded, so Fig. 4 and Table 3 cannot be reconciled from printed numbers.
[reader note] Model 11 5th quintile interaction is not significant while Model 9 reports p < 0.001, so the 'gap closes at the top' claim is estimator-dependent; and quintile-specific interactions are four tests per model with no multiplicity control.
[reader note] Table 2 Model 4 shows a country-level variance and a constant on a different scale from other models, which looks like a typing or scaling error (P.reporting). Minus signs are lost in the extraction so signs of interactions were taken from the prose.
[reader note] Reading and ESCS are both measured with error and are correlated; ESCS quintiles are within country, so SES-by-reading effects mix within-country and composition differences. Controls such as ICT access and grade repetition are post-treatment for reading and may bias the reading coefficient.
[reader note] The statement that 'nearly one-third' share made-up information without flagging is based on an item whose wording ('share made-up information') invites social-desirability response; the survey-methodology implication is that self-reported prevalence is a lower bound.
[reader note] Method has limited transferable novelty: standard multilevel regression. Questions stay in the paper's setting but concern survey-data issues (weights, plausible values, invariance) that connect to large-scale assessment practice.
