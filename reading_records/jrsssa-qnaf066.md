---
paper_id: jrsssa-qnaf066
doi: 10.1093/jrsssa/qnaf066
title: Using case description information to reduce sensitivity to bias for the attributable fraction among the exposed
authors: ["Kan Chen", "Jing Cheng", "M. Elizabeth Halloran", "Dylan S. Small"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/html/2209.00781
source_version: arXiv preprint (title and authors match the journal article), v5 Dec 2024
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["Appendix IV tables garbled"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can case subtype information make inference on the attributable fraction among the exposed less sensitive to unmeasured confounding?

## Setup and estimand
AF_e in matched case-referent designs; Rosenbaum Gamma and subtype-shift parameter Theta.

## Data
WHI Observational Study, 4,046 matched breast cancer cases and controls (restricted, WHI access).

## Methods
Subtype-specific sensitivity tests combined by Bonferroni, Fisher, truncated Fisher, Stouffer; design sensitivity.

## Assumptions (as stated or clearly required)
Nonnegative effects; matching balances observed covariates; Theta specified; favourable situation.

## Evaluation design
Theory, simulation (200 reps), application.

## Key results (with numbers)
Without subtypes AF_e >= 16.5 percent robust to Gamma 1.22; with subtypes Fisher to 1.30, Stouffer to 1.40 (Theta = 1). Combined design sensitivity equals the maximum subtype value.

## Stated limitations
Matched case-referent only; Theta must be chosen; binary outcomes; truncation level changes between simulation and case study.

## Stated future work
Matched cohort designs.

## Claims and support
Combined design sensitivity equals the maximum | proof sketch | Prop. 5
Subtypes reduce sensitivity | application | Sec. 5

## Reader notes
[reader note] Proposition 5 proof is brief and asymptotic. [reader note] Truncation level chosen differently in the case study, a researcher degree of freedom.
