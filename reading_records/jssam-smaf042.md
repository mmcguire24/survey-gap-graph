---
paper_id: jssam-smaf042
doi: 10.1093/jssam/smaf042
title: On Admissibility in Bipartite Incidence Graph Sampling
authors: ["Pedro Garcia-Segador", "Li-Chun Zhang"]
journal: JSSAM
date: 2026-09
source_url: https://arxiv.org/html/2409.07970v3
source_version: arXiv v3 (16 Sep 2024); published JSSAM version may differ
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["published version not seen"]
record_version: 1
---

## Research question
Which estimators of a population total are admissible in bipartite incidence graph sampling (BIGS), where study units can be reached through several sampling units?

## Setup and estimand
Total over study units; initial sample of sampling units with inclusion probabilities; study sample via incidence edges; graph knowledge vs ancestry knowledge.

## Data
No data; theory with small examples.

## Methods
Classes: unbiased (D), plus zero-invariant (D*), plus analytic (D**). Incidence weighting estimators (HT, HT-type, HH-type/multiplicity). Zero-invariant Rao-Blackwellization (ZRB).

## Assumptions (as stated or clearly required)
Coverage (every study unit has positive inclusion probability); zero-invariance; analyticity; known graph or ancestry sets.

## Evaluation design
Theorems and worked examples; no simulation.

## Key results (with numbers)
Theorem 1: under graph knowledge, sufficiency, admissibility in D* and being a ZRB of some estimator are equivalent; ZRB of any unbiased IWE is admissible. Theorem 2: under ancestry knowledge, sample-space-spanned unbiased estimators are admissible in D**; constant-weight IWEs admissible. Full-rank designs: every estimator in D** admissible (SRS not full rank). HT-type with non-constant weights under ancestry knowledge: admissibility unknown. Thompson's modified HTE for adaptive cluster sampling is not sufficient; its ZRB is admissible.

## Stated limitations
Results rely on zero-invariance, analyticity and coverage; full-rank condition restrictive; admissibility outside the identified subspaces open.

## Stated future work
Delineate admissibility in D** further.

## Claims and support
ZRB yields admissible estimators under graph knowledge | Theorem 1 | section 3
Constant-weight IWEs admissible under ancestry knowledge | Corollary 2 | section 4
Analyticity is a mild restriction | argument | discussion

## Reader notes
[reader note] The open cell (HT-type, ancestry knowledge) is a precise, closable question. [reader note] No variance comparison of the admissible estimators in realistic network or indirect sampling settings.
