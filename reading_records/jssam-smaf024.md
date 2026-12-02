---
paper_id: jssam-smaf024
doi: 10.1093/jssam/smaf024
title: Inference for the Quantile Ratio Inequality Index in the Context of Survey Data
authors: ["Silvia Scarpa", "Maria Rosaria Ferrante", "Stefan Sperlich"]
journal: JSSAM
date: 2026-06
source_url: https://cris.unibo.it/retrieve/handle/11585/1043697/aca30fb0-5142-418b-92a0-420c28e6c262/smaf024.pdf
source_version: publisher PDF, CC BY 4.0 (institutional repository)
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: []
read_date: 2026-12-01
record_version: 1
---

## Research question
Can the quantile ratio index and its standard error be estimated from complex survey data?

## Setup and estimand
QRI = 1 - integral of Q(p/2)/Q(1-p/2) dp; finite-population grid version with M = 100.

## Data
GB2 synthetic population; IT-SILC 2017 (48,446 people; Eurostat licence).

## Methods
Weighted quantile types 4-9, Harrell-Davis, Laeken; influence-function linearisation; naive, calibrated, superpopulation and rescaling bootstraps.

## Assumptions (as stated or clearly required)
Continuous positive incomes; valid design weights; kernel density bandwidth rule.

## Evaluation design
Design-based simulation.

## Key results (with numbers)
QRI_d6 at 3 percent sampling: RB -3.66, RRMSE 15.4 percent. Linearisation variance relative bias -100 percent in all regions; rescaling bootstrap median RB +31 percent.

## Stated limitations
No dominant quantile estimator; linearisation fails; results on request.

## Stated future work
None stated.

## Claims and support
QRI nearly unbiased | simulation | Tables
Linearisation underestimates variance | simulation | Table 5
Bounded influence function | argument | Fig. 2

## Reader notes
[reader note] A -100 percent variance bias suggests an error in the linearised variable or density step, not an inherent failure. [reader note] No coverage reported.
