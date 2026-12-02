---
paper_id: jssam-smaf006
doi: 10.1093/jssam/smaf006
title: The Confidence Interval Coverage (CIC): A Specific Utility Metric for Synthetic Data
authors: ["James Edward Jackson"]
journal: JSSAM
date: 2026-06
source_url: https://academic.oup.com/jssam/advance-article/doi/10.1093/jssam/smaf006/8165633
source_version: publisher HTML, open access
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplementary simulation tables"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Is the share of synthetic-data confidence intervals that cover the original-data estimate (CIC) a useful utility measure, compared with confidence interval overlap (CIO)?

## Setup and estimand
CIC = proportion of synthetic datasets whose interval for a parameter contains the original-data estimate; CIO = average overlap of synthetic and original intervals.

## Data
Simulated data and an applied synthetic dataset (census-type microdata); synthetic data public, originals restricted.

## Methods
Simulations varying synthesis model error, interval width and number of synthetic datasets; comparison of CIC and CIO.

## Assumptions (as stated or clearly required)
- Normal sampling distributions
- Original estimate treated as target

## Evaluation design
Simulation study plus application.

## Key results (with numbers)
CIC tracks synthesis bias more directly than CIO; CIO values such as 0.60 and 0.74 arise from very different interval widths.

## Stated limitations
- Single-parameter focus
- No theory for CIC sampling variability

## Stated future work
- Multivariate extensions
- Thresholds for acceptable CIC

## Claims and support
CIC more interpretable than CIO: simulation | CIO ambiguous: simulation

## Reader notes
[reader note] CIC is a coverage proportion estimated from finite replicates and needs a Monte Carlo standard error; its expectation has a closed form under normality.
