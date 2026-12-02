---
paper_id: jrsssa-qnaf192
doi: 10.1093/jrsssa/qnaf192
title: Randomization inference for before-and-after studies with multiple units: an application to a criminal procedure reform in Uruguay
authors: ["Matias D. Cattaneo", "Carlos D\u00edaz", "Roc\u00edo Titiunik"]
journal: JRSS A
date: 2026-10
source_url: https://titiunik.github.io/files/publications/CattaneoDiazTitiunik2025-JRSSA.pdf
source_version: author copy dated 2025-08-08 (revised submission); arXiv 2410.15477v2
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplement"]
read_date: 2026-12-01
record_version: 1
---

## Research question
What was the immediate effect of Uruguay's 2017 criminal procedure reform on police reports, using finite-sample randomization inference?

## Setup and estimand
Average effect in symmetric windows of tau days around adoption across 62 Montevideo neighborhoods; difference in treated and untreated averages.

## Data
Daily police reports by neighborhood (Ministry of the Interior). Access: not stated.

## Methods
Treatment-reversal and adoption-timing assignment mechanisms; p-values by enumeration or simulation; placebo-date window selection; joint tests.

## Assumptions (as stated or clearly required)
No local time trend in the window (TR); fixed potential outcomes and known assignment law.

## Evaluation design
Randomization inference with falsification tests.

## Key results (with numbers)
W7: 0.403 reports per neighborhood-day (TR p = .013), about 25 per day (8.2 percent); W14 TR p = .020, AT p = .021; W1 p = .131. Placebo years mostly null.

## Stated limitations
Untestable no-trend assumption; reporting changes; short-term only.

## Stated future work
Time-adjusted statistics; other assignment mechanisms; real-time monitoring.

## Claims and support
Finite-sample valid inference in small windows | theory | Sec. 3
Reform raised reports about 8 percent | application | Sec. 4

## Reader notes
[reader note] Window choice uses placebo p-values, a data-dependent selection whose effect on size is not analysed. [reader note] A local linear trend would bias the TR statistic by a known amount; bounds are possible.
