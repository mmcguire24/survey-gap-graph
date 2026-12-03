---
paper_id: poq-nfaf062
doi: 10.1093/poq/nfaf062
title: Unwilling to Disclose: Privacy and Pregnancy in Post-Roe America
authors: ["Cindy D. Kam", "Colette Marcellin"]
journal: POQ
date: 2026-Spring
source_url: https://europepmc.org/article/PMC/13034027
source_version: publisher version (PMC full text)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-3 (coefficient plots) not in text; subgroup results seen only as prose", "supplementary material tables SB1, SB2, SB6a-SB6d, SB8 and footnotes 1-18 content not in the text file", "author names not in the text file", "equations 1 and 2 partly garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Did women's willingness to answer the BRFSS pregnancy-status question fall (item refusal rise) after the Dobbs decision of June 24, 2022, and did the change differ by age, race, income, education and state abortion-policy environment?

## Setup and estimand
Outcome is a refusal indicator (coded 100 if refused, 0 otherwise) on 'To your knowledge, are you now pregnant?', asked of women under 50. Estimands: the change in refusal rate between the pre- and post-June 24 periods within 2022 (equation 1), and the difference-in-differences of that change versus the same calendar split in 2017, 2018, 2019 and 2021 (equation 2). Subgroup effects are estimated by running equation 1 separately in each subgroup. Interpretation is causal (chilling effect of policy change threat), with the post-June-24 dummy standing in for exposure.

## Data
Behavioral Risk Factor Surveillance System (CDC), random-digit-dialed landline and cell telephone probability samples by state, adults 18+ , public microdata. About 80,000 women were asked the pregnancy question in 2022 (N 79,201 in table 1); pooled 2017-2022 models use N 383,788. Secondary: Gallup July 2022 and PRRI May 2022 survey figures, ANES 2022 Pilot Study (December 2022), and a hand-built state policy classification (Assured versus Contested/Restricted) from Dench et al. 2024, Center for Reproductive Rights and Guttmacher sources. Access level: public.

## Methods
Survey-weighted OLS linear probability models of the refusal indicator with demographic controls (age, education, income, race). Monthly dummies relative to January 2022; a single post-June-24 dummy; a two-period difference-in-differences with year fixed effects using 2017-2021 (excluding 2020) as baseline; a placebo outcome (refusal on the general health question among the same women); split-sample regressions by age, race/ethnicity, income quartile, education, state policy group, and age by policy group; a design-based test of independence for table 1.

## Assumptions (as stated or clearly required)
- Calendar split at June 24 has the same expected change in refusal in baseline years as in 2022 absent Dobbs (parallel trends in the seasonal pattern)
- No other 2022 event or survey-operations change coincides with the cutoff
- Refusal reflects privacy concern, not interviewer, mode or fielding changes
- State policy coding is correct and fixed over 2022
- Linear probability model adequately describes a rare binary outcome
- Complex survey weights and standard errors are valid for the pooled and subgroup models

## Evaluation design
Descriptive monthly table, monthly event-study-style coefficients, 2022 pre/post contrast, difference-in-differences against four earlier years, a placebo outcome test, exploratory subgroup splits, and a state-policy split. No multiplicity correction, no formal pre-trend test, and no in-time placebo on other cutoff dates are reported.

## Key results (with numbers)
- Refusal share by month in table 1 ranges from 0.20 (April) to 0.89 (July+); June* is 0.22 and July+ is 0.89; December is 0.74. Total refusal 0.53, Don't Know 0.34, Yes 3.46, N 79,201. Design-based test of independence p = 0.025.
- Difference-in-differences (table 2): June24-Dec31 x 2022 coefficient 0.349 (SE 0.108), p = 0.001; 2022 main effect -0.020 (0.077), p 0.799; June24-Dec31 0.042 (0.044), p 0.345; R2 0.033; N 383,788.
- Placebo (general health refusal): interaction 0.006 (0.029), p 0.846; R2 0.004; N 383,782.
- Predicted refusal (table 3): 2017-2021 first half 0.375% [0.364,0.387], second half 0.420% [0.410,0.431]; 2022 first half 0.293% [0.269,0.316], second half 0.706% [0.682,0.731].
- Age: effect largest at 18-29 and declining with age (N 21,272; 26,446; 29,480 for 18-29, 30-39, 40-49).
- Race: White and Black significant to a similar extent; Hispanic not significant. Income gradient flat; education positive across levels, BA or more p = 0.133.
- State policy: Assured states p < 0.001; Contested/Restricted p = 0.21; difference between groups p = 0.025. Effects confined to women aged 18-39 in Assured states.
- The authors extrapolate more than 150,000 women with missing pregnancy data at the lowest 2022 refusal rate (April).

