---
paper_id: obes-obes-70144
doi: 10.1111/obes.70144
title: Ancestral Distance and the Cultural Foundations of State Capacity
authors: ["Trung V. Vu"]
journal: Oxford Bulletin of Economics and Statistics
date: 2026-11-11 (online)
source_url: https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/a6b8081b-ef71-44d9-91ba-0a02c523af59/content
source_version: CAMA working paper 84/2026 (submitted version, ANU repository); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Appendix tables A1-A29 and Figures A2-A3 are not in the text file; results cited from them are known only from the main-text description", "Figures 2-6 are scatter/coefficient plots with only labels extracted; text lines 1300-1520 (rest of Figure 2/3 labels) skimmed as plot labels only", "Number of respondents behind each origin-country mean is not shown"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Is longer ancestral separation between populations (proxied by genetic distance) associated with lower state capacity relative to a frontier country, with larger gaps in state capacity between country pairs, and with larger gaps in self-reported attitudes to tax compliance among second-generation immigrants living in the same country?

## Setup and estimand
Three association estimands, all described by the author as correlational and suggestive. (1) Cross-section: state capacity index on genetic distance to Denmark with geographic controls, predicted diversity, ancestry-adjusted state history and region effects (Eq. 1). (2) Dyadic: absolute difference in state capacity on bilateral genetic distance with country-i and country-j fixed effects (Eq. 2). (3) Immigrant dyads: absolute difference in origin-specific mean tax-evasion justifiability among second-generation immigrants in the same destination country, on bilateral genetic distance of origin countries, with origin-i, origin-j and destination fixed effects (Eq. 3). Genetic distance is read as a molecular clock for separation time.

## Data
State capacity: O'Reilly and Murphy index (first principal component of six V-Dem indicators), 1900-2018, public; 129 countries in the 2015 cross-section. Genetic distance: Spolaore and Wacziarg index from Pemberton et al. ethnicity-level allele data, public; also genetic distance in 1500 CE as instrument. Attitudes: Integrated Values Survey (WVS + EVS) 2017-2022, item 'Is it justifiable to cheat on taxes' on a 1-10 scale, public microdata; second-generation immigrants = born and living in the same country with at least one foreign-born parent; origin-specific means kept only if at least three respondents per origin-destination cell. Dyad counts 12,246 (country pairs), 4,686 / 4,127 / 1,521 (immigrant origin pairs by father / mother / same-country parents). Access: public.

## Methods
OLS with regional fixed effects and robust SEs (cross-section); dyadic OLS with two-way clustered SEs (Cameron et al. 2011) for country pairs; dyadic OLS with clustering by destination country for immigrant pairs; Old World restriction; 2SLS using genetic distance in 1500 CE as instrument with Anderson-Rubin intervals; Oster (2019) coefficient stability; sequential g-estimation (Acharya et al. 2016); interaction with difference in ancestral climatic variability; controls for origin-destination distance and institutional gaps; sub-samples by colonial history; alternative outcome (support for redistribution).

## Assumptions (as stated or clearly required)
- Genetic distance of indigenous populations measures ancestral relatedness of current populations (weaker outside the Old World)
- Conditional on controls and fixed effects, distance is unrelated to omitted pair-level factors (author concedes this is not established)
- Mean of at least three self-reports per origin cell is a usable measure of origin-specific norms
- Self-reported tax-evasion justifiability is comparable across origins and reflects norms, not response style
- Instrument (1500 CE distance) affects outcomes only through contemporary distance (author admits it may correlate with persistent institutions)
- Unobserved selection no more than a stated multiple of observed selection, with hypothetical R-squared 30% above the model R-squared (Oster)

## Evaluation design
Observational regression evidence with many robustness checks; no simulation and no formal identification argument. Counterfactual magnitude illustrations (Austria vs Italy; Chinese-Vietnamese vs Korean-Mexican pairs in the United States).

## Key results (with numbers)
- Cross-section: a one-standard-deviation rise in genetic distance to Denmark is associated with a fall of 0.631 standard deviations in 2015 state capacity (intro states 63.1%); adjusted R-squared about 44%; Figure 2 slope against Denmark coef = -65.577, se = 18.486, t = -3.55; against Norway coef = -34.803, se = 29.523, t = -1.18 (not significant); Switzerland coef = -63.134, se = 18.752; Netherlands coef = -64.897, se = 18.281.
- Validation: country mean support for tax compliance on state capacity, coef = 0.137, robust se = 0.043, t = 3.160 (0.423 standard deviations).
- Dyadic state capacity (Table 2): OLS 14.253 (4.278), standardized beta 0.169, 12,246 observations; Old World 17.144 (5.172), 6,903 observations; 2SLS 14.105 (4.254) and 18.069 (5.182); first-stage F 49.57 and 946.33; partial R-squared 0.021 and 0.034.
- Immigrant dyads (Table 3 Panel A, same-country parents, with all fixed effects, column 9): 10.608 (1.424), standardized beta 0.147, adjusted R-squared 0.229, 1,521 observations, 42 destination countries; moving from the 10th to the 90th percentile of distance is 37% of a standard deviation of the outcome. Column 1 father's origin: 6.231 (2.992); column 7 same-country parents without fixed effects: 3.420 (2.358), not significant. Panel B Old World column 1: 0.735 (2.749); column 7: -0.891 (2.489).
- Table 4 2SLS column 9: 12.416 (3.369); first-stage F 570.89; AR interval [2.035, 22.797]; column 1 AR interval [-2.141, 5.029].
- Oster: absolute delta of 71.024 for Table 3 Panel A column 9.
- Climate interaction (Table 5): interaction coefficients negative in all columns, significant in columns 1, 3, 4 and 6; column 9 interaction -23.637 (31.036).
- Destination-adaptation check (Table 6 Panel A): column 1 10.377 (2.840), column 2 2.440 (1.314), column 5 0.356 (2.680).
- Direct colonial tie correlation with genetic distance: -0.171.

