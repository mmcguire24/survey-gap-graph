---
paper_id: poq-nfae018
doi: 10.1093/poq/nfae018
title: Autocratization Spillover: When Electing an Authoritarian Erodes Election Trust across Borders
authors: ["Ka Ming Chan"]
journal: POQ
date: 2024
source_url: https://europepmc.org/article/PMC/11300036
source_version: publisher version (open access via PMC)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary material (tables A, B, C, section D, robustness and subgroup results)", "figures 1-3 (only captions seen)", "equation was garbled in extraction but readable"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does an authoritarian candidate's electoral win in a neighboring country lower citizens' trust in their own elections, and is this operating through reduced support for the domestic political system and for democracy in principle?

## Setup and estimand
Quasi-experimental design: the interview date in a single cross-sectional survey wave splits respondents into pre-election, runoff-period and post-second-round groups, treated as as-if random exposure to Brazil's 2018 election. Estimands are covariate-adjusted intent-to-treat effects (beta1 for runoff, beta2 for post-second-round) on a 1-7 election trust item, plus average causal mediation and direct effects via two mediators.

## Data
2018 AmericasBarometer, Colombia: 1,663 respondents, face-to-face interviews on handheld devices, multistage probability sample stratified by six regions, 27 percent response rate; fielded September 10 to December 27, 2018. Placebo wave: 2016 AmericasBarometer Colombia. Google search interest series (Bolsonaro vs weather) and 683 scraped El Tiempo headlines. Public (LAPOP data).

## Methods
OLS with age, age squared, gender, education, income, residence, work status and religion, unweighted. Bandwidth-restricted versions (7 days around the first round; 7 days before first round vs last 7 days of survey). Robustness: ordered logit, entropy balancing, outcome missingness check, 2016 placebo, subgroup analyses by ideology and recalled vote. Mediation analysis in the Imai et al. framework with delta-method inference, runoff and post groups pooled, run separately for each mediator.

## Assumptions (as stated or clearly required)
- Interview day is random with respect to the election date
- No confounding domestic events after the first round (checked by headline scraping)
- Sequential ignorability for the mediators given treatment and covariates
- Ordinal 7-point answers treated as interval for OLS
- Respondents were aware of the Brazilian event (shown only through search interest)

## Evaluation design
Single-country, single-wave comparison of groups defined by interview timing; no pre-registered design, no design weights, no multiplicity control across the specifications and subgroup analyses.

## Key results (with numbers)
- Model 1 (full sample, 1,353 observations, R-squared 0.06): Runoff -0.72 (SE 0.23, p = 0.002); Post2nd -0.54 (SE 0.11, p = 0.000). Sample SD of election trust 1.87.
- Runoff vs post-second-round difference: p = 0.443.
- Model 2 (7 days around first round, 249 observations, R-squared 0.16): Runoff -0.65 (SE 0.29, p = 0.028).
- Model 3 (7 days before first round vs last 7 days, 231 observations, R-squared 0.19): Post2nd -1.00 (SE 0.38, p = 0.009).
- Political system support drops 0.46 units after the second round (p = 0.000); principled support for democracy drops 0.31 units (p = 0.002).
- Mediation via system support: ACME -0.167 [-0.255, -0.079], ADE -0.391 [-0.583, -0.198], proportion mediated 30.0%.
- Mediation via principled democracy support: ACME -0.075 [-0.123, -0.026], ADE -0.471 [-0.676, -0.265], proportion mediated 13.7%.
- Group sizes: 1,050 pre-election (63.14 percent), 77 runoff (4.63 percent), 533 post-second-round (32.05 percent).

## Stated limitations
- Only one country (Colombia) and one dyad
- Far-right authoritarian only; left-wing case unknown
- Long-term effects cannot be determined; erosion observed for two months

## Stated future work
- Other countries and other forms of autocratization
- Whether trust recovers after Bolsonaro's 2022 loss
- How far and under what contexts spillover reaches

## Claims and support
Election trust in Colombia falls after Bolsonaro's success | application (OLS on timing groups) | Table 1
The drop is caused by the Brazilian election, not time trends | argument (bandwidth restriction, 2016 placebo, headline scan) | Table 1 Models 2-3, supplement
Erosion persists two months | application | Table 1 Model 3
Democratic support mediates the effect | application (causal mediation) | Table 2
Outcome favorability alone does not explain the drop | argument | mediation results
Bolsonaro was salient to Colombians | application (search interest) | Figure 1

## Reader notes
[reader note] Identification rests on interview date being as-if random, but in a multistage stratified face-to-face survey, fieldwork is scheduled by region and primary sampling unit, so date is confounded with geography and interviewer teams unless shown otherwise. Region fixed effects, interviewer effects and balance of covariates by period are not reported in the main text.
[reader note] The design is a before-after comparison with a single event and no control country, so any Colombian event or secular trend in the autumn of 2018 is confounded; the 2016 placebo wave addresses calendar seasonality only weakly. A difference-in-differences with an unaffected comparison group or an interrupted time series with trend terms would be stronger.
[reader note] Sample sizes: group counts (1,050, 77, 533) sum to a number below the 1,663 respondents and Model 1 uses 1,353 observations; the text does not reconcile these (missing outcome or covariates), and the percentages do not add to 100. The Runoff group has only 77 respondents, and Model 2 coefficient is based on 249 observations.
[reader note] Standard errors appear to be unadjusted for clustering at the primary sampling unit and no design weights are used, though the design is clustered and stratified; with date-assigned exposure that is largely cluster-level, conventional SEs are likely too small (Moulton-type problem). Intended-treatment is cluster-timed so effective sample size is the number of PSUs fielded in each window.
[reader note] The 7-day windows are few, post-hoc, and Model 3 compares the very start with the very end of fieldwork, which is the weakest case for random timing. Multiple specifications, subgroup analyses (ideology, recall vote) and two mediators are reported without multiplicity control.
[reader note] Mediator and outcome are measured in the same interview after treatment, so sequential ignorability (Imai, Keele, Tingley 2010) is very strong; no sensitivity analysis (rho parameter) is reported, and a common-cause such as general political disaffection violates it. Treating the 1-7 items as interval also needs the cardinal-scale assumption. Total effects implied by ACME plus ADE differ slightly across the two mediator models, presumably due to different estimation samples.
[reader note] The 27 percent response rate and a possible shift in who responds before vs after the election (composition change, not attitude change) are only partly addressed by item missingness checks; unit nonresponse by period is not tested.
