---
paper_id: jrsssa-qnaf062
doi: 10.1093/jrsssa/qnaf062
title: Flexible Bayesian modelling of age-specific counts in many demographic subpopulations
authors: ["Gregor Zens"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/html/2401.08247v3
source_version: arXiv preprint v3
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["published-version changes"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How can age-specific count curves be modeled jointly for many small subpopulations?

## Setup and estimand
Negative binomial counts with log mean as a sum of smooth latent age factors times subpopulation loadings, with hierarchical shrinkage and covariates on loadings.

## Data
Demographic count data for many subpopulations (migration-type counts); public statistics.

## Methods
Bayesian latent factor model with shrinkage priors; MCMC; factor number chosen by shrinkage.

## Assumptions (as stated or clearly required)
- Factor rotation and sign fixed by constraints
- Counts modeled without exposure offsets in some specifications
- Correct latent structure

## Evaluation design
Simulation and out-of-sample comparisons; application.

## Key results (with numbers)
Better out-of-sample fit than simpler models; subpopulation heterogeneity in age profiles.

## Stated limitations
- Factor interpretation depends on identification constraints
- No exposure offset where population at risk unknown

## Stated future work
- Spatio-temporal extensions
- Forecasting

## Claims and support
Improved prediction: application | Recovery of curves: simulation

## Reader notes
[reader note] Covariate effects on loadings are interpretable only up to rotation unless constraints are justified; without an exposure offset, level differences mix size and rate.
