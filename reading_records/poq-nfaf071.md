---
paper_id: poq-nfaf071
doi: 10.1093/poq/nfaf071
title: A Demonstration of Propensity-Score Weighting to Adjust a Social Media Nonprobability Sample Survey of Political Attitudes
authors: ["Michael S. Pollard", "Michael W. Robbins", "Max Griswold"]
journal: POQ
date: 2026-06
source_url: https://academic.oup.com/poq/article/90/2/536/8514213
source_version: publisher HTML, Vol 90(2) Summer 2026, CC BY-NC
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["reference list", "data availability text", "supplementary tables S1-S2"]
record_version: 1
---

## Research question
Can propensity-score weighting make a Twitter-recruited nonprobability sample match a probability panel on political attitudes?

## Setup and estimand
Differences in 27 attitude estimates between weighted nonprobability and probability samples.

## Data
AmeriSpeak probability sample (2,001 completes, 1,972 analytic; cumulative response 4.3 percent), June-July 2022; Twitter promoted-tweet sample from a 1 percent stream (949 completes, 822 analytic), March-July 2022. Data not shareable per IRB. Access: not available.

## Methods
Logistic model for membership in the nonprobability sample on age, gender, race, education, income, ideology, vaccination, technology time and innovativeness; weights (1-gamma)/(d gamma) with d from a beta regression on inverse panel weights; no interactions or trimming; jackknife variance; t-tests per item and K-S test of p-values.

## Assumptions (as stated or clearly required)
Ignorability given covariates; probability panel as benchmark; mode differences (web vs web/phone) ignorable.

## Evaluation design
Two-sample comparison before and after weighting; covariate-drop sensitivity.

## Key results (with numbers)
Before weighting 24 of 27 items differ; after weighting 2 of 27. Design effect 8.99. Dropping ideology: 14 items differ; dropping income 7; education 4. Daily Twitter use 97.6 vs 17.3 percent.

## Stated limitations
Some users bypassed verification; one platform and period; small nonprobability n; variance inflation may mask bias.

## Stated future work
Larger replications; other platforms; nonpartisan topics; richer propensity models.

## Claims and support
Weighting reconciles differences for 25 of 27 attitudes | non-significance after weighting | abstract

## Reader notes
[reader note] With design effect about 9 the effective nonprobability n is about 90, so non-significance is weak evidence of agreement; equivalence tests needed. [reader note] Self-reported ideology from the same survey drives the result and is close to the outcomes. [reader note] Mode mismatch unexamined.
