---
paper_id: jrsssa-qnaf129
doi: 10.1093/jrsssa/qnaf129
title: Identifying enhanced generalized linear model estimation with nonignorable missing outcomes
authors: ["Kenji Beppu", "Jinung Choi", "Kosuke Morikawa", "Jongho Im"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/html/2204.10508
source_version: arXiv preprint (title and authors match the journal article), v4 Dec 2024
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: []
read_date: 2026-12-01
record_version: 1
---

## Research question
Can a GLM with outcome-dependent logistic nonresponse be identified without instruments, using checkable conditions?

## Setup and estimand
logit P(response | x, y) = h(x; alpha) + beta y; GLM for respondents; population mean and beta.

## Data
Simulations; Korean Survey of Household Finances 2021 (n = 17,632, public via MDIS); 2012 Seoul exit poll.

## Methods
Identification theorems; fractional imputation with EM; sandwich variance.

## Assumptions (as stated or clearly required)
Logistic response model; exponential-family outcome; continuous covariates; mean structure richer than h.

## Evaluation design
Theory, simulation (B = 1,000), two applications.

## Key results (with numbers)
FI bias -0.002, coverage 94.2 percent when identified; under weak identification coverage 99.7 percent and beta RMSE 1.159. Household survey: FI 8.324 vs truth 8.316 (CC 8.513).

## Stated limitations
Logistic response only; weak identification near boundary; congeniality for MI unresolved.

## Stated future work
Congeniality for MI; alternative response models.

## Claims and support
Instrument-free identification | proof | Theorems 1-3
FI performs well | simulation | Table 1

## Reader notes
[reader note] Identification rests on functional-form restrictions (logistic response, polynomial bases); under small misspecification the identified set may be wide. [reader note] No test or diagnostic for weak identification.
