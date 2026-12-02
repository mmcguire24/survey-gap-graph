---
paper_id: jrsssa-qnaf209
doi: 10.1093/jrsssa/qnaf209
title: Partial Identification of Mean Achievement in ILSA Studies with Multi-Stage Stratified Sample Design and Student Non-Participation
authors: ["Diego Cortes", "Jeff Dominitz", "Maximiliano Romero"]
journal: JRSS Series A
date: 2026-10
source_url: https://arxiv.org/pdf/2504.01209
source_version: arXiv preprint revised April 2025 (earlier title 'Partial identification in ILSA studies of educational achievement'); published JRSS A version may differ
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["published version not seen", "appendix proofs"]
record_version: 1
---

## Research question
What can be learned about mean achievement in international large-scale assessments when schools and students do not participate, under assumptions of varying strength?

## Setup and estimand
E[y], mean ICILS computer and information literacy score in each education system; participation z = school participation x student participation; two-stage stratified PPS design with weights.

## Data
ICILS 2018 public database, eighth grade; five plausible values averaged. Germany: 193 of 229 schools, 3,391 participating and 426 non-participating students. Access: public.

## Methods
Worst-case and quantile-trimming bounds (E[y|z=0] between alpha and 1-alpha quantiles of participants), within strata; within-school ignorability plus school-level trimming; school-level ignorability (point identification); monotonicity E[y|z=0] <= E[y] <= E[y|z=1]. Plug-in weighted estimators; replacement schools excluded.

## Assumptions (as stated or clearly required)
Quantile trimming; within-school and within-stratum ignorability (in some sets); monotone selection; sampling and measurement error set aside.

## Evaluation design
Application to ICILS 2018 across countries; Germany in detail.

## Key results (with numbers)
Alpha = 0.05: USA widest interval about 102 points (38 percent nonparticipation). Germany width about 80 (alpha 0.05), 62 (0.10), 32 (0.25); 46 with within-school ignorability; point estimate 517 vs official 518; monotonicity halves width.

## Stated limitations
No sampling inference; measurement error excluded; assumption choice normative; one country with stronger assumptions.

## Stated future work
Resampling inference for bounds; midpoint predictors and total margin of error for ILSA reporting.

## Claims and support
Trimming bounds are sharp | sketched | section 3
Partial identification gives more credible estimates than imputation-based adjustments | argument | conclusion

## Reader notes
[reader note] No inference for set estimates under the complex design. [reader note] Plausible values averaged rather than combined. [reader note] Bound sharpness asserted rather than proven. [reader note] Point benchmark includes replacement schools while bounds exclude them.
