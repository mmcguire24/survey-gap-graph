---
paper_id: jrsssa-qnaf208
doi: 10.1093/jrsssa/qnaf208
title: Modelling the spatially varying non-linear effects of heat exposure
authors: ["Xinyi Chen", "Marta Blangiardo", "Connor Gascoigne", "Garyfallos Konstantinoudis"]
journal: JRSS A
date: 2026-10
source_url: https://arxiv.org/pdf/2502.20745
source_version: arXiv preprint v2 (submitted version, 21 Oct 2025); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-4 (captions only)", "Supplementary figures 1-8 and Supplementary Table 1 not in the text file", "Posterior summaries of hyperparameters not reported in the text"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can the non-linear, spatially varying relation between summer temperature and mortality in older people be estimated across thousands of small areas in one Bayesian model, and can the resulting heat burden metrics and their spatial drivers be reported with full uncertainty?

## Setup and estimand
Daily deaths per municipality follow a Poisson model with a population offset. The temperature effect is a natural cubic spline whose four basis coefficients have a national fixed part plus municipality deviations with a BYM2 prior. Targets: municipality and canton relative-risk curves, minimum mortality temperature (MMT) and its percentile, excess mortality rate attributable to heat (ERH), attributable fraction (AFH). A second-stage model regresses ERH on area covariates (effect modifiers).

## Data
Daily all-cause deaths and yearly population (linearly interpolated to daily) for people over 65, June to August, 2011-2022, 2,145 Swiss municipalities in 26 cantons (Federal Office of Public Health / Federal Statistical Office; access by contract, restricted; a simulated data set and R code are public). Daily mean temperature on a 1km x 1km grid (MeteoSwiss), population-weighted to municipality, mean of lags 0-3. Covariates: language region, urbanicity (3 classes), deprivation index (SEP in three groups), NDVI green space, average temperature, NO2 (2010 values, unit ug/m3 x 10), proportion older than 85 years.

## Methods
Poisson log-link model with intercept, spline coefficients beta_m = beta + beta'_m, day-of-week and holiday terms, RW2 for day of year, iid year effect and BYM2 spatial intercept. Natural cubic spline with knots at the 10th, 75th and 90th temperature quantiles, centred at 12 C. BYM2 scaled prior with queen contiguity, PC hyperpriors. Inference by INLA with 1000 posterior samples. MMT is the minimizer of logRR in the 25th-90th percentile range of local summer temperature, per posterior sample; ERH = sum over days above MMT of attributable fraction times observed deaths, divided by population. Canton curves are population-weighted averages of municipality coefficients. Second stage: Normal model of ERH with canton iid effect and BYM2, fitted either on posterior-median ERH or on 200 posterior samples.

## Assumptions (as stated or clearly required)
- Heat-mortality curve is constant over time (only spatially varying)
- Averaging temperature over lags 0-3 is adequate for heat effects
- Spatial and temporal residual confounding captured by BYM2, RW2 and iid year terms
- Poisson counts with spline functional form correct
- NDVI and 2010 NO2 are valid proxies for exposure over 2011-2022
- Linear interpolation of yearly population gives daily population

## Evaluation design
Application to Swiss data with comparison against published national and European estimates. Four sensitivity analyses: variance-specific versus population weights for canton aggregation; less restrictive prior on day of year; added unstructured space-by-year and space-by-day residuals (frequentist-style); comparison with SB-DLNM and a hybrid on 2018-2022. No simulation study of estimator properties in the text.

## Key results (with numbers)
- Nationwide MMT is 15.24 °C.
- Excess deaths attributable to summer heat: 4,446 (95% CrI:3,792 to 5,135) across 12 years, nearly 370 per year.
- Overall AFH 2.78% (95% CrI: 2.37% to 3.21%); above 10% in some municipalities.
- ERH above 2 per thousand in most north-west municipalities; national mean ERH 2.45.
- Weak evidence of temperature effect below 15 °C, steep increase above 20 °C.
- Effect modifiers on ERH after uncertainty propagation: one SD of share older than 85 (3.16%) gives 0.35 (95% CrI: 0.21 to 0.53) more deaths per 1,000; one SD of average temperature (2.67 °C) gives 0.80 (95% CrI: 0.30 to 1.35); one SD of NDVI (0.12) gives 0.12 (95% CrI: -0.16 to 0.43) fewer deaths; one SD NO2 (59.15) gives 0.10 (95% CrI: -0.31 to 0.51) more.
- Basel-Stadt has the steepest canton risk increase; Geneva the lowest; Valais strongest evidence of highest effect.
- Sensitivity (i)-(iii) give robust or identical results; SB-DLNM gives wigglier curves and wider intervals.

