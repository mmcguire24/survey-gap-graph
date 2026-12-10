---
paper_id: jrsssa-qnae058
doi: 10.1093/jrsssa/qnae058
title: Spatial data fusion adjusting for preferential sampling using integrated nested Laplace approximation and stochastic partial differential equation
authors: ["Ruiman Zhong", "Andr\u00e9 Victor Ribeiro Amaral", "Paula Moraga"]
journal: JRSS A
date: 2025-01
source_url: https://arxiv.org/pdf/2309.03316
source_version: arXiv preprint v3 (submitted version, 5 Jun 2024); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (maps, Figure 4 panels, Figure 7 envelope) are not in the text", "Supplementary Material (Tables 3 to 8 with remaining scenarios, misspecified-threshold results, parameter-estimate tables) not available", "equations partly garbled by extraction (integrals, Wasserstein formula)"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can point data from monitors and areal data (e.g. satellite grids) be fused in a Bayesian melding model that also corrects for preferential sampling of the point locations, and fitted fast with INLA-SPDE?

## Setup and estimand
A latent Gaussian random field with Matérn covariance underlies both point and areal responses. Point locations follow a log-Gaussian Cox process whose log intensity shares the field through a parameter gamma (gamma = 0 means non-preferential). Targets are the predicted surface on a grid and model parameters (fixed effect, microergodic parameter, gamma). In the application, areal data get their own scaling zeta of the field.

## Data
Simulation: unit square, 100 and 250 point locations, areal averages on 4, 25 or 100 cells, 100 surfaces per scenario, six scenarios (public, synthetic). Application: EPA annual PM2.5 monitor data for 2019, more than 900 points (public); 280 satellite-derived areal values from Hammer et al. (2020, 2022), described as 25x25 degrees resolution (public); state-level population density from the US Census Bureau as covariate (public).

## Methods
PSmelding: Gaussian response model for points and areal averages given a shared latent field; LGCP sampling model log(lambda(s)) = alpha X(s) + gamma phi(s); Matérn field via SPDE finite-element GMRF; LGCP likelihood approximated on the dual mesh (Simpson et al. 2016); areal data enter via a projector matrix with equal weights over mesh nodes inside the cell; fitting with R-INLA. Comparators: Melding (no preferential adjustment) and PSgeo (points only, with adjustment). Criteria: MSE, MAE, Wasserstein distance, 95% coverage probability and interval score for parameters. A perceptron-based Monte Carlo test (Watson 2021) tests for preferential sampling in the application.

## Assumptions (as stated or clearly required)
- Point and areal data share one Gaussian random field (relaxed with a scaling zeta in the application)
- Stationary isotropic Matérn field with fixed smoothness nu = 1
- Dependence between sampling locations and response only through the shared latent field scaled by gamma, given covariates
- Areal data are not preferentially sampled (stated as an implementation choice)
- Gaussian noise; areal average approximated by equal-weight mean over mesh nodes

## Evaluation design
Six simulation scenarios crossing the microergodic parameter (theta) with gamma = 0 or 1, point data from Model (4) or a threshold rule (misspecified), 100 surfaces each, predictions on a 50 x 50 grid. Real-data illustration with no hold-out validation reported in the text.

## Key results (with numbers)
Table 2 (100 points, theta = 200, rho = 0.2, preferential sampling): with 4 areas MSE is 0.47 for Melding, 0.35 for PSmelding and 0.4 for PSgeo; with 25 areas Melding and PSmelding both have MSE 0.26; with 100 areas both have 0.14. WD with 4 areas is 0.84 (Melding), 0.66 (PSmelding), 0.71 (PSgeo). Under non-preferential sampling PSmelding and Melding are similar (MSE 0.39 vs 0.4 with 4 areas). Application (Table 3): gamma 0.38 (std 0.03, 95% interval 0.31 to 0.44); zeta 0.85 (0.74 to 0.95); range for phi 495.32; stdev for phi 1.45; beta1 0.12 (0.01 to 0.27); alpha1 0.57. The perceptron test rejects no preferential sampling at the 5% level for all K-NN values tried.

