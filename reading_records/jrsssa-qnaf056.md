---
paper_id: jrsssa-qnaf056
doi: 10.1093/jrsssa/qnaf056
title: A Bayesian zero-inflated spatially varying coefficients model for overdispersed binomial data
authors: ["Chun-Che Wen", "others"]
journal: JRSS A
date: 2026-07
source_url: https://academic.oup.com/jrsssa/advance-article/doi/10.1093/jrsssa/qnaf056/8140071
source_version: publisher HTML (all rights reserved; text served)
read_method: web fetch returning a detailed summary of the full text (first 100k characters of the page summarized; later sections not summarized)
gaps_in_reading: ["simulation, results and discussion not summarized"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How do racial disparities in cardiometabolic risk factors during pregnancy vary across South Carolina counties and over 2020-2022?

## Setup and estimand
Count of five risk factors per pregnancy; zero-inflated beta-binomial with county random intercepts, slopes, race and race-by-time effects under an intrinsic MCAR prior; marginal mean as estimand.

## Data
South Carolina birth certificates linked to hospital records, 124,641 singleton births (restricted).

## Methods
Hybrid MCMC (Polya-Gamma Gibbs plus Metropolis-Hastings); WAIC; sum-to-zero constraint.

## Assumptions (as stated or clearly required)
- Latent at-risk class identified by parametric form
- Independent pregnancies (repeat pregnancies under 9 percent ignored)
- Linear time trends by county

## Evaluation design
Model comparison; simulation (not summarized); county maps.

## Key results (with numbers)
Zero-inflated beta-binomial fits better than beta-binomial (AIC 297,882 vs 297,990); higher burden along I-95 corridor; county-specific disparity trends.

## Stated limitations
- Linear time trend may miss plateaus
- Sparse county-quarter-race cells

## Stated future work
- Other outcomes

## Claims and support
Disparities vary by county and time: model and descriptive | ZIBB fits best: model comparison

## Reader notes
[reader note] Structural and sampling zeros are separated only by the parametric form; repeat pregnancies induce within-mother dependence.
