---
paper_id: jrsssa-qnaf177
doi: 10.1093/jrsssa/qnaf177
title: Bayesian evidence synthesis for modelling SARS-CoV-2 transmission
authors: ["Anastasios Apsemidis", "Nikolaos Demiris"]
journal: JRSS A
date: 2026-07
source_url: https://academic.oup.com/jrsssa/advance-article/doi/10.1093/jrsssa/qnaf177/8315139
source_version: publisher HTML, CC BY
read_method: web fetch returning a detailed summary of the full text (first 100k characters of the page summarized; later sections not summarized)
gaps_in_reading: ["Section 5 onward and discussion not summarized"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How can deaths and other public sources be combined to estimate unobserved infections, Rt and intervention effects when cases undercount infections?

## Setup and estimand
Discrete-time stochastic SEIR/SEIRS with vaccination; deaths negative binomial with mean IFR times convolved infections; case data cut from the main likelihood and used in a second stage for reporting rate.

## Data
Greece, UK and USA public data (deaths, vaccines, testing, demography), 2020-2021.

## Methods
HMC in Stan; model comparison by AIC, BIC, DIC, WAIC and marginal likelihoods.

## Assumptions (as stated or clearly required)
- IFR prior strongly informative (SD 1e-4)
- Fixed latent and infectious periods
- Cut feedback for case data

## Evaluation design
Fit to deaths; external check against one UK seroprevalence estimate.

## Key results (with numbers)
Reporting proportion rises from about 1/4 to 3/4; model selection criteria disagree; one reported active-infection count is inconsistent with the reported proportion.

## Stated limitations
- Two-stage regression ignores uncertainty
- Mobility predictors weak

## Stated future work
- Real-time use
- Better covariates

## Claims and support
Fits deaths: visual | Agrees with REACT-2: one external point

## Reader notes
[reader note] Deaths identify only IFR times infections; with a near point-mass IFR prior derived from the same data, infection scale is set by the prior.
