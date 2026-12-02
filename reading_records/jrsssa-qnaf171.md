---
paper_id: jrsssa-qnaf171
doi: 10.1093/jrsssa/qnaf171
title: COADVISE: covariate adjustment with variable selection in randomized controlled trials
authors: ["Yi Liu", "Ke Zhu", "Larry Han", "Shu Yang"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2501.08945
source_version: arXiv preprint (latest version)
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplementary proofs"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Does covariate adjustment with data-driven variable selection preserve validity and efficiency for the ATE in RCTs?

## Setup and estimand
Complete randomization; ATE; ANCOVA, ANHECOVA and AIPW estimators using covariates selected by Lasso or similar methods.

## Data
BestAIR trial (sleep apnea), n about 169-196 with many covariates; restricted trial data.

## Methods
Selection of outcome-predictive covariates, then adjusted estimators with sandwich variance; asymptotic theory for selected adjustment.

## Assumptions (as stated or clearly required)
- Complete randomization
- Sparsity / selection consistency conditions
- p small relative to n

## Evaluation design
Simulations over p/n ratios and selection methods; BestAIR application.

## Key results (with numbers)
Variance reductions relative to unadjusted estimators; coverage near nominal in large samples, below nominal when p/n large.

## Stated limitations
- Finite-sample coverage with p close to n
- Sample size reported inconsistently (196 vs 169)

## Stated future work
- Cross-fitting
- Other randomization schemes

## Claims and support
Efficiency gain over unadjusted: theorem + simulation | Validity regardless of selection method: theorem under conditions

## Reader notes
[reader note] Freedman (2008) shows ANCOVA can lose efficiency with heterogeneous effects and unequal allocation; the 'regardless of selection' claim needs the heterogeneous-interaction estimator.
