---
paper_id: jrsssa-qnaf185
doi: 10.1093/jrsssa/qnaf185
title: A multilevel model with heterogeneous variances for snap timing in the National Football League
authors: ["Quang Nguyen", "Ronald Yurko"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2502.16313
source_version: arXiv preprint (2025); published version may differ
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["published-version changes"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can quarterback control of snap timing variability be measured and does it relate to defensive disruption?

## Setup and estimand
Frames from motion start to snap modeled as Gamma with log-mean random effects (QB, motion player, defense) and log-shape QB random effects; QB shape effect as variability measure.

## Data
NFL Big Data Bowl 2025 tracking data, weeks 1-9 of 2022, 2,198 plays; public competition data.

## Methods
brms/Stan; motion types from Gaussian mixture clustering; leaderboard of QB shape effects; correlation with havoc rate.

## Assumptions (as stated or clearly required)
- Higher shape means higher variability (as stated)
- Motion clusters and start frames known
- Correlation reflects QB skill

## Evaluation design
Convergence diagnostics only; no predictive checks.

## Key results (with numbers)
QB shape SD 0.297; leaderboard led by Mahomes; moderate correlation of shape effect with havoc rate.

## Stated limitations
- Heuristic motion start
- Selection to passing plays with motion
- Confounding by coaches and centers

## Stated future work
- Better motion detection
- Functional clustering

## Claims and support
QB variability distinct from mean: weak correlations | Variability helps offense: correlation

## Reader notes
[reader note] For a Gamma at fixed mean, variance = mu^2/alpha, so larger shape means less variability; the sign of the interpretation needs checking.
