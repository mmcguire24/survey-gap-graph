---
paper_id: poq-nfaf021
doi: 10.1093/poq/nfaf021
title: Do Personality Traits Predict Voter Attitudes When Politics Is Structured Around Conflict? Lessons from Israel
authors: ["Naama Rivlin-Angert", "Alon Yakter", "Lior Sheffer"]
journal: POQ
date: 2025-Summer
source_url: https://europepmc.org/article/PMC/12369942
source_version: publisher version (open access via PubMed Central)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material sections A-F (sampling, instrument, validity checks, robustness, mediation sensitivity) not in the text file", "Figure 1 and Figure 2 not visible (only captions)", "Table 3 and Table 5 flattened by extraction; cell alignment inferred from order"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do the Big Five personality traits relate to policy attitudes and left-right orientation the same way when politics is organised around an ethnonational conflict (Israel) rather than social and economic liberal-conservative divisions?

## Setup and estimand
OLS regressions of four standardised outcomes (social, economic, conflict attitudes, left-right self-placement; higher means more left or dovish) on five Big Five scores rescaled 0 to 1, with and without sociodemographic controls. Estimand: conditional linear association of each trait. A causal mediation analysis (Imai et al.) decomposes the Conscientiousness-conflict association into an indirect part through three mediators and a direct part. A side exploration correlates country-level R2 of personality on political orientation with the share of dominant ethnic groups.

## Data
Original web survey of Jewish Israeli adults from a multiwave online panel; attitudes and demographics fielded in waves 1 and 2 (January 28-February 17, 2019 and February 27-March 6, 2019), Big Five in wave 11 (June 11-26, 2020); final sample 925 respondents, unweighted; panel is younger, more educated and more secular than the Jewish population. Arab citizens excluded. Replication data public (Harvard Dataverse). Side data: HEXACO and left-right data from Lee et al. (2018), 33 countries, 2014-2016, shared by an author, plus the Ethnic Power Relations dataset (public).

## Methods
30-item Big Five battery (six items per trait; Cronbach alpha between 0.72 and 0.84); single-item issue questions on a four-point scale and a seven-point left-right scale, all standardised; OLS with listwise deletion; Cramer's V between issue items from 0.07 to 0.3; causal mediation with quasi-Bayesian intervals from 1,000 simulations and sensitivity analyses in the supplement; cross-country correlation of R2 with the dominant-group population share.

## Assumptions (as stated or clearly required)
- Linear additive conditional mean given traits and controls
- Personality traits are stable and prior to attitudes, although attitudes were measured earlier than traits
- Sequential ignorability for the mediation analysis (acknowledged as unverifiable)
- Single items validly represent each issue domain
- Unweighted sample with controls is adequate to handle the sample imbalance
- Measures comparable across the 33 countries in the side analysis

## Evaluation design
Descriptive regression comparison of coefficients across outcomes (Table 3 and Figure 1), a hypothesis table (Table 5), mediation analysis (Table 4), and an exploratory cross-country correlation. No multiplicity correction; a footnote argues it is unnecessary.

## Key results (with numbers)
- Social attitudes: R2 rises from 0.017 (traits only) to 0.402 with controls; traits weaken once controls enter (Agreeableness -0.724 to -0.223, Openness 0.791 to 0.380)
- Economic attitudes: Agreeableness 1.986 (p 0.000) without and 1.475 (p 0.000) with controls; Stability -0.773 and -0.479 (p 0.041)
- Conflict attitudes: only Conscientiousness is significant, -0.540 (p 0.068) and -0.598 (p 0.031); R2 0.005 and 0.257
- Left-Right: Conscientiousness -0.783 (p 0.008) and -0.768 (p 0.005); R2 0.012 and 0.263
- N is 924 without and 816 with controls
- Mediation (Conscientiousness to conflict): authoritarianism ACME -0.255 (p 0.000), ADE -0.310 (p 0.290), total -0.564 (p 0.040), proportion mediated 43.5%; in-group favoritism ACME 0.001 and out-group resentment ACME 0.000
- Authoritarianism battery alpha 0.55; correlation with Conscientiousness r = 0.08 (p = 0.01)
- Cross-country: correlation between personality R2 and dominant-group share r = 0.39, p = 0.02
- Authors state the design can distinguish effects as small as 0.4 standard deviations

## Stated limitations
- Observational data; mediation rests on unverifiable sequential ignorability
- Crude mediator measures
- Low power for small coefficients, so nulls are not evidence of no effect
- Single country, Jewish majority only
- Sample younger, more educated and secular than the population
- Cross-country evidence is rough

## Stated future work
- Comparative studies in other conflict settings
- Facets of Conscientiousness and emotions
- Minority (Arab) respondents
- Fuller causal tests of mechanisms

## Claims and support
- Personality is a weaker predictor of policy attitudes than sociodemographics in Israel | application | Table 3 R2 comparison
- Conscientiousness is the only trait linked to conflict attitudes | application | Table 3 models 5-6
- The link operates largely through authoritarian tendencies | application | Table 4, under sequential ignorability
- Left-Right orientation mirrors conflict attitudes in its personality profile | application | Table 3 models 7-8, Figure 1
- Personality predicts orientation better where ethnic exclusion is lower | application | Figure 2, correlation across countries
- Multiplicity correction is unnecessary | citation | footnote 4

## Reader notes
- [reader note] The conflict coefficient for Conscientiousness without controls has p 0.068, yet the text treats it as the consistent significant result; it clears 0.05 only in the controlled model, and with about twenty coefficient tests per outcome family no correction is applied (footnote 4 appeals to Gelman, Hill and Yajima 2012). A Holm or Benjamini-Hochberg check from the printed p-values is feasible.
- [reader note] Table 4 reports proportion mediated 43.5%, whereas ACME over total effect from the same table is -0.255 over -0.564, about 45% (derived by reader). The gap may reflect a mean of simulated ratios versus a ratio of means, but it is unexplained. The text says almost half.
- [reader note] Text gives 925 respondents and Table 3 gives N of 924 and 816; the drop of roughly 108 with controls (derived) means complete-case analysis whose missingness is not examined.
- [reader note] The mediator (child-rearing battery) has alpha 0.55 and correlation with Conscientiousness of only r = 0.08; classical measurement error in a mediator biases ACME toward zero and ADE toward the total, and a large ACME is surprising given such a weak first-stage correlation. Mediators and outcomes were measured in wave 2 and the trait in wave 11, so temporal ordering is the reverse of the causal story, which strains the first part of sequential ignorability.
- [reader note] Footnote 6 states a minimum detectable effect of 0.4 standard deviations, so most nulls (Openness, Agreeableness, Extraversion on conflict) are uninformative; the text nevertheless reads them as weaker than the literature. Equivalence tests (TOST) are the right tool.
- [reader note] The sample is unweighted and opt-in/panel with attrition; with controls for age, education and religion this addresses selection only under ignorability given those covariates, and coefficients are conditional so population-level association may differ if effects vary with them. No interaction or reweighting check is shown in the main text.
- [reader note] Cross-country R2 depends on each country's sample size and number of predictors (HEXACO has six traits); with 33 countries the r = 0.39 correlation carries wide uncertainty and R2 is not adjusted. Ethnic-exclusion share is also correlated with development level.
- [reader note] Single four-point items treated as interval (OLS on standardised ordinal outcomes), and the traits are scored 0 to 1 so coefficients are per full range, which is far outside the SD of 0.10 to 0.15; per-SD effects are small.
