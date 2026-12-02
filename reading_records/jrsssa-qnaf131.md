---
paper_id: jrsssa-qnaf131
doi: 10.1093/jrsssa/qnaf131
title: A Bayesian approach to estimate causal peer influence accounting for latent network homophily
authors: ["Seungha Um", "Tracy Sweet", "Samrachana Adhikari"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/html/2405.14789v1
source_version: arXiv preprint (title and authors match the journal article), v1 May 2024 (may predate revisions)
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: []
read_date: 2026-12-01
record_version: 1
---

## Research question
Can causal peer influence be estimated when latent homophily confounds peer effects?

## Setup and estimand
Average causal peer influence tau(g, g') = mu(g) - mu(g') conditional on the network.

## Data
Auburn Park teacher survey networks 2012-2013, 11 schools (access via original authors).

## Methods
Latent space model positions as homophily proxies; BART outcome model; hierarchical LSM for multiple networks; cut-feedback posterior.

## Assumptions (as stated or clearly required)
Consistency, neighbourhood interference, positivity, latent unconfoundedness, proxy sufficiency of latent positions.

## Evaluation design
Simulation (10 replications per setting) and application.

## Key results (with numbers)
LSM adjustment reduces bias and narrows intervals vs naive (figures only); application finds positive non-significant effect.

## Stated limitations
One follow-up year; positivity fails under strong homophily; continuous latent space only; coverage falls with more networks.

## Stated future work
Heterogeneous effects; stochastic block models; non-binary exposures.

## Claims and support
Identification under latent homophily | proof sketch | Theorem 1
Latent adjustment reduces bias | simulation | figures

## Reader notes
[reader note] Only 10 simulation replications; coverage claims are imprecise. [reader note] Latent positions estimated with error act as an error-prone confounder proxy; residual bias is not quantified.
