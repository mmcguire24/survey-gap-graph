---
paper_id: jssam-smag039
doi: 10.1093/jssam/smag039
title: Spatially Balanced Sampling in Real Time
authors: ["(names not captured)"]
journal: JSSAM
date: 2026-10-08
source_url: https://academic.oup.com/jssam/advance-article/doi/10.1093/jssam/smag039/8885676
source_version: publisher advance article HTML, CC BY-NC
read_method: web fetch returning a detailed summary of the visible full text (page truncated in Section 5)
read_date: 2026-12-01
gaps_in_reading: ["rest of Table 1", "Figure 3 efficiencies", "Section 6", "data and code availability", "references"]
record_version: 1
---

## Research question
Can a sampling design achieve spatial balance and controlled sample size when units arrive in a stream and the population is not known in advance?

## Setup and estimand
Finite-population total or mean under a real-time adaptation of spatially correlated Poisson sampling (RTSCPS).

## Data
Simulated populations on the unit square (uniform 1,000; Thomas cluster; thinned sine field 6,000; mixed 400); 10,000 replications. No real data in visible text.

## Methods
Correlated Poisson updates of inclusion probabilities; backward-looking weight requests from earlier units whose estimated neighborhoods contain the new unit; neighborhood radius from a binomial model of future units with parameter lambda; online estimate of N from arrival times or covered area; ratio estimator Y_HT x N / N-hat; nearest-neighbor and coherent-subset variance estimators.

## Assumptions (as stated or clearly required)
Future units independent with a known or empirical location law; uniform arrival times for N-hat; smooth inclusion probabilities; initial N-hat quality.

## Evaluation design
Simulation vs Poisson sampling and oracle SCPS.

## Key results (with numbers)
Uniform population, sample-size variance: Poisson 67.5 / 47.9 / 37.5 vs RTSCPS (lambda 0.5) 3.05 / 2.49 / 2.10 and (lambda 0.95) 0.55 / 0.64 / 0.70 for q = 0.7 / 1.0 / 1.3. Clustered population: RTSCPS variance about 0.5 vs Poisson 47-67. Means close to targets.

## Stated limitations
Trade-off between sample-size stability and spatial balance as lambda grows; reliance on modeled future units.

## Stated future work
Not visible.

## Claims and support
Method greatly improves spatial balance | simulation | abstract
Ratio estimator variance from sample size is asymptotically negligible | stated | section 4
Low-variance estimators | simulation (not visible) | abstract

## Reader notes
[reader note] No visible proof that realized first-order inclusion probabilities equal targets when N is estimated online. [reader note] No variance derivation for the design; claim that HT variance overestimates is not proven in visible text. [reader note] Balance gains rest on simulation.