## Stated limitations
- Individual-level vulnerability (medication, chronic conditions) unavailable
- Heat-mortality relationship assumed constant over time despite known adaptation
- Lag-averaging 0-3 may miss longer or non-linear lag structure
- Effect modifiers may partly reflect baseline mortality variation rather than heat-specific susceptibility

## Stated future work
- Let spline coefficients vary in time with random-walk or autoregressive priors
- Extend to cold effects and longer lags
- Extend framework to spatial, temporal and spatio-temporal vulnerabilities

## Claims and support
Model captures spatially varying non-linear heat effects across 2,145 municipalities | application | Section 4.2, Figure 2
Uncertainty fully propagated to MMT, ERH, AFH and any aggregation | argument | Section 3.3 (posterior samples)
Results consistent with prior studies | citation | Section 5.1
Spatial disparities driven mainly by age distribution, green space and vulnerability tied to temperature exposure | application | Section 4.6, Figure 4
Our model preferable to SB-DLNM (less wiggly, narrower intervals, more scalable) | application | Section 4.7, supplementary figures
BYM2 with PC priors gives interpretable, transferable hyperpriors | argument | Sections 3.1.1, 5.2
Results robust to weights, seasonality prior, spatiotemporal interactions | application | Section 4.7

## Reader notes
[reader note] No simulation shows that the credible intervals for MMT, ERH or municipality curves have nominal coverage; BYM2 shrinkage toward the national curve in sparse municipalities (small older populations) plausibly biases MMT toward the pooled value and understates real spatial heterogeneity. Narrower intervals than SB-DLNM are presented as an advantage, but narrower is not better without a coverage check.
[reader note] The second stage treats a derived, shrunken quantity (ERH) as an outcome. Its error is correlated with the spatial structure and possibly with covariates, and ERH scales with baseline mortality and the age structure, so the age-over-85 coefficient is partly mechanical, as the authors half admit. Propagating 200 samples treats ERH uncertainty as independent across areas, which the joint posterior does not support.
[reader note] Possible text inconsistency: the text states log RR*_m[x=12]=0 after rescaling to MMT, while the national MMT is 15.24 °C; the rescaling formula is stated for centering at the MMT, not at 12 °C.
[reader note] Section 4.5 says higher risk in Ticino, Valais and Graubunden 'mostly reflecting the French speaking part'; Ticino is Italian-speaking and Graubunden is mixed, so the sentence does not match the data description. The Geneva canton has the lowest RR but AFH is highlighted as high in urban Geneva; the two metrics are not reconciled.
[reader note] The covariate list includes language region, urbanicity and deprivation but only four coefficients are reported in the text; with seven or more modifiers and no multiplicity control, the statements of 'weak evidence' versus effect are based on interval inclusion of zero only. Also, the NDVI interval includes zero yet green space is called a protective driver in the abstract and conclusions.
[reader note] Priors are called N(0,1000) which is ambiguous between variance and precision (R-INLA uses precision); the day-of-year RW2 prior (P(sd>0.01)=0.01) is very tight and was tested only by loosening it.
[reader note] ERH uses observed deaths times the attributable fraction; with Poisson counts the observed-death weighting adds sampling noise that is not part of posterior uncertainty unless handled by simulation. Also the posterior of daily population is interpolated, adding unmodelled error. Poisson without overdispersion term for daily counts is assumed; the iid terms are only at day-of-year, year and municipality.
[reader note] Sensitivity comparison with SB-DLNM uses only 2018-2022 and no out-of-sample or proper scoring criterion; wider intervals do not indicate worse fit. Known results: shrinkage of random effects in BYM2 (Riebler et al., 2016) and errors-in-variables bias in two-stage regressions (Fuller 1987) bear on both concerns.
