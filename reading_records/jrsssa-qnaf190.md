---
paper_id: jrsssa-qnaf190
doi: 10.1093/jrsssa/qnaf190
title: Spatial disaggregation for relative risks, with an application to drug-related problems
authors: ["Peter Congdon"]
journal: JRSS A
date: 2026-07
source_url: https://academic.oup.com/jrsssa/advance-article/doi/10.1093/jrsssa/qnaf190/8343334
source_version: publisher HTML, CC BY
read_method: web fetch returning a detailed summary of the full text (two passes)
gaps_in_reading: ["supplement"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How can neighbourhood relative risks of drug-related problems be estimated when outcomes are observed only for larger regions?

## Setup and estimand
Region-level count likelihood with expected counts from age standardization; neighbourhood relative risks as latent spatial effects aggregated to regions; shared comorbidity index.

## Data
North East England regions and neighbourhoods (MSOAs); public health outcome counts; public aggregates.

## Methods
Bayesian cross-scale disaggregation with spatial random effects; cross-validation by withholding region data.

## Assumptions (as stated or clearly required)
- Neighbourhood risks share spatial structure
- Region totals equal sums of neighbourhood expected counts times risks
- Identifying constraints on spatial effects

## Evaluation design
Cross-validation of predicted counts; coverage of intervals.

## Key results (with numbers)
Predicted neighbourhood counts covered by intervals about 92 percent of the time against 95 percent nominal; covariate (crime) effects vary across specifications.

## Stated limitations
- Neighbourhood risks informed largely by prior structure
- Covariate effects sensitive to spatial model

## Stated future work
- Other outcomes and geographies

## Claims and support
Disaggregation recovers neighbourhood risks: cross-validation | Covariate associations: application

## Reader notes
[reader note] Only weighted sums of neighbourhood risks enter the likelihood; within-region variation is identified by the prior. Spatial confounding may explain covariate sign changes.
