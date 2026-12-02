---
paper_id: jrsssa-qnaf164
doi: 10.1093/jrsssa/qnaf164
title: Hierarchical latent class models for mortality surveillance using partially verified labels
authors: ["Yu Zhu", "Zehang Richard Li"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/html/2410.09274
source_version: arXiv preprint (title and authors match the journal article) (arXiv title: '...Partially Verified Verbal Autopsies'), v3 Jun 2025
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: []
read_date: 2026-12-01
record_version: 1
---

## Research question
How to estimate COVID-19 cause-specific mortality fractions by stratum when only a non-random subset of deaths is verified?

## Setup and estimand
Stratum CSMF p(Y | D) with nested latent class model for symptoms X given Y.

## Data
Brazil flu-syndrome surveillance 2021, 411,491 deaths (restricted, Ministry of Health).

## Methods
Bayesian hierarchical latent class model; structured priors (RW1); Gibbs with Polya-Gamma augmentation.

## Assumptions (as stated or clearly required)
Verification ignorable given symptoms and strata (MAR); shared symptom profiles across strata.

## Evaluation design
Simulation (50 datasets) and semi-synthetic resampling.

## Key results (with numbers)
Structured models reduce bias relative to unstratified; gains largest with small strata and high unverified share (CRPS).

## Stated limitations
Test availability not MAR; independent lambda priors; only COVID vs other.

## Stated future work
MNAR symptoms; structured priors on lambda; causal structure among indicators.

## Claims and support
Ignoring verification inflates error | simulation | Sec. 4
Structured priors improve small strata | simulation | Sec. 4

## Reader notes
[reader note] The verification mechanism is the central threat and is assumed MAR; the paper itself says testing is not MAR.
