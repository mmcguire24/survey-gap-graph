---
paper_id: jrsssa-qnaf122
doi: 10.1093/jrsssa/qnaf122
title: Bayesian safe policy learning with chance constrained optimization
authors: ["Zeyang Jia", "Eli Ben-Michael", "Kosuke Imai"]
journal: JRSS A
date: 2026-07
source_url: https://imai.fas.harvard.edu/research/files/BayesSafe.pdf
source_version: author copy of published article
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["appendix proofs"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How can a new treatment policy be learned that is unlikely to do worse than a baseline policy for any subgroup?

## Setup and estimand
Baseline policy; conditional average treatment effects; average conditional risk (ACRisk) of harm; posterior chance constraint that ACRisk exceeds a tolerance with probability at most epsilon; solved as a linear program over posterior draws.

## Data
Application to a policy allocation dataset from a historical security assessment; simulation data.

## Methods
Bayesian CATE model (BART-type), posterior draws, chance-constrained linear program; Monte Carlo approximation with M draws.

## Assumptions (as stated or clearly required)
- Unconfoundedness and overlap
- Prior extrapolation where overlap fails
- Posterior well calibrated

## Evaluation design
Simulations comparing with unconstrained policies; application.

## Key results (with numbers)
Constrained policies avoid harm in subgroups at small cost in average value; error from finite posterior draws described as O(1/M).

## Stated limitations
- No frequentist guarantee of the posterior constraint
- Extrapolation under weak overlap relies on prior

## Stated future work
- Frequentist calibration
- Sequential settings

## Claims and support
Policy satisfies safety constraint: construction under the model | Monte Carlo error O(1/M): asserted

## Reader notes
[reader note] An empirical average of M draws has error of order 1/sqrt(M) by Hoeffding, not 1/M; the constraint can be violated at that rate.
