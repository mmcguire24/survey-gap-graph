---
paper_id: jrsssa-qnaf120
doi: 10.1093/jrsssa/qnaf120
title: Capturing the spatio-temporal diffusion effects of armed conflict: a nonparametric smoothing approach
authors: ["Daniel Racek", "Paul W Thurner", "G\u00f6ran Kauermann"]
journal: JRSS A
date: 2026-07
source_url: https://academic.oup.com/jrsssa/advance-article/doi/10.1093/jrsssa/qnaf120/8216735
source_version: publisher HTML (all rights reserved; text served)
read_method: web fetch returning a detailed summary of the full text (first 100k characters of the page summarized; later sections not summarized)
gaps_in_reading: ["later results, conclusion and robustness checks not summarized"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can a regression capture spatial and temporal diffusion of armed conflict while staying interpretable?

## Setup and estimand
Poisson GAM for monthly battle deaths per grid cell; diffusion term sums lagged logged fatalities over a space-time cylinder with exponential-decay bases and ridge penalty; population interaction variant.

## Data
UCDP GED battle deaths on PRIO 0.5-degree grid over Africa, 2000-2020 (2.68 million cell-months); WorldPop, World Bank, Polity covariates; public with OSF repository.

## Methods
mgcv GAM; train 2000-2018, test 2019-2020; deviance-based metrics; comparison with lag models.

## Assumptions (as stated or clearly required)
- No common time shocks beyond covariates
- Exponential decay shape
- Independent Poisson given predictors

## Evaluation design
Out-of-sample explained deviance against reference models.

## Key results (with numbers)
Explained deviance 37.3 percent in-sample, 33.5 percent out-of-sample (M1); population interaction model 36.8 percent out-of-sample; best reference 29.7 percent.

## Stated limitations
- Exponential shape imposed
- Basis-dimension reporting inconsistent (100 vs 1,056)

## Stated future work
- Other diffusion processes
- Other exponential-family outcomes

## Claims and support
Conflict diffuses over long distances and times: model fit | Conflict starts in dense areas and spreads: interaction estimates

## Reader notes
[reader note] Without time fixed effects, common shocks load on lagged neighbour terms; standard errors for overlapping cylinders are not discussed.
