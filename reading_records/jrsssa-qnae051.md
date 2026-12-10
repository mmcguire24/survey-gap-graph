---
paper_id: jrsssa-qnae051
doi: 10.1093/jrsssa/qnae051
title: Estimating the proportion of modern contraceptives supplied by the public and private sectors using a Bayesian hierarchical penalized spline model
authors: ["Hannah Comiskey", "Leontine Alkema", "Niamh Cahill"]
journal: JRSS A
date: 2025-04
source_url: https://mural.maynoothuniversity.ie/id/eprint/18657/1/qnae051.pdf
source_version: author accepted manuscript, institutional repository, CC BY-NC-SA; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["online supplementary appendix (standard error summary, validation results, convergence details, EMU calculation, Figures A.1-A.25) not in text file", "figure contents (plots) not visible; only the printed correlation heatmap values and axis text were extracted", "garbled equation layout for the covariance matrix and the correlation formula; reconstructed from context"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can annual country- and method-specific estimates and short-term projections, with uncertainty, of the share of modern contraceptives supplied by the public, private commercial medical and other private sectors be produced from sparse, irregular DHS surveys?

## Setup and estimand
For country c, year t and method m, the compositional vector of supply shares over three sectors (public, private commercial medical, other private). Targets are annual shares from 1990 onward plus projections beyond the latest survey, for five modern methods in 30 FP2030 countries. The estimates are intended as input to the correction of estimated modern use (EMU) from service statistics.

## Data
Demographic and Health Surveys microdata, women aged 15-49 using a modern method, current source of method; 30 countries, 1461 observations for 15 method-sector combinations; observations kept only if at least one sector has 20 or more women; standard errors by Taylor linearization under the two-stage stratified cluster design; period from 1990 to the latest survey in each country (latest 2019). Public after registration (DHS); authors state code and data are on GitHub and the R package mcmsupply is on CRAN.

## Methods
Process model: logit of public share and logit of commercial medical share relative to total private share, each a cubic P-spline in time with country-specific knots aligned to the most recent survey year; spline coefficients follow a first-order random walk anchored at a reference coefficient alpha (the level at the latest survey). Alpha is hierarchical across method, region (UN intermediate regions) and world, with vague Normal and half-Cauchy hyperpriors. First-order coefficient differences have a multivariate normal prior across the five methods within sector, with method-specific smoothness SDs (Uniform(0,10)) and a correlation matrix estimated in a preliminary zero-covariance fit using posterior-mean correlations and then plugged in. Data model: multivariate normal on logit observed shares with DHS variances and covariances transformed by the delta method and treated as known. Fitted in JAGS.

## Assumptions (as stated or clearly required)
- DHS linearization standard errors are treated as the known sampling variance of each observation
- Logit-normal observation error
- Changes in supply share are smooth, with zero expected change past the last survey (constant projection, motivated by current practice)
- Exchangeability of country intercepts within region, and of regions around a world mean for each method
- Across-method correlation of coefficient changes is common to all countries and fixed at the plug-in value
- Self-reported source of method is accurate

## Evaluation design
Case studies for Nepal, Zimbabwe, DR Congo, Mozambique and Afghanistan; summary of 2023 estimates. The text says validation (left-out most recent observations, RMSE, calibration, comparison to simpler alternatives) is in the online appendix; it is not reported in the main text.

## Key results (with numbers)
- Estimated correlations between first-order coefficient differences are weak; strongest pair is injectables and OC pills at 0.17 in the public sector and 0.13 in the private ratio
- 2023 mean shares (percent): public 81.0 for female sterilization, 83.2 for implants, 75.4 for injectables, 73.7 for IUD, 47.5 for OC pills
- Private commercial medical 15.4 (female sterilization), 15.9 (implants), 21.9 (injectables), 25.7 (IUD), 40.4 (OC pills); other private 3.80, 0.9, 2.6, 0.7 and 13.0
- Standard errors of DHS observations range from 0.015% to 18.2% points
- MCMC: 200,000 iterations, burn-in 20,000, thinning every 90th, giving 2,000 posterior samples
- Text states that 54% of countries have no survey observation beyond 2015, and Table 1 caption says just over 46% have data after 2015

## Stated limitations
- Covariates are not used to explain differences in supply shares across settings or time (left to future work)
- Estimates in data-poor countries are driven by single data points or by regional averages
- Projections are constrained to be smooth, following current practice

## Stated future work
- Covariate analyses of supply-share differences
- Feed the estimates, with posterior uncertainty, into EMU calculations and market-health assessments

## Claims and support
Model is well calibrated and outperforms alternatives in validation | application | online appendix (not in text)
Cross-method correlation structure improves estimates where data are limited | argument | Section 5
Hierarchy captures spatial residual correlation (no spatial autocorrelation found) | none | Section 5, explorations not reported
Public sector dominates supply of clinical methods, OC pills are about evenly split | application | Table 2
Projections beyond last survey are smooth and consistent with current practice | argument | Section 3.1.1, Figure 4

## Reader notes
[reader note] The abstract and Section 5 claim validation and calibration, but no validation numbers (RMSE, coverage) appear in the main text; the central claim cannot be checked from the paper itself.
[reader note] The correlation matrix is estimated in a first-stage fit and plugged in as a posterior mean, so uncertainty about it is ignored; with correlations of 0.17 or smaller it is unclear that they matter at all. A full Bayesian LKJ or inverse-Wishart prior would propagate this (Azose and Raftery's MAP approach is a point estimate). Equation 9 is an uncentered cosine-type correlation, not a Pearson correlation.
[reader note] Sampling variances from linearization are treated as known; with the 20-woman threshold and logit delta method, variances are poorly estimated for extreme shares near 0 or 1 and the logit is undefined at exact 0 or 1; the handling of zero cells is not described.
[reader note] Knots are placed relative to the latest survey year, so the basis depends on the data; the random walk centred at the last survey implies a prior predictive SD of future change growing with the square root of the horizon, while the stated projection is a constant median. Nominal coverage of intervals at 2023 for countries with last survey in 2008 or 2010 is untested in the text.
[reader note] Internal inconsistencies: the data section says countries with DHS data after 2012, yet Table 1 has Madagascar 2008 and Burkina Faso 2010. The 54% in the text and the 'just over 46%' in the Table 1 caption are not complementary, and my count from Table 1 of countries with a survey year after 2015 gives 15 of 30 (derived, 50%). Table 2 rows do not all sum to 100 (e.g. OC pills 40.4 + 13.0 + 47.5 = 100.9, derived), and SD of 0.01 for IUD private other with mean 0.7, and SD 1.4 for implants commercial against 12.0 for public, look implausible. Basis is stated for 1990 to 2025 but estimates go to 2023. These belong under reporting.
[reader note] The model has a systematic structure similar to Fay-Herriot area-level models (known sampling variance, smoothing prior); known results show the effect of plugging in estimated variances is largest when the number of surveys per unit is small, which is the case here (single survey in Afghanistan and Myanmar).
[reader note] No multiplicity or model-comparison details are given for 'outperforms alternatives', and the number of effective observations per country and method is small (1461 over 30 countries by 15 combinations).
