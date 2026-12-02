---
paper_id: jssam-smaf005
doi: 10.1093/jssam/smaf005
title: Unifying Small Area Estimators Based on Area-Level and Unit-Level Models Through Calibration
authors: ["William Acero", "Isabel Molina", "J. Miguel Mar\u00edn"]
journal: JSSAM
date: 2026-04
source_url: https://arxiv.org/html/2403.15384
source_version: arXiv preprint (title and authors match the journal article), v3 March 2026
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: []
read_date: 2026-12-01
record_version: 1
---

## Research question
Can area-level and unit-level SAE be unified so sampling variances are consistently estimated?

## Setup and estimand
Calibrated aggregation of the BHF model gives an FH model with psi_d = sigma_e^2 N_d^-2 sum (w_di^C)^2; unified predictor with gamma_d^C.

## Data
Simulation (D = 25, N_d = 10,000); Colombia Saber 11 2018 test data (D = 33).

## Methods
Calibration, unified EBLUP from unit or area fit, parametric bootstrap MSE.

## Assumptions (as stated or clearly required)
Normal effects and errors; BHF holds; positive calibrated weights with max weight share O(1/n_d); D large.

## Evaluation design
Theory, simulation, application.

## Key results (with numbers)
At n_d = 3: ARB/RRMSE FHD 0.11/5.43, UA 0.05/2.53, U 0.06/1.93. Prasad-Rao underestimates FHD MSE for n_d <= 10; bootstrap tracks.

## Stated limitations
No analytical MSE for UA/FHA; bootstrap consistency unproven; normality; one covariate.

## Stated future work
Analytical MSE for FHA.

## Claims and support
Calibrated aggregation yields FH | derivation | Sec. 4
Self-benchmarking | proof | App. B
Bootstrap consistent | assertion | Sec. 5

## Reader notes
[reader note] Variance-component consistency as D grows is asserted, not proven. [reader note] Table 2 row labels appear misaligned.
