---
paper_id: poq-nfaf009
doi: 10.1093/poq/nfaf009
title: White or Woke Christian Nationalists? How Race Moderates the Link Between Christian Nationalism and Progressive Identities
authors: ["Samuel L. Perry", "Allyson F. Shortle", "Eric Leon McDaniel", "Joshua Briggs Grubbs"]
journal: POQ
date: 2025-Spring
source_url: https://europepmc.org/article/PMC/12166974
source_version: publisher version (open access via PMC)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 and 2 (marginal contrast plots) not in text", "Supplementary Material tables S1-S7 and figures S1-S6 not in text file", "Table 1 and regression tables are flattened by extraction; column assignment inferred from order"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Does race moderate the link between Christian nationalism and self-identification as 'woke' or 'progressive' among US adults?

## Setup and estimand
Association (OLS coefficient) of a 0-20 additive Christian nationalism index, rescaled to 0-1, with self-description as 'woke' or 'progressive' (5-point item with Undecided recoded to the middle), and its interaction with race dummies (White reference). Descriptive and correlational; causal ordering is argued but not identified.

## Data
National Addiction and Social Attitudes Survey (NASAS), Waves 1 and 3, web, fielded by YouGov, opt-in panel with matching to a 2019 ACS frame and propensity/poststratification weights. Wave 1 March 17-April 6, 2022 (4,363 matched and weighted); Wave 3 September 26-October 17, 2022 (2,808), key items asked of a random subsample of 1,775; analytic N 1,770-1,771 after listwise deletion. Cooperation rate 87.6 percent at baseline. Data proprietary; replication data and code on Harvard Dataverse (doi 10.7910/DVN/DP1CEL).

## Methods
Weighted OLS with robust standard errors; controls for age, sex, education, income, South, party, ideology, religious tradition and a religiosity index; models with CN x race interactions (Table 3), separate regressions by race (Table 4) and by party with interactions (Table 5). Cronbach alpha and principal components for the index.

## Assumptions (as stated or clearly required)
- Five-point ordinal outcome can be analysed with OLS (equal spacing; Undecided as midpoint)
- Weighted opt-in YouGov sample is representative given matching and poststratification
- Attrition and item missingness are ignorable (listwise deletion)
- CN index measures the same construct across racial groups
- Single-item racial dummies classify respondents correctly
- Correct linear specification with controls; no unmeasured confounding of the CN-identity link (not claimed causal)

## Evaluation design
Hypothesis tests on interaction terms and on subgroup coefficients, followed by marginal contrast plots; robustness checks reported only in the supplement (alternative index, omitting Undecided, item-by-item models).

## Key results (with numbers)
- Full-sample correlations of CN with woke r = -0.179 and with progressive r = -0.355 (p < 0.001).
- White: woke r = -0.274, progressive r = -0.441 (Table 2). Black: woke r = 0.178 (p = 0.008), progressive r = 0.085 (p = 0.210). Hispanic: woke r = -0.075 (p = 0.279), progressive r = -0.121 (p = 0.079).
- Table 3, woke: CN main effect b = 0.078 (p = 0.062) in Model 1; CN x Black 0.314 (p = 0.005); CN x Hispanic 0.165 (p = 0.118).
- Table 3, progressive: CN x Black 0.337 (p = 0.001); CN x Hispanic 0.296 (p = 0.010); CN x Other race -0.168 (p = 0.037).
- Table 4, woke: White b = 0.020 (p = 0.665), Black 0.353 (p = 0.005), Hispanic 0.243 (p = 0.080).
- Table 4, progressive: White -0.132 (p = 0.018), Black 0.279 (p = 0.017), Hispanic 0.319 (p = 0.036).
- Table 5 interactions significant only among Democrats (woke CN x Black 0.433, p = 0.004).
- Alpha of CN index 0.909 (White 0.921, Black 0.846, Hispanic 0.894). Adjusted R2 0.247 to 0.358 in Table 3.

## Stated limitations
- Only two progressive labels examined
- Cross-sectional, causal order not established
- Could not compare with other common CN scales
- Asian Americans omitted because of small sample
- No data on nativity or national heritage for Hispanic and Asian respondents

## Stated future work
- Other identity labels (liberal, leftist, right-wing, nativist)
- Priming experiments by race
- Oversample Asian Americans; add nativity and heritage items
- Compare alternative CN scales

## Claims and support
Race moderates the CN-progressive identity link | application | Tables 3-4
White Americans show no or negative association | application | Tables 2 and 4
Black Americans more 'woke' as CN rises; Black and Hispanic more 'progressive' | application | Tables 3-4
Patterns consistent across partisan identity | application | Table 5 and supplement
Findings robust to CN measurement choices | none | supplementary tables S5-S6 only, not seen
YouGov opt-in sample comparable to probability samples | citation | footnote 4
CN index functions comparably across races | application | alpha and PCA in footnote 8
Woke is more racially coded as Black, explaining the Hispanic difference | argument | Discussion

## Reader notes
[reader note] The text reports r = -0.0441 for White progressive, while Table 2 prints -0.441; it also cites Table 1 for the bivariate results that are in Table 2.
[reader note] Text gives CN main effect for progressive in Model 3 as b = 0.025, while Table 3 prints -0.025.
[reader note] Sample sizes disagree across tables: White N is 1,193 in Table 1 and 1,194 in Table 2 and 4 (woke); Black is 218 and 220; Table 5 party Ns for progressive are 677, 427, 525 and for woke 677, 427, 526, which sum to well under 1,771 although no exclusion of other-party respondents is explained; the Table 1 income entry 0.05 for Black $200K or more (weighted 0.5) looks like a typo.
[reader note] Table 5 progressive interaction coefficients (0.025 with p = 0.000, 0.018 with p = 0.043) are an order of magnitude smaller than the Table 3 ones and look mis-scaled or mislabelled, so the claim of consistency across parties cannot be checked from the printed table.
[reader note] The Hispanic woke result is read as a difference from Black (p = 0.080 versus 0.005) but the CN x Hispanic interaction is p = 0.118; the difference between significant and non-significant is not itself significant (Gelman and Stern 2006).
[reader note] No multiplicity control across 6 interaction tests in Table 3 and 18 in Table 5; with Hispanic n of about 211, power for interactions is low and Type S/M errors are likely (Gelman and Carlin 2014).
[reader note] Standard errors are 'robust' with weights, but the weights come from opt-in matching and a propensity model; sampling-variance validity is not design-based, and the effect of the weights (unweighted versus weighted means in Table 1 differ) on interaction estimates is not shown.
[reader note] OLS on a five-point ordinal outcome with Undecided coded as midpoint is an untested cardinal assumption; Undecided may mean 'does not know the term' (especially for 'woke'), which would be a different response process. Supplement S4 reportedly omits it, unseen.
[reader note] Interaction inferences depend on measurement invariance of the CN index; lower alpha for Black (0.846) than White (0.921) implies differential attenuation of the slope even if the construct is equal, biasing the interaction toward the larger-reliability group.
[reader note] Conditioning on party and ideology, which are partly consequences of the identities, may be a bad control; the White woke null is attributed to those controls in the text, which shows the estimand is sensitive to specification.
[reader note] Attrition argument (attrition 'largely at random') rests on a comparison of marginal demographics; the loss from 4,363 to 1,775 was mostly by design, and the 87.6 percent cooperation rate is not a response rate in the AAPOR sense for an opt-in panel.
