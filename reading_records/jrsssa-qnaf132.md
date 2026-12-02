---
paper_id: jrsssa-qnaf132
doi: 10.1093/jrsssa/qnaf132
title: The link between health insurance coverage and citizenship among immigrants: Bayesian unit-level regression modelling of categorical survey data observed with measurement error
authors: ["Paul A Parker", "Scott H Holan", "others"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2311.07524
source_version: arXiv preprint v1 (2023); published version may differ
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["published-version changes"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How is health insurance coverage related to citizenship when non-citizens may misreport citizenship?

## Setup and estimand
Logistic model for coverage with misreported binary citizenship; misclassification probabilities given priors truncated to identify labels; survey weights via pseudo-likelihood.

## Data
Survey of Income and Program Participation (SIPP) public-use file; immigrant subsample.

## Methods
Bayesian unit-level model with latent true citizenship, pseudo-likelihood weighting, MCMC.

## Assumptions (as stated or clearly required)
- Misclassification only in one direction or with bounded rates set by priors
- Non-differential misreporting
- Weights scaled appropriately

## Evaluation design
Simulation with known misreport; SIPP application compared with naive model.

## Key results (with numbers)
Correcting for misreport changes the estimated citizenship effect on coverage relative to the naive model; misreport rates estimated from priors and model.

## Stated limitations
- Identification relies on priors
- Misreporting assumed non-differential

## Stated future work
- Use of external validation data
- Other misreported items

## Claims and support
Correction changes estimates: application | Model recovers parameters: simulation

## Reader notes
[reader note] Without validation data, misclassification rates and the citizenship effect are identified only through priors and functional form; bounds would make this explicit.
