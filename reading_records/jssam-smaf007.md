---
paper_id: jssam-smaf007
doi: 10.1093/jssam/smaf007
title: Temporal M-Quantile Models and Robust Bias-Corrected Small Area Predictors
authors: ["Mar\u00eda Bugallo", "Domingo Morales", "Nicola Salvati", "Francesco Schirripa Spagnolo"]
journal: JSSAM
date: 2026-06
source_url: https://arxiv.org/html/2407.09062
source_version: arXiv preprint (title and authors match the journal article), v1 July 2024
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplement after A.2"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can M-quantile small area estimation handle time-dependent unit-level data with a data-driven robustness parameter?

## Setup and estimand
Domain-time means; time-weighted M-quantile regression; bias-corrected predictor BTMQ with tuning c_phi.

## Data
Simulations; Spanish Living Conditions Survey 2013-2022, 23 provinces (official microdata).

## Methods
IRLS with Huber psi; AR-based time weights; c_phi chosen by minimising estimated MSE; first-order MSE approximation.

## Assumptions (as stated or clearly required)
About 30 technical conditions (moments, smoothness, independence, bounded sampling fractions).

## Evaluation design
Simulation (500 reps) and application.

## Key results (with numbers)
No outliers: BTMQ RRMSE 0.553 vs EBLUP 0.655. With area outliers EBLUP has lower bias (0.062 vs 0.394). Theorem 2: unique optimal c_phi in [0, max|u|].

## Stated limitations
Continuous outcomes, linear quantities only; MSE estimator degrades with outliers; distribution of c_phi unstudied.

## Stated future work
Second-order MSE; discrete outcomes; spatio-temporal; outlier tests.

## Claims and support
Unique optimal c_phi | proof | Theorem 2
BTMQ outperforms EBLUP | simulation | Table 1

## Reader notes
[reader note] Claim of outperforming EBLUP is contradicted in one scenario. [reader note] Using selected c_phi for outlier detection has no error-rate control.