## Stated limitations
- Estimates are correlational and not a definitive causal effect
- Genetic distance in 1500 CE may still correlate with persistent institutions
- Self-report may reflect social desirability and cross-cultural response style, and is not actual compliance
- Controlling for state capacity differences cannot rule out the institutional channel, since institutions and culture co-evolve
- Cultural adaptation and migrant selection cannot be fully excluded
- Results are weaker when selectivity controls use the mother's origin; Norway frontier is imprecise

## Stated future work
None stated beyond the mechanism interpretation; the conclusion calls for further evidence on the cultural channel.

## Claims and support
- Greater genetic distance from Denmark goes with lower state capacity | application | Eq. 1, Figure 2, Tables A1-A2
- Pairs with larger genetic distance differ more in state capacity | application | Table 2, Figure 4
- Association stable from 1965 to 2018 | application | Figure 4
- Larger genetic distance goes with larger gaps in tax-compliance attitudes among second-generation immigrants in the same country | application | Table 3, Table 4
- Result is unlikely to be explained by omitted variables | application | Oster delta 71.024, Table 4
- Not driven by migrant selection, adaptation, formal institutions or colonial history | application | Tables 6, A16-A21
- Divergence in civic norms is a channel behind state capacity differences | argument | Sections 3 and 6, no mediation test of norms on state capacity at the dyad level
- Ancestral distance impedes institutional diffusion | argument | Section 3.3, the dyadic regressions do not separate diffusion from other channels

## Reader notes
[reader note] The intro states 63.1% of a standard deviation while Section 5 states 0.631 standard deviations; consistent in value but the Figure 2 slope (-65.577, t = -3.55) is in raw units and no mapping to the standardized effect is shown.
[reader note] Dyadic observations share countries, so errors are cross-correlated across all pairs containing a country. Clustering by destination (Table 3) does not address origin-pair dependence; dyadic-robust variance (Fafchamps and Gubert 2007; Aronow, Samii and Assenova 2015) is the appropriate benchmark. Tables A14-A15 report alternative clustering, which I could not read. Table 2's two-way clustering is a step toward this but treats the pair structure only partly.
[reader note] The outcome is the absolute difference of two estimated means, each from as few as three respondents. The absolute value of a noisy difference is biased upward (folded normal) by an amount that depends on cell size, and does so independently of genetic distance only if cell size is unrelated to distance. Survey weights, design effects and respondent counts are not used or reported; the IVS is a multi-country probability-based survey with differing national designs, so the cell means are not design-consistent for origin populations.
[reader note] Treating the 1-10 item as cardinal (means and absolute differences) is not innocuous: cross-cultural differences in use of scale endpoints and a heavy mass at 'never justifiable' make mean gaps sensitive to monotone recodings. Measurement invariance of the item across origins is assumed, not tested; the author concedes social desirability varies.
[reader note] Table 3 column 1 versus the fixed-effect columns: significance depends on the specification (column 7 not significant; Panel B columns 1 and 7 have point estimates near zero or negative), yet the abstract and text emphasise the sign. Many specifications (nine columns, two panels, 29 appendix tables) are read without any multiplicity control.
[reader note] The partial R-squared of distance is 0.010 in the preferred immigrant column; the Oster delta of 71.024 depends strongly on the assumed maximum R-squared (30% above the model value) and is built for a single-equation OLS, not dyadic data with high leverage from fixed effects.
[reader note] The instrument (1500 CE genetic distance) is a close function of the same measure, so exclusion is implausible against shared deep ancestry factors (geography, early state formation). The 2SLS therefore addresses measurement error, not confounding; the stronger 2SLS than OLS estimate is read as attenuation but could also reflect violated exclusion.
[reader note] The cross-section uses one frontier country chosen ex ante; the result vanishes for Norway (t = -1.18) despite strong correlation of the two distances, which shows the estimate is fragile to the choice of reference. Choosing among frontier countries is a forking path.
[reader note] The dyadic design cannot distinguish transmitted culture from shared contemporary context of migrant groups and from composition of who migrates; origin fixed effects absorb origin-level selection but not selection that varies by origin-destination pair, which the extra controls in Table A16 handle only in part (the mother's-origin specification weakens).
[reader note] Derived reading: 4,686 immigrant pairs from 106 and 110 origin countries means each country enters many pairs, so the effective sample is far smaller than the observation count.
