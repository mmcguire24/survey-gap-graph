---
paper_id: jssam-smaf050
doi: 10.1093/jssam/smaf050
title: BART-FH: Flexible Nonlinear Modeling for Small Area Estimation
authors: ["Paul A. Parker", "Abdulhakeem Eideh"]
journal: JSSAM
date: 2026-04-23
source_url: https://academic.oup.com/jssam/advance-article/doi/10.1093/jssam/smaf050/8661508
source_version: publisher advance article HTML, CC BY
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["references"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Does replacing the linear Fay-Herriot mean with BART improve area-level estimates and intervals?

## Setup and estimand
y_i ~ N(theta_i, sigma_i^2) with known sigma_i^2; theta_i = f(x_i) + v_i, f a sum of trees, v_i ~ N(0, tau^2); estimand theta_i.

## Data
2021 ACS 5-year tract median household income, California, 8,927 tracts; covariates from ACS and 2020 census. Access: public.

## Methods
Gibbs sampler alternating random effects, tau^2 and weighted BART on pseudo-responses; log scale with delta-method variances.

## Assumptions (as stated or clearly required)
Known sampling variances; normal sampling errors and random effects; independent areas; covariates without error; fixed hyperparameters.

## Evaluation design
Empirical simulation treating ACS estimates as truth (200 replicates); application.

## Key results (with numbers)
Relative MSE vs direct: FH 0.752, NN 0.711, BART-FH 0.560 (abundant covariates); 95 percent coverage FH 94.4, BART-FH 92.3. Application: tau^2 posterior mean six times smaller than FH.

## Stated limitations
Prior on tau^2 has little mass near zero; more computation; residual checks only marginal.

## Stated future work
Spatial random effects; multivariate responses; covariate measurement error; variable importance.

## Claims and support
Lower MSE than FH | simulation | Tables 1-2
Gain due to variable selection | argument | Sec. 3
Robust to tree hyperparameters | assertion | Sec. 2

## Reader notes
[reader note] Coverage falls below nominal as gains rise; no explanation of the coverage loss. [reader note] Covariates are themselves ACS estimates, which can inflate apparent gains. [reader note] Simulation truth equals the published estimates used to build covariates.
