---
paper_id: jssam-smaf051
doi: 10.1093/jssam/smaf051
title: Estimating the Number of Street Vendors in New York City: Ratio Estimation with Point Process Data
authors: ["Jonathan Auerbach"]
journal: JSSAM
date: 2026-09
source_url: https://arxiv.org/pdf/2406.00527v6
source_version: arXiv v6 (20 Nov 2025); published JSSAM version may differ
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["published version not seen"]
record_version: 1
---

## Research question
How many street vendors, licensed and unlicensed, operate in New York City?

## Setup and estimand
Total number of vendors by type and area, using legally capped license and permit counts as known totals.

## Data
Street Vendor Project relief survey 2021: 2,060 responses; analytic 1,400 food vendors (349 permitted) and 505 non-veteran merchandise vendors (308 licensed). Known caps: 5,100 food permits, 853 merchandise licenses. ACS 2017-2021 PUMS and OATH citation data (public) for comparison and sensitivity. Survey microdata not stated as available.

## Methods
Ratio estimator: unlicensed count = known licensed count x (unlicensed respondents / licensed respondents) by area. Justification: vendors as an inhomogeneous Poisson process with response probability uncorrelated with intensity; Poisson-binomial MLE; delta-method standard errors; overdispersion (Yule/negative binomial) inflation bound; sensitivity weights from OATH citations and PUMS.

## Assumptions (as stated or clearly required)
Response probability does not differ between licensed and unlicensed vendors within an area (representativeness); Poisson counts; overdispersion bounded by an unverified 10x factor; negligible unlicensed veterans.

## Evaluation design
Application, sensitivity scenarios, one site validation (Bronx).

## Key results (with numbers)
About 23,000 vendors (20,500 food, 2,300-2,400 merchandise); sensitivity range 21,000-32,200. ACS estimates 4,634 vendors (SE 488), missing at least about three-quarters. Bronx validation 166 +/- 54 vs 188 counted.

## Stated limitations
ACS and survey measure different concepts; enforcement-based weights imperfect; overdispersion bound unverified.

## Stated future work
Other point-process models; applications such as beach or park-entrance sampling.

## Claims and support
Ratio estimator is the MLE under the point-process model | derivation | section 3
ACS misses most street vendors | comparison with assumed comparable definitions | section 6

## Reader notes
[reader note] The key assumption (equal response of licensed and unlicensed vendors) is untestable from the survey alone and drives the estimate. [reader note] Merchandise total and upper bound reported inconsistently (2,300 vs 2,400; 32,000 vs 32,200).
