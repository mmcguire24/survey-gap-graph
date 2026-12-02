---
paper_id: jrsssa-qnaf187
doi: 10.1093/jrsssa/qnaf187
title: Topic modelling for free-response text data from a complex survey
authors: ["Namitha V Pais", "Scott H Holan", "Paul A Parker"]
journal: JRSS A
date: 2026-07
source_url: https://www.arxiv.org/pdf/2501.13777
source_version: arXiv preprint v1 (2025); published version may differ
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["published-version changes"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How should topic models for open-ended survey responses account for informative sampling?

## Setup and estimand
Mixture-of-unigrams topic model with topic proportions theta; pseudo-likelihood weighting of each document's likelihood by scaled survey weights (sum to n); hierarchical MoU variant.

## Data
ANES open-ended responses with survey weights; public data.

## Methods
Weighted pseudo-likelihood MoU and hierarchical MoU fitted by MCMC; unweighted versions as comparison.

## Assumptions (as stated or clearly required)
- Weights scaled to sum to n give correct pseudo-posterior spread
- Informative sampling via inclusion probabilities related to topic

## Evaluation design
Simulation with informative sampling from a synthetic population; ANES application.

## Key results (with numbers)
Weighted models recover population topic proportions with lower bias than unweighted ones in simulation.

## Stated limitations
- Pseudo-posterior variance not calibrated
- Number of topics chosen informally

## Stated future work
- Variance adjustment for pseudo-posteriors
- Extension to LDA-type models

## Claims and support
Weighted topic model reduces bias: simulation | Application to ANES: application

## Reader notes
[reader note] Pseudo-posteriors with weights summing to n are known to misstate variance (Williams and Savitsky); no sandwich adjustment is applied.