## Stated limitations
- Effect of point data diminishes as the number of areas grows because the areal likelihood dominates
- Preferential sampling in areal data not handled in the fitted model (only sketched as an extension)
- Gaussian, stationary responses only

## Stated future work
- Non-Gaussian and non-stationary fields
- Spatio-temporal fusion with time-varying gamma
- Preferential sampling of areal units through a Bernoulli selection model

## Claims and support
PSmelding has lowest MSE, MAE and WD under preferential sampling when areal data are few | simulation | Section 4.3.1, Table 2 and Supplementary Material
With no preferential sampling PSmelding matches Melding | simulation | Table 2
PSmelding gives better posterior mean and coverage for the fixed effect and trade-off intervals for hyperparameters | simulation | Section 4.3.2, Supplementary Tables 6 to 8 (not seen)
PSmelding is robust to a threshold sampling rule | simulation | Supplementary Table 3 (not seen)
Population density does not fully explain sampling of PM2.5 monitors | application | Table 3 gamma and the perceptron test
INLA-SPDE is computationally cheaper than MCMC | citation | Introduction and Discussion, no timings reported
First fusion model with preferential sampling | argument | Introduction

## Reader notes
[reader note] No computation times are reported, so the stated speed advantage over MCMC is not shown in the paper.
[reader note] With 25 and 100 areas the MSE and MAE of PSmelding and Melding are identical to the printed decimals (Table 2), so the headline gain is confined to few-area settings, which the authors concede; the Discussion's wording that the benefit holds when preferential sampling occurs is broader than the table.
[reader note] Table 2 reports means with 95% quantile intervals over 100 surfaces that overlap heavily (for example MSE with 4 areas 0.35 (0.26; 0.47) vs 0.4 (0.27; 0.6)); no paired comparison, Monte Carlo standard error or multiplicity control over three metrics, six scenarios and many models is given.
[reader note] The data are simulated from the fitted model class (shared field, correct Matérn smoothness nu = 1), so the main evidence is well-specified; only one misspecification (a threshold rule) is tried and it sits in the unseen supplement.
[reader note] Under the Diggle et al. (2010) model, gamma is weakly identified from a single realisation; with a shared field, gamma is confounded with the intensity intercept and the Matérn range in fixed domains (Zhang 2004). The paper assesses only the microergodic parameter theta, not each parameter, and the Table 3 posterior for gamma depends on priors set from a first fit to the areal data only (an empirical-Bayes use of the same data, not accounted for in the intervals).
[reader note] Equation (4) writes log intensity as alpha X(s) with no intercept while the simulation uses alpha(s) = 0.05; the application includes alpha0, so the text is inconsistent on the intercept.
[reader note] The areal data are described as 25 x 25 degrees and 280 cells, which is inconsistent with the map extent in the figure axes (units presumably should be 0.25 degrees or similar); also the preferential-sampling claim is partly supported by the observation that monitors cluster in high-PM2.5 areas, which is also what a population-density covariate would produce.
[reader note] The Wasserstein formula treats the 'true' predictive distribution as Normal with a true variance, which is not defined for a fixed simulated surface; how sigma is obtained in the WD is not explained.
[reader note] The real-data application has no hold-out or cross-validation, so the benefit of the correction on PM2.5 prediction is not demonstrated; the Mercator projection with km units over the whole USA distorts distances that drive the Matérn range (495.32 km).
[reader note] Relation to survey inference: preferential sampling is informative (outcome-dependent) selection; the design-based counterpart is the Horvitz-Thompson or pseudo-likelihood route (Pfeffermann and Sverchkov), and Gelfand et al. (2012) show conditioning on the covariates suffices when selection depends only on them. The model-based correction here is valid only if the shared-field LGCP is correctly specified.
