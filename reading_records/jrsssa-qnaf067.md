---
paper_id: jrsssa-qnaf067
doi: 10.1093/jrsssa/qnaf067
title: Design sensitivity and its implications for weighted observational studies
authors: ["Melody Huang", "Dan Soriano", "Samuel D. Pimentel"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/html/2307.00093
source_version: arXiv preprint (title and authors match the journal article), manuscript dated 2024-07-19
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["appendix after Theorem 4.2 proof"]
read_date: 2026-12-01
record_version: 1
---

## Research question
How do trimming and augmentation of weighted ATT estimators affect robustness to unmeasured confounding?

## Setup and estimand
Design sensitivity: the sensitivity-parameter threshold where power of a sensitivity analysis goes from 1 to 0; marginal sensitivity model (Lambda) and variance-based model (R-squared).

## Data
FARC peace-deal reanalysis, 1,123 municipalities (Hazlett-Parente data).

## Methods
Asymptotic theory for weighted estimators; closed form under VBM; estimating equation under MSM; planning-sample selection.

## Assumptions (as stated or clearly required)
Ignorability given X; overlap; correct weights asymptotically; favourable situation; regularity conditions.

## Evaluation design
Theory, simulation, application.

## Key results (with numbers)
VBM closed form R2* = a2/(1+a2). Trimming 3 units raised R2* from 0.01 to 0.11. Planning sample: power at Lambda = 5 is 0.10 IPW, 0.86 augmented.

## Stated limitations
MSM not sharp; VBM sharpness unproven; asymptotic only; trimming changes estimand.

## Stated future work
Other sensitivity models; ATE and quantile effects; Bahadur efficiency.

## Claims and support
Closed-form VBM design sensitivity | proof | Thm 3.3
Augmentation conditions | proof | Thm 4.1
MSM augmentation gains | simulation | Sec. 4

## Reader notes
[reader note] No closed-form MSM design sensitivity and no augmentation criterion under MSM. [reader note] Survey-weighted estimators are a natural extension not covered.
