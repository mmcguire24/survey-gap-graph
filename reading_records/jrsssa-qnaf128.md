---
paper_id: jrsssa-qnaf128
doi: 10.1093/jrsssa/qnaf128
title: Robust inference for geographic regression discontinuity designs: assessing the impact of police precincts
authors: ["Emmett B. Kendall", "Brenden Beck", "Joseph Antonelli"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2106.16124
source_version: arXiv preprint (title and authors match the journal article), v7 June 2025
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: []
read_date: 2026-12-01
record_version: 1
---

## Research question
Do NYC police precincts causally affect arrest rates, and how to test validly when GeoRDD assumptions fail?

## Setup and estimand
Local effect theta = integral of intensity difference within distance delta of a precinct boundary; H0: theta = 0.

## Data
NYPD arrests and complaints 2010-2018; 2015 Street Tree Census negative control (public, NYC Open Data).

## Methods
Test statistic |Y(R1) - Y(R0)|; null distribution from matched 'null streets' inside precincts; global max test over 144 borders.

## Assumptions (as stated or clearly required)
Equal expected counts on each side under the null (or matched violations on null streets); consistency.

## Evaluation design
Simulation (1,000 per scenario), negative control, application.

## Key results (with numbers)
Naive test rejects 60-80 percent of negative-control borders; corrected about 0.05. Corrected size 0.043-0.078; power 0.92-0.98.

## Stated limitations
Corrects size, not estimates; relies on null-street matches; sharp designs only.

## Stated future work
Fewer assumptions for effect estimation; other RD settings with placebo cutoffs.

## Claims and support
Naive GeoRDD test invalid | simulation and negative control | Sec. 5
Resampling test controls type I error | derivation and simulation | App. A

## Reader notes
[reader note] Validity is derived, not proven as a theorem; the bias-variance trade-off in the number of null streets is approximate. [reader note] Placebo-boundary calibration is a general recipe for spatial survey designs.