## Stated limitations
- Subgroup analyses are exploratory and possibly underpowered because the aggregate effect is small
- State policy coding into two groups oversimplifies a complex and evolving environment
- Other factors could explain the shift; Dobbs is argued to be the most plausible
- The BRFSS has no attitudinal abortion items, so mechanisms are inferred from ANES and PRRI

## Stated future work
None stated explicitly; the conclusion calls for interventions that protect privacy and promote trust.

## Claims and support
Women became more likely to refuse the pregnancy question after Dobbs within 2022 | application | table 1, figure 1, equation 1
Increase exceeds the same seasonal split in earlier years | application | table 2 column 1, table 3
Increase is specific to the pregnancy item, not a general refusal rise | application | placebo, table 2 column 2
Effect is concentrated among younger women | application | figure 2 age panel
Effect is concentrated in Assured states and among younger women there | application | figure 3
Race and SES do not clearly moderate the effect | application | figure 2 overlap of intervals
The mechanism is policy change threat and dissatisfaction, a chilling effect on disclosure | argument | theory section, ANES descriptive comparison
Refusal rather than Don't Know is the privacy response | argument | citations, table 1 pattern

## Reader notes
[reader note] The causal reading rests on one treated year and a calendar cutoff; with a single post period there is no placebo on other cutoff dates and no formal pre-trend or event-study test across baseline years. A permutation or in-time placebo across all cutoff dates in 2017-2022 would calibrate the 0.349 estimate (cf. Bertrand, Duflo and Mullainathan 2004 on DiD inference with few treated periods).
[reader note] Standard errors: the text says complex survey weights are applied but does not say whether errors are clustered by state or account for state-level strata; the policy variable is state-level, so inference on the Assured versus Contested split should respect that structure.
[reader note] Difference in significance is not significant difference: Assured p < 0.001 versus Contested p = 0.21 is supported only by the reported p = 0.025 test of equality, and the age-by-policy claim (effects 'confined' to young women in Assured states) relies on comparing significance across four cells (Gelman and Stern 2006).
[reader note] Many subgroup splits (age, race, income, education, policy, age x policy) are run with no Holm or Benjamini-Hochberg control; the authors admit they are exploratory, yet the abstract states the age and policy findings as results.
[reader note] Linear probability on an outcome with mean well under 1 percent (coded 0/100) has well-known issues for subgroup comparisons; a logit or complementary log-log with design-based errors would check robustness.
[reader note] Sample sizes: table 2 reports N 383,788 and 383,782 for the two columns although the same women are said to be analyzed for both outcomes, and the sum of subgroup Ns in figures 2 and 3 falls short of 79,201 (missing covariates presumably); this should be explained.
[reader note] Table 1 shows the Yes share also jumping in August and December, so changing composition of who is asked or who reports could drive refusal; the paper does not examine whether Don't Know falls as refusal rises or test the substitution argument it makes.
[reader note] Refusal is not necessarily disclosure fear: BRFSS fieldwork, interviewer staffing or sample release timing could change in the second half of the year, and the placebo on general health (an easy item at the start of the interview) has little power to rule out item-specific operational changes. Other sensitive items would be a stronger placebo.
[reader note] The 150,000 extrapolation uses the lowest 2022 refusal rate on 75 million women of childbearing age; its derivation is not shown, it mixes the 2022 average with a post-Dobbs effect, and it ignores that BRFSS asks only women under 50 and that nonresponse is partial.
[reader note] State policy coding was made in hindsight with a classification that depends on events through 2022; states Contested at any time are lumped with states Restricted, so exposure is not defined from pre-treatment information.
