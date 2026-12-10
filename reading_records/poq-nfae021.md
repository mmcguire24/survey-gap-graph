---
paper_id: poq-nfae021
doi: 10.1093/poq/nfae021
title: A Matter of Misunderstanding? Explaining (Mis)Perceptions of Electoral Integrity across 25 Different Nations
authors: ["Rens Vliegenthart", "Carolien van Ham", "Sanne Kruikemeier", "Kristof Jacobs"]
journal: POQ
date: 2024
source_url: https://europepmc.org/article/PMC/11300040
source_version: publisher version (publishedVersion) via PMC / Europe PMC, hybrid open access
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary material (country list, questionnaire, supplementary table 1, figure 1)", "figures 1 to 3 (not in text)", "table 1 is flattened; Model 1 versus Model 2 columns inferred from order, and interaction rows only have one set of values"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do trust in traditional media and trust in social media relate to how far citizens' perceptions of electoral integrity depart from expert assessments, and does the national level of press freedom moderate these relations?

## Setup and estimand
Misperception is the citizen's summed 10-item integrity score minus the expert score for the same items in the respondent's country. The main outcome is its absolute value; a signed version separates optimists from pessimists. Estimands are regression coefficients of trust in five sources on misperception, and cross-level interactions of trust with the Reporters Without Borders press freedom score. Framed as correlational, with reverse causation acknowledged.

## Data
Online survey fielded by Kantar in 25 countries, 25-31 January 2023 in the UK and 8-21 February 2023 elsewhere; 14,723 observations used; at least 550 completes per country; respondents drawn from Kantar opt-in pools (self-registration), invited with stratification on age and gender. Response rate of invited 13.5 percent (United States) to 51.7 percent (Japan), overall 21.5 percent; 87.7 percent of starters completed. Expert scores from the Electoral Integrity Project expert survey (public); press freedom from Reporters Without Borders 2022 (public). Replication data stated to be on OSF (public). Not weighted in analysis.

## Methods
Random-intercept multilevel regression of absolute misperception on individual covariates, trust in national media, local media, social media, politicians and friends/family/colleagues, and country media freedom; random-slope model with cross-level interactions of each trust variable with media freedom; country-level correlation between media freedom and share of optimists; PCA of the trust items.

## Assumptions (as stated or clearly required)
- Expert scores are the correct benchmark for true integrity
- The 10-item scale is comparable across countries and between citizens and experts
- Opt-in panel respondents stratified on age and gender stand in for country populations given covariates
- Trust in a source is a proxy for exposure to that source's content
- Absolute difference is an adequate measure of misperception for testing directional hypotheses
- Linear effects of trust on a 1 to 7 rating treated as interval
- Press freedom index is exogenous to citizens' perceptions

## Evaluation design
Observational analysis of one cross-section; no simulation or robustness checks reported in the text; hypotheses H1 to H4b tested by sign and significance of coefficients.

## Key results (with numbers)
- Scale of perceived integrity runs from 10 to 50 (M = 32.63, SD = 6.61), Cronbach's alpha = 0.77; signed misperception overall mean -7.05 (SD = 6.85), country means from -11.51 (France) to 0.94 (Kenya)
- Intraclass correlation of an empty model for absolute misperceptions is 0.11
- Model 1: trust in national media B = -0.70 (SE 0.04), local media B = -0.52 (SE 0.04), social media B = 0.74 (SE 0.03) in the table; the text gives 0.75; politicians -0.33; friends, family, colleagues -0.07 (p = 0.029); media freedom 0.14 (SE 0.02)
- Model 2 (random slope): national media 0.61 (SE 0.24, p = 0.011), local media 0.32 (SE 0.26, p = 0.218), social media -2.25 (SE 0.21), politicians -0.07, acquaintances 0.55; interactions with media freedom: national -0.02, local -0.01, social 0.04, politicians -0.00 (p = 0.242), acquaintances -0.01; log likelihood -43872.80 versus -43741.62
- Optimists are 20.8 percent of respondents, from 7.4 percent in France to 63.3 percent in Kenya; country-level correlation between media freedom and share of optimists r = -0.37, p < 0.10
- Trust correlations from 0.27 to 0.74; first PCA factor eigenvalue 2.91; press freedom mean 70.6, range 47 (Mexico) to 90 (Denmark)
- Country-level correlation of electoral integrity and media freedom r = 0.76 (footnote 2)

