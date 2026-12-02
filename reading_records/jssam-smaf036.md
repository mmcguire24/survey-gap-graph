---
paper_id: jssam-smaf036
doi: 10.1093/jssam/smaf036
title: Smoothed Pseudo-Population Bootstrap Methods with Applications to Finite Population Quantiles
authors: ["Vanessa McNealis", "Christian Leger"]
journal: JSSAM
date: 2026-09
source_url: https://arxiv.org/html/2410.07996v2
source_version: arXiv v2 (29 Sep 2025); published JSSAM version may differ
read_method: web fetch returning a detailed summary of the full text (Appendix C end and D not seen)
read_date: 2026-12-01
gaps_in_reading: ["end of Appendix C", "Appendix D"]
record_version: 1
---

## Research question
Can smoothing the pseudo-population improve bootstrap variance estimation and intervals for finite-population quantiles?

## Setup and estimand
Variance (MSE) of a sample quantile estimator under single-stage high-entropy designs; confidence intervals for the median and third quartile.

## Data
Simulated populations (symmetric and skewed), n = 100 or 500, sampling fraction 7 or 30 percent. Code on GitHub; data on request.

## Methods
Pseudo-population by replicating units floor(1/pi) times plus residual draws; add h times kernel noise to each value; resample with the original design; MSE from B replicates; bandwidth by double bootstrap on a grid h = C n^(-1/5) or Silverman-type plug-in (SRSWOR).

## Assumptions (as stated or clearly required)
Smooth bounded superpopulation density; second-order kernel; high-entropy design; plug-in assumes normality.

## Evaluation design
Simulation: 2,000 replicates, B = 1,000, D = 50.

## Key results (with numbers)
Symmetric median n = 100, f = 7 percent: relative RMSE 56.1 (unsmoothed), 41.8 (double bootstrap), 33.8 (plug-in), but double-bootstrap bias 26.9 vs 15.0. Skewed median n = 500: 33.8, 16.7, 46.0 (plug-in fails). Basic intervals: unsmoothed two-tail error 13.8 vs 3.3 smoothed; smoothed asymptotic intervals conservative.

## Stated limitations
Smoothing improves stability not bias; plug-in limited to SRSWOR; double bootstrap costly; bandwidth tuned for MSE not coverage.

## Stated future work
Multistage designs; calibrated weights; item nonresponse; coverage-oriented bandwidth.

## Claims and support
Smoothing improves the convergence rate of the bootstrap variance of a quantile | iid literature by analogy | section 2
Smoothed method improves efficiency | simulation | section 5

## Reader notes
[reader note] No proof of consistency or rate under survey designs; i.i.d. rates transferred by analogy. [reader note] Bias can grow with smoothing.
