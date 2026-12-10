---
paper_id: poq-nfad045
doi: 10.1093/poq/nfad045
title: Rural Identity and LGBT Public Opinion in the United States
authors: ["Jack Thompson"]
journal: POQ
date: 2023-Winter
source_url: https://europepmc.org/article/PMC/10748466
source_version: publisher version (PMC open copy, hybrid OA)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-5 (only captions in text; plotted values not visible)", "Supplementary Material sections A-H (full model tables, item wordings, robustness checks)"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does a psychological attachment to rural identity predict less favorable feelings toward LGBT people and lower support for LGBT rights, over and above where a person says they live, and does the effect grow with the strength of rural belonging?

## Setup and estimand
Observational regression association between a binary rural-identity indicator (and, among identifiers, a 5-point importance item) and two outcomes: feeling thermometers (gays and lesbians; transgender people) and a five-item LGBT-rights index. Estimand: adjusted difference in predicted outcome between rural and nonrural identifiers, holding covariates at means. Four hypotheses H1-H4 (H1, H2 main effects; H3, H4 moderation by belonging).

## Data
2020 ANES Time Series Study, mixed-mode (phone and online) probability-based national sample of US adults; full N = 8,280; analytic sample limited to postelection wave respondents, N = 7,499; postelection reinterview response rate 73.2 percent (AAPOR RR1). Public data; replication files on Harvard Dataverse. No geocodes available.

## Methods
Weighted (ANES postelection weight) regressions with listwise deletion of item nonresponse and don't-know answers. Separate models per thermometer; LGBT-rights index from five items (Cronbach's alpha = 0.75), plus item-by-item models; interaction of rural identity with belonging; predicted values with 95 percent confidence intervals. Controls: subjective place of residence (rural, small town, suburb, city), anti-statism, contact with LGB people, party ID, ideology, race, age, sex, LGB identity, education, income, Evangelical Protestant, service attendance, region. Robustness (in supplement): ordinal identity item, collapsing small-town and rural identity.

## Assumptions (as stated or clearly required)
- Selection into analytic sample and item response ignorable given covariates (listwise deletion)
- Linear additive specification, interval-scale treatment of thermometer and ordinal items and index
- Single-item self-classification measures rural identity without error
- Controls (party ID, ideology, anti-statism) are not consequences of rural identity
- Survey weights adequately correct postelection nonresponse

## Evaluation design
Hypothesis tests on regression coefficients and interaction terms; contrast of the rural-identity gap with the subjective-urbanicity gap and with party and religion gaps; item-level models; robustness checks in the supplement.

## Key results (with numbers)
- Gay and lesbian thermometer: nonrural identifiers 67.33, rural identifiers 63.24, difference 4.09 (p = .001); city versus rural residence 67.33 versus 64.43, difference 2.90.
- Transgender thermometer: 61.30 versus 57.54, difference 3.76 (p = .001); city versus rural residence 61.30 versus 60.29, difference 1.01.
- Strong Democrat versus strong Republican gap: 8.23 (gays and lesbians) and 10.20 (transgender); Evangelical versus non-Evangelical gap: 7.28 and 5.28.
- LGBT rights index (0 to 1): nonrural 0.71, rural 0.66, reported gap 5.00 points (p = .001); city 0.71 versus rural residence 0.70, reported gap 0.10 points.
- Item level: rural identity not significant for the religious-refusal wedding services item, significant for the other items (80 percent).
- Moderation: gay and lesbian thermometer interaction not significant; transgender thermometer interaction p = .001, rating 61.69 at lowest versus 53.64 at highest belonging (8.05 point decrease); rights index interaction p = .010, 0.69 versus 0.64.
- Among rural identifiers, 58.67 percent live in a rural area, 8.28 percent in a city, 7.20 percent in a suburb, 21.21 percent in a small town (weighted).

## Stated limitations
- No measure of whether rural identifiers perceive LGBT people as urban-affiliated, so the proposed mechanism is untested
- No geocodes, so only subjective urbanicity can be controlled
- Belonging item lacks shared-fate and perceived-discrimination components
- Item-level results not consistent across items

## Stated future work
- None stated explicitly; the author recommends adding place-based identity controls in LGBT opinion research

## Claims and support
Rural identity predicts lower thermometer ratings of gays and lesbians and of transgender people (H1) | application | Figure 2
Rural identity predicts lower support for LGBT rights (H2) | application | Figure 3
Stronger rural belonging deepens the effect (H3, H4) | application | Figures 4 and 5; holds for transgender thermometer and index only
Effects are small relative to party ID and religion | application | Results section, thermometer contrasts
Rural identifiers net-positive toward LGBT people, so officials passing anti-LGBT laws are out of step with electorate | argument | Conclusion; no data on officials or district opinion
Rural identity matters more than subjective residence | application | coefficient and predicted-value comparison, no formal test of the difference
LGBT people are an urban-affiliated outgroup for rural identifiers | argument | theory; author states data cannot test it

## Reader notes
[reader note] The index gap is described as 5.00 points while predicted values are 0.71 and 0.66 on a 0 to 1 scale, and the residence gap is described as 0.10 points for 0.71 versus 0.70; units are mixed (hundredths of the scale versus scale points) and the text mislabels a linear-model prediction as a predicted probability.
[reader note] The nonrural-identifier prediction equals the city-resident prediction exactly (67.33 and 61.30), which suggests a common reference category or identical baseline in the margins; the paper does not explain this, and the comparison of the two gaps is not a test of equality of coefficients.
[reader note] The conclusion claims consistent evidence for H1 to H4, yet the belonging interaction is not significant for the gay and lesbian thermometer and one of five policy items is null; the abstract's summary overstates support.
[reader note] No multiplicity control across two thermometers, a five-item index, five item models, and several interactions; a Holm or Benjamini-Hochberg adjustment would be easy and the p = .010 interaction is the most vulnerable.
[reader note] Conditioning on party ID, ideology and anti-statism may be over-control if rural identity shapes these (post-treatment or mediators); the estimates are then conditional associations, not effects of identity. No causal design; the word effect is used loosely.
[reader note] Listwise deletion of don't-know and nonresponse items, combined with a 73.2 percent reinterview rate and postelection restriction, relies on weights and ignorability; no sensitivity analysis or imputation is reported. Treating don't know as missing for sensitive items may also be informative (social desirability on LGBT items, mode differences phone versus web).
[reader note] Thermometers and a mixed index (binary and three-category items, alpha 0.75) are treated as interval; ordinal or Tobit-type checks would test this. Whether standard errors use the ANES design variables (strata, clusters) is not stated; weights alone do not give design-valid variance (Lumley-style linearization or replicate weights).
[reader note] A 'small effect' claim is made without equivalence testing or a stated smallest meaningful difference; a 4.09 point gap on a 101-point scale with confidence intervals could be judged against a TOST margin.
[reader note] Single-item rural identity with 58.67 percent of identifiers living in rural areas: misclassification of identity and the correlation between identity and residence (collinearity) are not examined.
