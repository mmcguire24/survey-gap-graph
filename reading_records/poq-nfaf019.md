---
paper_id: poq-nfaf019
doi: 10.1093/poq/nfaf019
title: Ladies' Choice: Intersectional Linked Fate and Public Opinion Toward Women of Color in Politics
authors: ["Joyce H. Nguy", "Alexandria Davis", "Nathan Kar Ming Chan"]
journal: POQ
date: 2025-Summer
source_url: https://europepmc.org/article/PMC/12369943
source_version: published version (PMC copy of the publisher version)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1 to 6 (only captions in the text)", "supplementary material (question wording, full regression tables D, tables D4, D5, E2)", "footnotes 1 to 5 appear as bare numbers with no text"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Does a woman of color's sense of intersectional linked fate with other women of color, beyond simply identifying as a woman of color or having racial linked fate, predict favorable evaluations of real women-of-color politicians, including across racial lines?

## Setup and estimand
Observational cross-sectional associations. For each racial group (Black, Latina, Asian women) the outcome is a favorability thermometer rating of a named politician; the focal regressor is a single-item intersectional linked fate score. Four hypotheses: H1 linked fate relates to more positive evaluations of women of color politicians, including cross-racial; H2 linked fate is more strongly and consistently associated than WoC identification; H3 racial linked fate raises co-racial evaluations; H4 racial linked fate does not consistently raise cross-racial evaluations. Claims are explicitly associational.

## Data
2020 Collaborative Multiracial Post-Election Survey (CMPS), self-administered online, fielded April 2, 2021 to August 25, 2021, in nearly ten different languages. Registered voters drawn from a voter-file database matched to email addresses plus online panel vendors; nonregistered from email lists not found on the voter file plus panel vendors. 298,159 email addresses were sent invitations, 14,988 respondents in the primary sample of White, Black, Latina/o and Asian American respondents. Analysis samples 2,739 Black women, 2,690 Latinas, 2,201 Asian women. Weighted within race to the 2019 ACS one-year file for age, gender, education, nativity and ancestry. Access: CMPS is public (data archive); supplementary material not seen.

## Methods
OLS regressions of 0 to 1 rescaled favorability on WoC linked fate (one question, five point scale from 0 to 1), WoC ID (dichotomous, yes versus no or unsure) and a racial linked fate measure, with covariates age, education, income, nativity, religious attendance, political interest, partisanship, ideology, perceived and experienced discrimination. Model 1 has linked fate only plus covariates, model 2 adds WoC ID and racial linked fate. Predicted values from model 1 plotted across linked fate levels with 95 percent confidence intervals. Placebo outcome: Joe Biden favorability. Extra check with the 1996 National Black Election Survey (results only in supplement).

## Assumptions (as stated or clearly required)
- Linear additive specification with covariates sufficient to remove confounding of the association (not causal, authors say)
- A single survey item measures intersectional linked fate without differential error relative to WoC ID
- Five-point and thermometer responses are treated as interval scales
- Opt-in and email-recruited respondents, after weighting, are informative about each group
- Evaluations of Pressley, Ocasio-Cortez, Michelle Obama generalise to women of color politicians

## Evaluation design
Reanalysis of one survey wave, separate regressions by racial group and politician, with a placebo (Biden) outcome and a supplementary second dataset.

## Key results (with numbers)
- Pressley, Black women: linked fate 0.114 (model 1) and 0.102 (model 2), WoC ID 0.022 in Latina model 2 with p = 0.160 and 0.013 for Black women with p = 0.634; Latinas linked fate 0.077 and 0.084.
- Racial linked fate in Pressley models: LF Black 0.020 (p = 0.026), LF Latino -0.026 (p = 0.333).
- Predicted difference from lowest to highest linked fate: about an eight percentage-point difference for Latinas and an 11-point difference for Black women (Pressley).
- Ocasio-Cortez: linked fate 0.169 and 0.119 (Black women), 0.173 and 0.131 (Latinas); LF Black 0.081 (p = 0.002); about 17 percentage points change for both groups.
- Michelle Obama, Asian women: linked fate 0.085 (model 1) and 0.123 (model 2); LF Asian -0.061 (p = 0.041); described as an estimated 12-point change.
- Biden placebo: linked fate 0.042 (p = 0.036) for Black women, -0.001 and 0.026 for Latinas and Asian women; WoC ID 0.137 for Black women with p = 0.000.
- Correlation of linked fate with WoC ID r = 0.21 (Black), r = 0.38 (Asian), r = 0.36 (Latinas).
- Observations 2,158, 1,996 (Black women), 2,070, 1,411 (Latinas); R2 0.122 and 0.120 for Pressley, Black women.

