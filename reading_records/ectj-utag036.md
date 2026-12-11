---
paper_id: ectj-utag036
doi: 10.1093/ectj/utag036
title: How do macroeconomic expectations react to extreme weather shocks?
authors: ["Andrew B. Martinez"]
journal: The Econometrics Journal
date: 2026-11-14 (online)
source_url: https://www2.gwu.edu/~forcpgm/2025-001.pdf
source_version: working paper (GWU Stekler Program No. 2025-001, January 2025), submitted version; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (4.1 to 4.6) are only axis labels in the text; plotted estimates not seen", "Supplemental Appendices (derivations, simulations of the weaker-efficiency test, robustness) not in the text file", "Table 4.1 is partly garbled: the Total Effect row lists -0.33, 0, -0.67, 0, -0.69 and column alignment had to be inferred", "estimated covariance matrices not reported, so test statistics cannot be recomputed"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How do business economists' expectations of GDP growth, inflation and long interest rates respond to a hurricane-damage shock, and does the total dynamic response (after allowing for forecast-revision inefficiency) differ from the immediate response?

## Setup and estimand
Individual biweekly forecast revisions for horizon h are regressed on a real-time hurricane damage shock (share of prior-year GDP), its lag, the lagged revision and a lagged-revision-by-shock interaction (equations 1 to 4). Estimands: the immediate effect beta_0,h and the total dynamic effect (beta_0,h(1+alpha_2,h S)+beta_1,h)/(1-alpha_1,h) in equation (5), for a Katrina-sized shock of 1 percent of GDP. A new null of 'weaker revision efficiency' (equation 6, a common-factor restriction) says the immediate and total effects coincide.

## Data
Blue Chip Economic Indicators (first week of month, more than 50 forecasters) and Blue Chip Financial Forecasts (last week of month, around 40 forecasters) merged into a biweekly panel of 54 forecasters who gave at least 40 biweekly GDP forecasts; 110 unique economists in 2001-2020, 61 in both surveys. Variables: real GDP growth, CPI inflation, 10-year Treasury yield, horizons 0 to 4 quarters. Regression sample 13,747 forecaster-by-time observations. Shock: more than 354 real-time catastrophe-modeler damage estimates for 47 hurricanes (89 landfalling hurricanes in official NOAA/NHC data), scaled by prior-year nominal GDP. Controls: Bloomberg-consensus macro surprises, own GDP backcast surprise, 11 September dummy. Also FRB staff forecasts 2001-2011 (Chang and Levinson 2023) and activity series 1990-2019 for local projections. Access: Blue Chip is proprietary (licensed via Wolters Kluwer and Haver); hurricane and macro series public or partly collected from news; FRB staff forecasts compiled by others.

## Methods
Dynamic panel ARDL regressions with firm fixed effects, survey-month and week-of-quarter fixed effects, two-way clustered standard errors (firm and time); delta-method variance of the total effect following Bardsen; Wald (chi-square) test of the common-factor restriction conditional on shock size; horizon-by-horizon estimation; structural VARX with recursive ordering for GDP, CPI and 10-year yield revisions; Jorda local projections for actual activity; density comparison by shock size; rescaling of other shocks (VIX, EPU, monetary policy, OPEC, news surprises) to match the Katrina total effect.

## Assumptions (as stated or clearly required)
- Shock is exogenous or at least separable and dominant in the revision window (Casini and McCloskey 2024), conditional on controls
- Forecasters do not anticipate the shock
- Real-time average of modeler damage estimates measures the information forecasters had
- Linear scaling from observed storms to a Katrina-sized shock of 1 percent of GDP
- Large-T within-groups consistency; pooled estimator for total effect valid if shock serially uncorrelated
- Firms treated as the unit even though forecasts come from teams
- Cross-horizon independence (rejected by a test, but treated as a minor departure)

## Evaluation design
Observational estimation on a historical panel; comparison of static, dynamic and nonlinear specifications (Table 4.1); comparison with other shocks, with realized activity (local projections) and with FRB staff forecasts. Robustness only reported in the Supplemental Appendices (subsamples, consensus forecasts, outliers, disagreement, heterogeneity, alternative shocks).

## Key results (with numbers)
- Static model: a shock of 1 percent of GDP lowers current-quarter GDP growth expectations by 0.33 percentage points (annualized), standard error 0.19
- Lagged revision coefficient -0.27 (standard error 0.02), i.e. over-reaction to past revisions
- Column (2b): immediate effect -0.47 (0.17), lagged effect -0.38 (0.13), total effect -0.67 (0.16); efficiency test chi2(1) 3.18 [0.074]
- Column (3): lagged revision times lagged shock 0.36 (0.16); efficiency test 0.28 [0.596]
- Column (4): immediate -0.46 (0.17), lagged -0.32 (0.14), total -0.69 (0.18); efficiency test 4.09 [0.043]; interaction 0.19 (0.18)
- Observations 13,747, 54 forecasters; sigma 0.45 / 0.43; R2 0.23 / 0.29
- Equivalent impact: 5 standard deviations of the VIX (5.1 in Figure 4.2) or 2 standard deviations of initial claims (2.0)
- Revision density by shock size: none NxT=13865, small 458, medium 71, large 30; large-shock median revision -0.4 percentage points
- Three-quarter-ahead growth revised up 0.2 percentage points immediately, around 0.3 in total
- Actual activity: weekly trough -0.3 percent five weeks after shock; monthly trough about -0.5; quarterly GDP shows little effect
- Inflation expectations rise 0.4 percentage points immediately (total around 0.3); 10-year yield expectations fall around 25 basis points
- Cross-horizon independence rejected chi2(30) = 259.4; restricted dynamics not rejected chi2(22) = 24.3 [0.331]

