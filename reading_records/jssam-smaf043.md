---
paper_id: jssam-smaf043
doi: 10.1093/jssam/smaf043
title: Correcting Selection Bias in Non-Probability Two-Phase Payment Surveys
authors: ["Heng Chen", "John Tsang"]
journal: JSSAM
date: 2026-09
source_url: https://www.bankofcanada.ca/wp-content/uploads/2025/06/swp2025-17.pdf
source_version: Bank of Canada Staff Working Paper 2025-17 (June 2025); published JSSAM version may differ
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["published version not seen", "appendix proofs"]
record_version: 1
---

## Research question
How to estimate population quantities from a non-probability two-phase survey (questionnaire then diary) using a reference probability sample?

## Setup and estimand
Totals, Hajek means and medians (cash share of payments) from phase-2 diary data with estimated phase-1 and phase-2 selection probabilities.

## Data
Reference CPSS 5 (n = 3,961); Bank of Canada 2020 Cash Alternative Survey wave 2 phase 1 (n = 3,893) and diary phase 2 (n = 2,084). Microdata on request from the Bank; code on request. Access: restricted.

## Methods
Phase-1 logistic selection model fit by pseudo-likelihood combining the non-probability sample with HT sums over the reference sample; phase-2 logistic model on phase-1 sample; weights 1/(pi1 pi2); KL calibration in both phases; linearized variance, simplified plug-in, and pseudo-population bootstrap.

## Assumptions (as stated or clearly required)
Ignorability given x; positivity; independence; reference sample independent of non-probability sample; negligible phase-1 sampling fraction; correct logistic models; Poisson phase 2.

## Evaluation design
Simulation (N = 20,000, 12,000 reps) and application.

## Key results (with numbers)
Simulation: relative bias of totals 0.01-0.07 percent; calibration efficiency gains (uncalibrated 343-427 relative to 100); coverage 94.6-95.6 percent; variance-estimator relative bias -5 to +4 percent. Application: cash volume share 23.5 percent (SE 1.17).

## Stated limitations
Relies on ignorability; calibration variables may need strengthening; reference design approximated as Poisson.

## Stated future work
Sensitivity analysis for ignorability (Hartman and Huang).

## Claims and support
Estimator consistent with linearized variance | Theorem 1 | section 3
Pseudo-population bootstrap is consistent | Proposition 3 (uncalibrated total only) | section 4
All variance estimators perform excellently | simulation | section 5

## Reader notes
[reader note] Asymptotic normality used for intervals but not proven. [reader note] Bootstrap consistency proven only for uncalibrated totals, not calibrated estimates or medians. [reader note] Negligible sampling fraction assumed while simulation uses about 5 percent.