## Stated limitations
- Dependent variable available for only three single-race women of color, two asked only of Black women and Latinas; Michelle Obama is not an elected official
- Associational only, no causal claims; experiments suggested
- All politicians are Democrats
- Few comparable datasets exist

## Stated future work
- Experimental isolation of WoC linked fate or identification as mechanism
- Effects of candidate partisanship (Republican women of color)
- Multiracial candidates and who is perceived as a woman of color

## Claims and support
- H1 intersectional linked fate positively related to evaluations of women of color politicians, co-racial and cross-racial | application | Tables 1 to 3
- H2 linked fate more strongly and consistently associated than WoC ID | application | Tables 1 to 3, compares significant with non-significant coefficients
- H3 and H4 racial linked fate raises co-racial but not cross-racial support | application | mixed, Tables 1 to 3
- Linked fate is distinct from WoC identity | argument | correlations r = 0.21, 0.38, 0.36
- No linked fate effect on out-group White man (Biden) | application | Table 4, fails for Black women
- Linked fate effect operates for Asian women | application | Table 3, one non-elected figure

## Reader notes
[reader note] Text and Table 1 disagree: LF Black is 0.020 with p = 0.026, yet the text says the relationship for Black women is positive but not statistically significant, and this is used to say H3 is unsupported. Either the p-value or the sentence is wrong.
[reader note] Reporting inconsistency across tables: the 'about 17' and 'eight/11 point' effects are taken from model 1 (Figures 3 to 6), but the Michelle Obama 12-point change matches model 2 (0.123), not model 1 (0.085); Figure 1 gives N = 1,875 Latinas for WoC ID while Table 1 model 4 has 1,411 observations, so listwise deletion is heavy and not discussed.
[reader note] H2 is tested by contrasting a significant coefficient with a non-significant one; the difference between significant and not significant is not itself significant (Gelman and Stern 2006). No test of equality of the linked fate and WoC ID coefficients is reported, and the two regressors are on different scales (five-point 0 to 1 versus binary), so coefficient sizes are not comparable.
[reader note] Differential measurement error: a single five-point item versus a binary item; attenuation differs, so 'stronger and more consistent' may reflect reliability and the number of scale points, not construct distinctness. Correlations of 0.21 to 0.38 are not corrected for attenuation. Treating five-point and thermometer outputs as interval is untested.
[reader note] Many hypothesis tests (3 outcomes plus placebo, 2 models each, several coefficients, 2 groups), no multiplicity control, and two near-threshold p-values (0.041, 0.036) are interpreted. The Biden placebo is positive and significant for Black women, which weakens the discriminant-validity argument; the partisanship explanation is post hoc.
[reader note] Sampling: 298,159 invitations yielding 14,988 completes is a very low response rate under a mixed email and opt-in panel design; weights use ACS margins within race but it is not stated whether the regressions are weighted or how standard errors treat weights. Outcome labelled 'predicted probability' is actually predicted thermometer score. No sensitivity analysis for omitted confounders (e.g., Cinelli and Hazlett 2020, Oster 2019), notably given ideology and partisanship are controlled but the thermometer is strongly partisan.
[reader note] Fieldwork April to August 2021 for a '2020 post-election' survey means evaluations may reflect post-election events; the Asian women result relies on a non-elected figure, so claims for 'real-world WoC politicians' across all three groups are not parallel.
