---
paper_id: poq-nfag013
doi: 10.1093/poq/nfag013
title: Scaling Open-Ended Survey Responses Using LLM-Paired Comparisons
authors: ["Matthew R. DiGiuseppe", "Michael E. Flynn"]
journal: POQ
date: 2026-09
source_url: https://academic.oup.com/poq/article/90/3/630/8551356
source_version: publisher HTML, Vol 90(3) Fall 2026, CC BY
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["supplementary material", "prior specification details"]
record_version: 1
---

## Research question
Can LLM pairwise comparisons scaled with a Bradley-Terry model turn open-ended answers into a continuous latent measure better than direct LLM ratings?

## Setup and estimand
Latent knowledge score per respondent from pairwise LLM judgments; associations of the score with policy attitudes.

## Data
1,400 open-ended answers on interest-rate knowledge from a Prolific quota sample; about 28,000 comparisons (20 random partners each); six LLMs. Replication Harvard Dataverse doi 10.7910/DVN/AXQSZB. Access: public.

## Methods
Zero-shot pairwise judgments (tie allowed, then broken at random); Bayesian Bradley-Terry as a multi-membership logit in brms with respondent intercepts; posterior draws used downstream; comparison with zero-shot numeric ratings; human benchmark on 300 pairs.

## Assumptions (as stated or clearly required)
Transitivity, independent comparisons, one latent dimension; LLM judgments stable over time; position effects negligible.

## Evaluation design
Cross-model agreement, human F1 benchmark (about 15 people), closed-ended correlates, downstream regression.

## Key results (with numbers)
Transitivity 95.95-99.06 percent; ties 0.8-6.2 percent. Cross-model correlations: Bradley-Terry 0.876-0.949 vs ratings 0.724-0.914. Large-model F1 vs humans above 0.8. BT downstream coefficients about 75 percent of rating coefficients, wider intervals.

## Stated limitations
One domain; concepts must be easy to infer; LLM knowledge may drift; LLM-assisted respondents.

## Stated future work
Adaptive pairing to cut comparisons; multidimensional scoring; question-wording pilots.

## Claims and support
Paired comparisons outperform numerical ratings | cross-model agreement and downstream coefficients | abstract
Bias washes out across comparisons | theory argument | section 3
MLE fails under sparse designs | argument, no comparison | section 3

## Reader notes
[reader note] 'Outperforms' rests on consistency across models, not accuracy against ground truth. [reader note] Human benchmark drawn from LLM top 20, so it cannot test discrimination across the range. [reader note] Smaller downstream coefficients are what extra measurement error would produce; not diagnosed. [reader note] Random tie-breaking adds noise not modeled.
