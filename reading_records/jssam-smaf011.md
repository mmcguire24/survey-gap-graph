---
paper_id: jssam-smaf011
doi: 10.1093/jssam/smaf011
title: Accounting for Mismatch Error in Small Area Estimation with Linked Data
authors: ["Enrico Fabrizi", "Nicola Salvati", "Martin Slawski"]
journal: JSSAM
date: 2026-06
source_url: https://arxiv.org/html/2405.20149
source_version: arXiv preprint (title and authors match the journal article), manuscript dated 2024-05-31
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["appendix after A"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How should small area predictors be adjusted when covariates come from probabilistic record linkage with mismatches?

## Setup and estimand
Area means under a mixture: correctly linked units follow the regression, mismatched units are independent of covariates with mismatch probability h(d; alpha).

## Data
Model-based simulation; design-based ESSnet/SHIW synthetic population (SHIW public).

## Methods
EM with Monte Carlo E-step for EBLUP-type predictor; weighted Huber EM for M-quantile predictor; Louis-identity and linearisation MSE.

## Assumptions (as stated or clearly required)
Linkage error independent of outcomes and covariates; non-informative sampling; known link h; mismatch parameters estimable.

## Evaluation design
Model- and design-based simulations.

## Key results (with numbers)
Variance-component relative bias 1.6 percent adjusted vs 534 percent naive; adjusted predictors lower RB and RRMSE; EBLUP-type MSE biased downward.

## Stated limitations
g not adjusted for linkage; variance-component uncertainty ignored; missed matches not handled; strong ignorability of mismatches.

## Stated future work
Relax ignorability; missed matches; non-linear outcomes and FH models.

## Claims and support
Adjusted predictors reduce bias and MSE | simulation | Sec. 5
Asymptotically unbiased as D grows | argument | Sec. 3

## Reader notes
[reader note] Identification of the mismatch rate rests on the mixture form; no bound when it is only partly identified.
