---
paper_id: jrsssa-qnaf181
doi: 10.1093/jrsssa/qnaf181
title: Supervised network prediction for household statistics
authors: ["Li-Chun Zhang"]
journal: JRSS A
date: 2026-07
source_url: https://eprints.soton.ac.uk/506829/2/qnaf181.pdf
source_version: published version, institutional repository, CC BY
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplementary tables"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can household statistics be produced from a population register plus a sample of addresses by predicting household membership as a network classification problem?

## Setup and estimand
Persons registered at an address form a graph; a household is a connected component. Target: totals of households by type and size. Train a classifier of person-person household links on sampled addresses (true households observed), predict at unsampled addresses, then aggregate.

## Data
Norwegian population register with dwelling identifiers; sampled addresses with true household composition; administrative data, restricted access.

## Methods
Spectral embeddings of the address graph, community detection, supervised edge classifier (random forest / logistic); aggregation of predicted households to totals; design-based argument for unbiasedness of a model-assisted total.

## Assumptions (as stated or clearly required)
- Sampled addresses are a probability sample
- Register relationships are recorded without error
- Classifier trained on sampled addresses transfers to unsampled addresses

## Evaluation design
Out-of-sample prediction accuracy on held-out sampled addresses; comparison with register-based rule.

## Key results (with numbers)
Classifier improves on deterministic register rules for multi-household addresses; household-type totals close to sample-based estimates (paper gives accuracy figures for complex addresses).

## Stated limitations
- Register errors (wrong address) are not modeled
- Variance of predicted totals not fully developed for complex designs

## Stated future work
- Variance estimation for predicted totals
- Extension to other register-based censuses

## Claims and support
Predicted totals approximately unbiased: argument (design-based) | Classifier better than rules: application

## Reader notes
[reader note] The model-assisted difference estimator that combines predictions with sampled truth is the route to design unbiasedness; the plug-in sum of predictions is not design-unbiased.
