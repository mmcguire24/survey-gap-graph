---
paper_id: jrsssa-qnaf130
doi: 10.1093/jrsssa/qnaf130
title: Bayesian analysis of diffusion-driven multi-type epidemic models with application to COVID-19
authors: ["Lampros Bouranis", "others"]
journal: JRSS A
date: 2026-07
source_url: https://academic.oup.com/jrsssa/advance-article/doi/10.1093/jrsssa/qnaf130/8241212
source_version: publisher HTML (all rights reserved; text served)
read_method: web fetch returning a detailed summary of the full text (first 100k characters of the page summarized; later sections not summarized)
gaps_in_reading: ["discussion and supplement not summarized"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can age-specific transmission dynamics and true infections be inferred from age-stratified deaths alone?

## Setup and estimand
Age-stratified SEIR with Erlang stages; transmission matrix = contact matrix times log-Brownian transmissibility (single or multiple diffusions); deaths from infections via delay distribution and IFR.

## Data
Greece and Austria (Sep 2020-Mar 2021), England for validation; contact matrices from Prem et al.; IFR from REACT-2; public data.

## Methods
Euler-Maruyama discretisation of latent diffusion, ODE solver, HMC in Stan with data augmentation.

## Assumptions (as stated or clearly required)
- IFR fixed from external study
- Contact matrices transferable
- Weekly constant transmissibility

## Evaluation design
Posterior predictive checks; comparison with REACT-2 infections for England.

## Key results (with numbers)
Age-specific transmission trajectories recovered; volatility poorly identified; runs take 18-21 hours.

## Stated limitations
- Volatility poorly identified
- Biological vs social components confounded

## Stated future work
- Higher-order ODE solvers
- Contact survey data

## Claims and support
Model recovers transmission dynamics: application | Validated against REACT-2: one benchmark

## Reader notes
[reader note] With deaths only, contact-matrix scaling and transmissibility enter as a product; IFR uncertainty is not propagated.