## Stated limitations
- Hurricane damages do not map directly into GDP; only direct damages are used
- Total effect includes anticipated policy response (FEMA, SBA) that is not separated
- Estimating horizons separately imposes independence rejected by a test
- Alignment of FRB staff forecast dates is somewhat arbitrary; FRB horizon only three quarters
- Test power falls in smaller samples; nonlinearity not significant without outliers
- Whether inflation and interest-rate overreaction is a general behavioral pattern is left open

## Stated future work
- Disentangle whether overshooting in inflation and interest-rate expectations is a general behavioral pattern

## Claims and support
A Katrina-sized shock lowers current-quarter GDP growth expectations | application | Table 4.1
Total dynamic effect is more than double the immediate effect | application | Table 4.1 columns (1) and (2b); abstract
Weaker revision efficiency is rejected | application | Table 4.1 chi2 tests, p-values 0.074 and 0.043
The weaker-efficiency test is useful (simulation and derivations) | simulation | Supplemental Appendix only, not seen
Inflation up, rates down, growth down: expectations treat hurricanes as a temporary negative supply shock | application | Figure 4.6
Blue Chip forecasters show delayed overshooting relative to actual activity, FRB staff do not | application | Figures 4.4 and 4.5
Hurricane shock is large relative to VIX, claims and other shocks | application | Figure 4.2
Shock is exogenous so estimates are causal | argument | Section 2 (Casini and McCloskey conditions), controls in Section 3.3

## Reader notes
[reader note] The headline 'more than double' compares the static column (1) effect -0.33 with the total -0.67; against the immediate effect in the same dynamic model (-0.47 or -0.46) the total (-0.67 or -0.69) is roughly 1.4 to 1.5 times larger (derived by reader). The text elsewhere says 'nearly double'.
[reader note] The test that immediate equals total has p = 0.074 in column (2b) and 0.043 in column (4), i.e. significant at 5 percent in only one of two specifications and sensitive to the shock size (footnote 18: only 90 percent at a shock of 0.5, 95 percent above 0.9); the abstract and introduction say 'significantly larger' without this qualification.
[reader note] The Figure 4.1 cell counts (13865, 458, 71, 30) sum to 14424 (derived by reader) while the regression sample is 13,747; the difference is not explained (lags, missing news controls?). The text also alternates between 2001-2019 and 2001-2020 samples.
[reader note] Identification of a Katrina-sized effect leans on very few observations: only 30 forecaster-survey cells are large shocks, and essentially one storm (Katrina) and one survey window drive it. Two-way clustered standard errors with 54 firms and a shock that is common across forecasters (varies only over time) are fragile; a wild or block bootstrap by shock event would be a sensible check. Time fixed effects other than survey month and week of quarter cannot be included because the shock is common to all forecasters.
[reader note] The real-time shock is an average of 8 modeler estimates per storm, which are known to be too low early and are sometimes negative; this is classical-type measurement error in the regressor, so the coefficients are probably attenuated, and the 'Katrina-sized' scaling is then not in official-damage units.
[reader note] The total effect is a nonlinear ratio of coefficients with a denominator 1 - alpha_1; delta-method variance is used. With alpha_1 about -0.27 the denominator is far from zero so the delta method is probably fine, but the interaction term makes the total effect depend on shock size and the common-factor test is a joint nonlinear restriction whose size at the reported sample is shown only in the unseen appendix.
[reader note] A forecast-revision regression with a lagged dependent variable and firm fixed effects is subject to Nickell-type bias; the paper cites Alvarez and Arellano for large T, which is plausible (median 324 observations per forecaster) but biweekly overlapping information sets and missing BCEI months complicate the stationarity assumption.
[reader note] Many subsample, horizon and variable comparisons (Figure 4.2 stars across ten shocks, subsamples by industry, location, firm size) are reported without multiplicity control, and the rescaling of other shocks to match the Katrina effect makes their confidence intervals ratio-type objects.
[reader note] Comparing expected recovery to realized recovery rests on local projections with generated-regressor and trend issues, and on the observation that quarterly GDP shows 'little evidence' of an effect, which is itself a low-power null; an equivalence test or MDE would be needed before concluding that forecasters overreact.
[reader note] The Blue Chip panel is a nonprobability panel of institutions (54 of 110 economists, selected by participation count) and firm teams are treated as individuals, so generalization to 'business economists' or households is not guaranteed.
