---
paper_id: jrsssa-qnaf139
doi: 10.1093/jrsssa/qnaf139
title: Latent class multi-state quantile regression with a cure fraction
authors: ["Rosario Barone", "Alessio Farcomeni"]
journal: JRSS A
date: 2026-07
source_url: https://academic.oup.com/jrsssa/advance-article/doi/10.1093/jrsssa/qnaf139/8253917
source_version: publisher HTML, CC BY
read_method: web fetch returning a detailed summary of the full text (first 100k characters of the page summarized; later sections not summarized); second pass covered part of the simulation
gaps_in_reading: ["jail application results and discussion not summarized"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How can transitions between jail states with a cured (never-returning) fraction be modeled by quantiles with latent heterogeneity?

## Setup and estimand
Multi-state model where each transition has a cure probability (probit) and asymmetric-Laplace quantile regression for latency; discrete latent classes with unknown number.

## Data
US jail booking records 2020-2023 (administrative, access restricted).

## Methods
Bayesian estimation with data augmentation; batched updates for large data; overfitted mixture for number of classes.

## Assumptions (as stated or clearly required)
- Cure and latency separable with available follow-up
- ALD working likelihood gives valid quantile posteriors
- Label switching handled

## Evaluation design
Simulations of parameter and class recovery; jail application.

## Key results (with numbers)
Parameters and classes recovered in simulation; distinct latent recidivism profiles in application.

## Stated limitations
- Finite follow-up limits cure identification
- ALD posterior intervals need adjustment

## Stated future work
- Time-varying covariates

## Claims and support
Model recovers parameters: simulation | Latent classes in jail data: application

## Reader notes
[reader note] With administrative censoring, cure fraction and long-latency quantiles are not separately identified beyond the follow-up window.