## Stated limitations
- Exposure to misinformation not measured; trust used as proxy, evidence is correlational
- Reverse causal order cannot be ruled out
- Winner-loser gap not included
- Country samples representative on age and gender only, not on politics or education
- No fully authoritarian countries with completely restricted media

## Stated future work
- Measure actual presence of misinformation across sources and contexts
- Add the winner-loser gap as a predictor
- Replicate with higher-quality samples and include authoritarian contexts

## Claims and support
- Trust in traditional media lowers misperceptions (H1) | application | Table 1 Model 1
- Trust in social media raises misperceptions (H2) | application | Table 1 Model 1
- Lower media freedom goes with more unduly positive citizens (H3) | application | country-level correlation r = -0.37, p < 0.10 on 25 countries
- Media freedom strengthens the traditional media effect and the social media effect reverses at low freedom (H4a, H4b) | application | Table 1 Model 2, figures 2 and 3
- Floor effects do not explain the optimist pattern | argument | footnote 2
- Findings are generalizable given robustness | none | conclusion (no robustness analysis shown)

## Reader notes
- [reader note] Text and table disagree: social media coefficient is 0.74 in Table 1 but 0.75 in the text.
- [reader note] The text says that higher media freedom makes the negative national and local media effects smaller (H4a), but the interaction coefficients are negative (-0.02, -0.01), which implies a larger negative effect at higher freedom. The sign reading in the text contradicts the table; the abstract statement matches the table, not the sentence in the Results.
- [reader note] Main effects in Model 2 are conditional on media freedom equal to zero, outside the observed range of 47 to 90 (no centring). The sign flips between Models 1 and 2 (e.g. social media 0.74 versus -2.25) are an artifact of this and should not be read as findings; marginal slopes at observed freedom values are what matter.
- [reader note] Only 25 countries inform the cross-level interactions and the country correlation. With so few clusters, Wald p-values for random-slope cross-level terms are anticonservative (Elff et al. 2021, Maas and Hox 2005); small-sample corrections (Kenward-Roger) are not mentioned. Cooks-distance-type influence of single countries (Kenya, France) is not examined.
- [reader note] H3 is called confirmed on r = -0.37 with p < 0.10; with 25 points this is weak evidence and not significant at conventional levels. No multiplicity control over four hypotheses and five trust variables with interactions.
- [reader note] The dependent variable is absolute misperception but H2, H4b and the social-media reversal are interpreted as directional. Because most respondents are pessimists (mean signed difference -7.05), a variable that raises perceived integrity reduces the absolute gap in the mean. Positive social media effects at high freedom and reversal at low freedom may reflect shifts in the signed mean relative to zero, not accuracy. A signed or two-sided (optimist/pessimist) model is needed.
- [reader note] Experts and citizens answer the same items, but the expert benchmark is a country-level average with its own error and its own cross-country scaling; citizens' ratings of 'how often' events occur are not measurement-invariance tested across 25 languages. Note also that the benchmark uncertainty is treated as zero.
- [reader note] Mean age is reported as 44.7 with SD 42.6, which is implausible for an adult sample (probable typo or coding issue); this is a reporting problem.
- [reader note] Unweighted analysis of a quota-stratified opt-in pool with overall response rate 21.5 percent: selection on trust and politics is plausible, so trust coefficients may be biased; the paper claims generalizability based on 'robustness' but reports no robustness checks in the text.
- [reader note] Trust in social media is likely endogenous to prior beliefs (selective exposure, which the authors discuss); an omitted-variable sensitivity analysis (Cinelli and Hazlett 2020) is a natural check. Five highly correlated trust items (up to 0.74) entered together raise collinearity concerns; the general-trust factor is not separated.
- [reader note] ICC of 0.11 and a country-level moderator with 25 units imply low effective sample for the country-level hypotheses despite N = 14,723.
- [reader note] Interaction rows in the flattened Table 1 show no standard errors in the extracted text; coefficients such as -0.00 for politicians cannot be assessed for size.
