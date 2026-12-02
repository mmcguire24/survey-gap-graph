---
paper_id: jrsssa-qnaf063
doi: 10.1093/jrsssa/qnaf063
title: Spatially selected and dependent random effects for small area estimation with application to rent burden
authors: ["Sho Kawano", "Paul A. Parker", "Zehang Richard Li"]
journal: JRSS A
date: 2026-07
source_url: https://par.nsf.gov/servlets/purl/10627728
source_version: publisher open-access article (CC BY-NC 4.0) via NSF PAR
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: []
read_date: 2026-12-01
record_version: 1
---

## Research question
Do spatially dependent spike-and-slab random effects improve county rent-burden estimates?

## Setup and estimand
y ~ N(theta, D); theta = X beta + delta*(v1 + v2) with ICAR v2; spatial logit model for selection probabilities.

## Data
ACS 2015-2019 5-year county median rent burden; 100 NC counties (simulation) and 588 South Atlantic counties (public).

## Methods
Gibbs sampler with Polya-Gamma augmentation; FH, DM, BYM nested as special cases.

## Assumptions (as stated or clearly required)
Known sampling variances; sum-to-zero constraints; conditional independence of selection given probabilities.

## Evaluation design
Empirical simulation (300 datasets) and application.

## Key results (with numbers)
MSE x1e-4: direct 11.1, FH 6.9, DM 6.8, SSD 5.4; 90 percent coverage SSD 0.894 vs FH 0.833, DM 0.789.

## Stated limitations
Two matrix inversions per iteration; 66 minutes for 588 counties.

## Stated future work
Faster samplers for large area counts.

## Claims and support
SSD improves MSE and coverage | simulation | Table 1
Competitors are special cases | derivation | Sec. 3

## Reader notes
[reader note] Coverage of DM and FH well below nominal; the source (shrinkage vs known-variance plug-in) is not separated.
