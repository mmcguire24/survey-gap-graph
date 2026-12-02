---
paper_id: jrsssa-qnaf114
doi: 10.1093/jrsssa/qnaf114
title: Who increases emergency department use? New insights from the Oregon Health Insurance Experiment
authors: ["Augustine Denteh", "Helge Liebert"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2201.07072v3
source_version: arXiv working paper v3 (2022); published version may differ
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["published-version changes"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Which individuals increase emergency department use when given Medicaid, and can targeting rules be learned?

## Setup and estimand
Lottery as instrument for Medicaid; individualized LATE / CATE of insurance on ED visits; policy rules for prioritization.

## Data
Oregon Health Insurance Experiment administrative ED data; public-use files available via NBER.

## Methods
Instrumental (generalized random) forests with honest splitting; best linear projection; policy learning.

## Assumptions (as stated or clearly required)
- Lottery randomization
- Exclusion restriction and monotonicity
- Honesty conditions for forests

## Evaluation design
Distribution of individualized effects; share significantly positive; subgroup and policy-value comparisons.

## Key results (with numbers)
Average effect positive; about 14 percent of individualized effects significantly positive at the chosen level; prior ED users and certain groups drive increases.

## Stated limitations
- Many individualized tests without multiplicity correction
- Policy values estimated in-sample

## Stated future work
- External validation
- Cost-effectiveness of targeting

## Claims and support
Heterogeneity exists: application with forest tests | Identified subgroups drive increases: application

## Reader notes
[reader note] Under homogeneous effects, a share of pointwise tests near the nominal level would be 'significant' by chance; dependence among forest estimates makes this share hard to judge without a calibration test.
