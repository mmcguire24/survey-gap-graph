---
paper_id: jrsssa-qnag113
doi: 10.1093/jrsssa/qnag113
title: Bayesian local clustering of age-period mortality surfaces across multiple countries
authors: ["Giovanni Romano", "Emanuele Aliverti", "Daniele Durante"]
journal: JRSS A
date: 2026-10
source_url: https://arxiv.org/pdf/2504.05240
source_version: arXiv preprint (v2, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (Figures 1-10) are not in the text; cluster assignments in Figure 3 are only a garbled list of numbers", "Gibbs sampler formulas (7), (8), (12) partly garbled by extraction", "no supplementary material or code seen", "OECD socio-economic indicator data not described beyond a citation"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a multi-country model of age-period log-mortality surfaces let countries cluster locally, that is differently for each age band and each period, while learning the number of clusters automatically?

## Setup and estimand
Observed log(d/e) for country i, age x, year t is a smooth surface f_it(x) plus Gaussian noise with country-specific variance. The surface is a B-spline expansion with country- and period-specific coefficients. Countries are tied (equal coefficients) within a cluster, separately for each basis j and period t. Targets: the partitions c_jt (summarised by pairwise posterior co-clustering probabilities), coefficient trajectories, and number of clusters over age band and time.

## Data
Human Mortality Database (public): death counts and exposures for 14 countries (Australia, Belgium, Canada, Switzerland, Denmark, Spain, Finland, France, Italy, Netherlands, Norway, Sweden, UK, USA), ages 0 to 98, 88 calendar years 1933-2020, males and females analysed separately. Simulation 1: synthetic data, 5 countries, 10 periods, ages 0 to 100. Simulation 2: Siler fits to HMD data for 4 countries, 10 periods 2005-2014. Socio-economic indicators from OECD (GDP per capita, unemployment, health spending, nutrition, child vaccination), public, start 1970 to 2010 depending on indicator.

## Methods
Quadratic B-splines with 20 bases (each leading on an age band); tied coefficients beta_ijt = beta*_{c_ijt,jt}; cluster values with Gaussian prior around a Gaussian-process mean over time (squared-exponential kernel); temporal random partition prior (Page et al. 2022) with Chinese restaurant process marginal and persistence parameter alpha_j; Beta and Gamma hyperpriors; Gibbs sampler with Escobar-West update for the concentration; point partitions by variation-of-information minimisation (Wade-Ghahramani); eta-squared between sampled partitions and socio-economic indicators.

## Assumptions (as stated or clearly required)
- Log-mortality is Gaussian around a smooth surface, independent across country, age and year, with country-specific variance
- Equal spline coefficients imply similar mortality over the age band where that basis leads
- Abrupt changes between adjacent coefficients are unlikely
- Markovian temporal dependence of partitions with CRP marginals
- Mean of the GP prior set from OLS estimates smoothed by LOESS (data-driven)
- Hyperparameters and GP length scale fixed at defaults

## Evaluation design
Simulation 1: correctly specified model, 5 countries, 10 periods, 6 splines, sigma 0.05, hand-set time-varying true partitions, 20,000 Gibbs iterations with 10,000 discarded; accuracy is the share of correctly co-clustered pairs per posterior sample. Simulation 2: misspecified Siler-based data with enforced overlaps; compare co-clustering probability with weighted absolute log-rate differences; out-of-sample prediction against Siler, Heligman-Pollard, Carriere and Martinelle over 50 replications. Application: 14 countries, hyperparameter sensitivity, co-clustering summaries, USA focus, eta-squared with indicators.

## Key results (with numbers)
Simulation 1 (Table 1): posterior mean co-clustering accuracy above 0.94 for all bases and times except spline 6, where the lowest value is 0.937 and all are above 0.93; spline 1 at t=5 is 0.945. Simulation 2 (Table 2): median distance for pairs with co-clustering probability above 0.5 is 0.0551 (early), 0.0313 (adult), 0.0399 (senescent), versus 0.3920, 0.4590, 0.1620 for pairs at or below 0.5; overall medians (sd) are 0.346 (0.29), 0.406 (0.27), 0.122 (0.15). Changing the inverse-gamma hyperparameters moves Table 2 by at most 0.05; setting mu_j to zero moves it by about 0.1-0.2. Table 3 (RMSE, sd): at 20% held out, proposed 0.10 (0.03), Siler 0.12 (0.04), Heligman-Pollard 0.16 (0.06), Carriere 0.22 (0.06), Martinelle 0.28 (0.02); at 50% held out, 0.13 (0.03), 0.16 (0.03), 0.24 (0.07), 0.22 (0.03), 0.31 (0.01). Application (males): median distance for low co-clustering pairs ranges over [0.325, 0.328], [0.336, 0.339], [0.170, 0.180]; for high co-clustering pairs [0.140, 0.143], [0.142, 0.143], [0.071, 0.072]; all-pair medians (sd) 0.290 (0.25), 0.286 (0.29), 0.137 (0.15). Relative median absolute error of fit 0.0090, 0.0090, 0.0091, 0.0092 across hyperparameter settings. Male-female partition similarity: normalized VI below 0.44 at age 0 and below 0.58 at age 1; above 0.5 after the 1960s at middle ages. Qualitative findings: increasing co-clustering at older ages and later years, child mortality co-clustering concentrated in late 1950s to early 1980s, persistent USA-Finland co-clustering for males, USA-Denmark for adult females.

## Stated limitations
- Conclusions depend on the chosen spline bases
- Only 14 countries have mortality data back to 1933; more countries would need shorter windows
- Association with socio-economic indicators is descriptive (eta-squared has no direction or causal meaning); indicators are not in the model
- Interpretation of coefficient clusters as curve overlap needs caution because three adjacent bases are active at every age

## Stated future work
- Alternative constructions for local clustering of partially overlapping trajectories
- More countries, narrower time windows
- Put socio-economic covariates inside the model via product partition models with covariates and the tRPM prior
- Use for other surfaces from different populations

## Claims and support
Model can recover true local clustering under correct specification | simulation | Section 4.1, Table 1, Figure 4
Coefficient-level clusters translate into similar curves over the leading age band, also under misspecification | simulation | Section 4.2, Table 2
Predictive performance competitive with Siler and better than other parametric models | simulation | Table 3
Results robust to hyperparameters | simulation | Sections 4.2 and 5, limited ranges
Gibbs sampler converges | application | traceplots only, not shown in text
Mortality convergence at old ages and later periods | application | Figures 5 and 7, cited agreement with Vaupel et al. 2011
USA male mortality resembles Finland, linked to suicide and cardiovascular disease and the Nordic Paradox | argument | Section 5.2, no test
Socio-economic indicators associated with mortality clusters | application | Figure 10 eta-squared, no uncertainty beyond posterior mean
Clusters of the number of groups is learned automatically | argument | CRP prior, no consistency proof

## Reader notes
[reader note] Equal coefficients for one basis do not imply equal curves, since three adjacent bases are active at each age; the paper argues the leading-basis interpretation only empirically (Table 2 with medians), and Table 2 uses median distances with no spread, so a pair-level false-clustering rate is not reported.
[reader note] The text states in Simulation 1 that accuracy is above 0.94 except spline 6, while Table 1 shows a minimum of 0.937 for spline 6 and the narrative then says above 0.93; consistent but the 0.94 statement is loose.
[reader note] Siler is called correctly specified in Table 3, yet the data are Siler fits with manually enforced overlaps, so the Siler benchmark is not the true generator; the RMSE gap rests on 50 replications with overlapping sd and no paired test or Monte Carlo error.
[reader note] Noise is independent across age and year although log-rates are strongly autocorrelated; sigma_i then absorbs lack of fit, and posterior co-clustering probabilities are probably overconfident. Posterior predictive checks or residual autocorrelation diagnostics are not shown.
[reader note] Co-clustering probabilities are read at thresholds like 0.5 or as third quartile of pairs with no calibration; the simulation has only 5 countries, far from 14, and scaling of mixing of the partition sampler with n and T is not examined beyond traceplots.
[reader note] The CRP concentration with a Gamma prior and tRPM marginals are not guaranteed to give consistent number of clusters; Miller and Harrison (2013) show CRP-type mixtures are inconsistent for the number of components, so the reported number of clusters in Figure 5 may be inflated by small spurious clusters when sigma is small.
[reader note] eta-squared is computed against partitions with no multiplicity control across 20 bases times many years times 5 indicators, and indicators for the same period are strongly collinear with time trend; spurious cohort-diagonal patterns are likely and the cohort interpretation is not tested. eta-squared also increases mechanically with the number of clusters.
[reader note] The data-driven mean mu_j uses OLS on the same data, so the prior is not independent of the likelihood (empirical Bayes); the paper does show a zero-mean variant degrades clustering.
[reader note] Sensitivity is varied only for inverse-gamma hyperparameters and mu_j; the GP length scale 1.5, spline basis choice, and the Gamma hyperprior on M_j (aM 2e-3) are not varied, yet the paper itself says conclusions depend on the bases. Wars and pandemic years (1940s, 2020) are treated as ordinary observations.
[reader note] Country-specific narratives (Nordic Paradox, Death of Despair) are post hoc readings of a few co-clustering panels without any quantification of posterior uncertainty.
