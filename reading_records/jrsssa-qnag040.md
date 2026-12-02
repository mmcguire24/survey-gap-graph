---
paper_id: jrsssa-qnag040
doi: 10.1093/jrsssa/qnag040
title: Balanced and Robust Randomized Treatment Assignments: The Finite Selection Model for the Health Insurance Experiment and Beyond
authors: ["Ambarish Chattopadhyay", "Carl N. Morris", "Jose R. Zubizarreta"]
journal: JRSS Series A
date: 2026-10
source_url: https://arxiv.org/pdf/2205.09736
source_version: arXiv preprint (latest version, number not confirmed); published JRSS A version may differ
read_method: web fetch returning a detailed summary of the full text (some appendix proofs truncated)
read_date: 2026-12-01
gaps_in_reading: ["part of appendix proof of Theorem A2(b)", "published version not seen"]
record_version: 1
---

## Research question
How to randomize units into several treatment groups so groups are balanced and estimates efficient and robust, generalizing Morris's Finite Selection Model from the RAND Health Insurance Experiment?

## Setup and estimand
Sample average treatment effects across G groups; covariate balance; precision of difference-in-means and regression estimators.

## Data
RAND HIE (N = 1,887, G = 4, 20 covariates); ten published randomized studies; simulation. FSM R package on CRAN. Access: HIE public via ICPSR (to confirm).

## Methods
Groups take turns (selection order matrix via SCOMARS) choosing the unit that maximizes the determinant of their information matrix (D-optimal), equivalent to a Mahalanobis-type distance from a reference mean; ridge mixing when singular; randomization tests by repeated FSM draws; regression imputation for PATE.

## Assumptions (as stated or clearly required)
Equal group sizes for the unbiasedness proposition; linear outcome model for efficiency arguments; k well below group size.

## Evaluation design
Case study, ten re-randomized studies, simulation.

## Key results (with numbers)
HIE: average ASMD about 0.02, less than half of complete randomization and rerandomization; randomization-based SEs relative to FSM 2.47 (CRD) and 2.08 (RR). Ten studies: mean ASMD 0.092 CRD, 0.048 RR, 0.041 FSM; second-order 0.091, 0.082, 0.044. Small study (N = 24, k = 10): FSM worse than RR.

## Stated limitations
Not designed for many covariates relative to group size; jagged outcome models may favor complete randomization; general multi-group selection order open.

## Stated future work
General multi-group selection orders; sequential and stratified theory.

## Claims and support
Difference-in-means unbiased under FSM | Proposition A1 (equal sizes, symmetry argument) | appendix
FSM recovers blocked and matched-pair designs | Theorem 4.2 | section 4
FSM is more efficient and robust than CRD and rerandomization | simulation and case studies | sections 6-7

## Reader notes
[reader note] No variance or efficiency theorem; efficiency evidence empirical. [reader note] Unbiasedness proof relies on marginal assignment probabilities without establishing exchangeability. [reader note] Robustness to general outcome models asserted.
