---
paper_id: jrsssa-qnaf145
doi: 10.1093/jrsssa/qnaf145
title: Doubly robust nonparametric efficient estimation for healthcare provider evaluation
authors: ["Herbert Susmann", "Yiting Li", "Mara A. McAdams-DeMarco", "Iv\u00e1n D\u00edaz", "Wenbo Wu"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2410.19073
source_version: arXiv preprint (title and authors match the journal article), v1 Oct 2024
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplement proofs"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How to estimate direct and indirect standardized provider metrics efficiently and nonparametrically?

## Setup and estimand
Direct phi(a) = E[Y^a]; indirect psi1 = E[Y | A=a], psi2 = E[E[Y|W] | A=a], difference and ratio (SRR).

## Data
USRDS Medicare ESRD dialysis readmissions, New York, 84 providers, N = 30,297 (restricted). Simulations.

## Methods
Efficient influence functions; cross-fitted TMLE; double robustness.

## Assumptions (as stated or clearly required)
No unmeasured confounding; strong positivity for direct, weak for indirect.

## Evaluation design
Theory, simulation, application.

## Key results (with numbers)
Indirect EIF depends on pi, not 1/pi. Simulation coverage 92-97 percent when nuisances well estimated; 0 percent for psi2 when both misspecified. Propensities as low as 1.6e-8.

## Stated limitations
Unmeasured confounding; indirect ratios use different reference populations; small providers noisy.

## Stated future work
Sensitivity analysis; case-mix clustering; Bayesian TMLE shrinkage.

## Claims and support
EIFs and efficiency bounds | proof | Theorems 1-2
TMLE efficient and doubly robust | proof | Theorems 4-5

## Reader notes
[reader note] Flagging providers with 84 simultaneous tests has no multiplicity control. [reader note] No sensitivity analysis for unmeasured case-mix, though the indirect estimand has a simple bias form.
