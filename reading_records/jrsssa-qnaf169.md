---
paper_id: jrsssa-qnaf169
doi: 10.1093/jrsssa/qnaf169
title: Multilevel network meta-regression for general likelihoods: synthesis of individual and aggregate data
authors: ["David M Phillippo", "others"]
journal: JRSS A
date: 2026-07
source_url: https://eprints.whiterose.ac.uk/id/eprint/232209/8/qnaf169.pdf
source_version: published version, institutional repository
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplement"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How can individual- and aggregate-level trial data be synthesized with general likelihoods (including survival) to obtain population-adjusted treatment effects?

## Setup and estimand
Individual likelihood integrated over each aggregate study's covariate distribution, built from marginal summaries plus assumed correlations via a copula; quasi-Monte Carlo integration; M-spline survival models.

## Data
Multiple myeloma trials (individual data for some, aggregate for others); trial data access restricted.

## Methods
ML-NMR with Bayesian estimation; quasi-Monte Carlo (Sobol) integration points.

## Assumptions (as stated or clearly required)
- Shared effect modification across treatments
- Conditional constancy of relative effects
- Covariate joint distribution in aggregate studies known from marginals plus assumed correlations

## Evaluation design
Simulation comparing with full IPD analysis; application.

## Key results (with numbers)
Population-adjusted estimates close to full-IPD results in simulation with modest precision loss.

## Stated limitations
- Assumed covariate correlations
- Effect-modifier assumptions untestable with aggregate data

## Stated future work
- Sensitivity analysis tools
- More outcome types

## Claims and support
ML-NMR approximates IPD analysis: simulation | Valid population adjustment: argument

## Reader notes
[reader note] Results depend on assumed correlations in aggregate studies; bounds over admissible correlation matrices would show how much.
