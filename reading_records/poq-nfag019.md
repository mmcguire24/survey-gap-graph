---
paper_id: poq-nfag019
doi: 10.1093/poq/nfag019
title: The Relevance of Culture: Collectivism Reduces Negativity Biases in Political Trust
authors: ["(single author; name not captured)"]
journal: POQ
date: 2026-06-20
source_url: https://academic.oup.com/poq/advance-article/doi/10.1093/poq/nfag019/8711527
source_version: publisher advance article HTML, CC BY
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["supplementary zip", "reference list"]
record_version: 1
---

## Research question
Does collectivism reduce negativity bias, the larger weight of negative than positive performance perceptions, in political trust?

## Setup and estimand
Difference between spline slopes below and above a midpoint knot of performance perceptions, and its interaction with country (Hofstede) or individual (allocentrism) collectivism.

## Data
World Values Survey 1994-2020 merged with Hofstede scores (text: 131,646 in 50 countries; table: 128,933 and 65,380 in 35 countries); Asian Barometer 2010-2021, 39,875 in 14 societies. Public datasets; replication Harvard Dataverse doi 10.7910/DVN/EPDZGL.

## Methods
Trust index of three 4-point items (alpha 0.80). Linear spline with knot at 5.5 on 1-10 scale. WVS: three-level random-intercept models, random slopes in two models; country controls; no weights. ABS: OLS with country and wave fixed effects, SEs clustered on 14 countries.

## Assumptions (as stated or clearly required)
Linear splines with arbitrary knots capture asymmetry; scale interpretation shared across countries; Hofstede scores stable since the 1970s; ordinal items summed as interval.

## Evaluation design
Two observational datasets; no experiment.

## Key results (with numbers)
WVS egotropic negative-positive slope difference 0.011 (p = .010); egotropic-negative x collectivism -0.089 (p < .001), positive x collectivism ns. Security: negative x collectivism -0.150. ABS: egotropic difference 0.027 (p = .020); allocentrism x positive perceptions about 0.095-0.104 significant; negative interactions ns.

## Stated limitations
Cross-sectional, reverse causation possible; arbitrary knots; bias inferred from asymmetry; WVS and ABS mechanisms diverge.

## Stated future work
Priming experiments; response-time or physiological measures; theory linking country and individual collectivism.

## Claims and support
Collectivism reduces negativity bias in both datasets | multilevel and FE regressions | abstract
Negativity bias is minimal at high collectivism | point estimates without intervals | discussion

## Reader notes
[reader note] N and country counts inconsistent between text and table. [reader note] 14 clusters for clustered SEs; 35-50 clusters with random slopes. [reader note] The two datasets show opposite mechanisms, and the negative-minus-positive interaction difference is never tested. [reader note] Measurement invariance and response styles untested.
