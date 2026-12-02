---
paper_id: jrsssa-qnaf207
doi: 10.1093/jrsssa/qnaf207
title: An Age-Period-Cohort model for the gender gap in youth and early adult mortality
authors: ["Giacomo Lanfiuti Baldi", "Andrea Nigri"]
journal: JRSS A
date: 2026-10
source_url: https://academic.oup.com/jrsssa/advance-article/doi/10.1093/jrsssa/qnaf207/8407249
source_version: publisher HTML, open access
read_method: web fetch returning a detailed summary of the full text (two passes)
gaps_in_reading: ["supplement"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How has the male-female mortality gap at ages under 45 evolved and how can it be forecast?

## Setup and estimand
APC model with skew-normal response for the sex ratio of mortality rates; APC linear dependency resolved by constraints; forecasts by time-series extrapolation of period and cohort effects.

## Data
Human Mortality Database (public), USA and other countries, ages under 45, 1960-2020.

## Methods
Bayesian APC with skew-normal likelihood; ARMA-type extrapolation; comparison with Bayesian APC (BAPC).

## Assumptions (as stated or clearly required)
- Identifying constraint on APC trends
- Skew-normal errors
- Period and cohort effects extrapolate smoothly

## Evaluation design
Rolling forecast windows with accuracy metrics compared with BAPC.

## Key results (with numbers)
Proposed model wins most forecast comparisons (reported as a large share of windows).

## Stated limitations
- APC identification
- Forecast intervals ignore parameter uncertainty in extrapolation

## Stated future work
- Other countries and age ranges

## Claims and support
Better forecasts than BAPC: out-of-sample comparison | Gap trends: application

## Reader notes
[reader note] Win counts across overlapping windows are not a test; Diebold-Mariano tests would show whether differences are significant.
