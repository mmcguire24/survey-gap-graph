---
paper_id: jrsssa-qnaf136
doi: 10.1093/jrsssa/qnaf136
title: Improving survey inference in two-phase designs using Bayesian machine learning
authors: ["Xinru Wang", "Anyu Zhu", "Lauren Kennedy", "Abigail Greenleaf", "Qixuan Chen"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/html/2306.04119v2
source_version: arXiv preprint (title and authors match the journal article), v2 April 2026
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplement"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can phase-1 data improve phase-2 population means compared with subsample weighting?

## Setup and estimand
Population mean from a phase-2 subsample of a stratified cluster phase-1 sample.

## Data
Simulations; UPHIA 2020 Uganda cellphone subcohort (PHIA portal, registration).

## Methods
MI-BART and MI-rBART imputation including strata, clusters, weights and a phase-2 adjustment; Rubin's rules with Taylor-linearised within-imputation variance.

## Assumptions (as stated or clearly required)
Phase-2 selection ignorable given auxiliaries and design; comparable auxiliary ranges across phases.

## Evaluation design
Simulation (500 replicates) and application with external benchmark.

## Key results (with numbers)
MI beats weighting in bias, RMSE and coverage overall; worse under covariate-range violations. Uganda vaccination: MI-rBART 53.5 percent [50.8, 56.3] vs weighted about 60-61; benchmark about 57.

## Stated limitations
Bias when ranges differ; propensity uncertainty ignored; direct posterior intervals undercover.

## Stated future work
Hybrid BART; other Bayesian ML; trials.

## Claims and support
MI outperforms weighting | simulation | Fig. 2
Rubin's variance valid | simulation | Fig. 2

## Reader notes
[reader note] Rubin's rules validity is shown only by simulation; congeniality between design-based analysis and BART imputation is not addressed. [reader note] No theory for when MI beats weighting.
