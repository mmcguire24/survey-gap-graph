---
paper_id: poq-nfag032
doi: 10.1093/poq/nfag032
title: Enhancing Participation in Web Tracking Studies Through Monetary Incentives: Experimental Evidence from an Academic Data Collection Infrastructure
authors: ["(GESIS team; names not captured)"]
journal: POQ
date: 2026-06-23
source_url: https://academic.oup.com/poq/advance-article/doi/10.1093/poq/nfag032/8714307
source_version: publisher advance article HTML, CC BY
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["supplementary material (incl. cost section A10)", "reference list", "author names"]
record_version: 1
---

## Research question
How do unconditional and conditional incentives, and their amounts, affect consent, installation and sustained participation in web tracking, and do effects differ between probability-based (ALLBUS) and Meta-ad recruitment?

## Setup and estimand
Stage-wise effects of incentive arms on consent (all invitees), installation (consenters) and tracked days (installers).

## Data
Preregistered 2x4 factorial in the GESIS Panel.dbd; N = 1,862 first-time invitees (Meta 1,294; ALLBUS 568). Wave 1 July-Aug 2023 (Meta only); wave 2 Oct-Nov 2023 (both). Desktop WebTrack plug-in, 60-day window. Replication data Harvard Dataverse doi 10.7910/DVN/FLKFF1; OSF preregistration. Access: public (to confirm).

## Methods
Arms: EUR 5 unconditional (yes/no) x conditional none / 10 / 25 / 40 (paid if tracked at least 30 of 60 days), randomized within recruitment source. Logistic regression for consent and installation, negative binomial for tracked days; covariates; wave fixed effects; no weights; predicted probabilities with 83.4 percent intervals.

## Assumptions (as stated or clearly required)
Random assignment within source; recruitment source not randomized; analysis among installers treats installation as given.

## Evaluation design
Factorial experiment; secondary comparison across recruitment sources.

## Key results (with numbers)
Unconditional EUR 5: consent 48.0 to 56.7 percent, no installation effect. Pooled conditional: installation 41.8 to 54.2 percent among consenters, driven by EUR 40 (62.4); 10 and 25 not significant. Any conditional raised tracked days (27.7 to 35.6). Meta vs ALLBUS consent 55.3 vs 45.2 (p = 0.001); installation and days did not differ. Overall 52.0 consented, 50.6 of consenters installed, 26.3 of invitees installed.

## Stated limitations
Academic infrastructure; 60-day window; desktop only; no nonmonetary incentives; recruitment comparison not causal; high-trust context.

## Stated future work
Commercial settings, longer windows, mobile and data-donation tracking, population benchmarks, digital literacy interactions.

## Claims and support
Unconditional incentives raise consent | experiment | results
Conditional incentives raise installation and sustained participation | experiment (driven by EUR 40 for installation) | results
Incentives work similarly across recruitment sources | null interaction tests | discussion
EUR 10 conditional gives the best return | supplement A10 (not seen) | discussion

## Reader notes
[reader note] Dispersion ratio 0.620 reported as overdispersion; below 1 indicates underdispersion. [reader note] Tracked days analyzed among installers, a post-treatment selection; the 30-day payout threshold mechanically links incentive and outcome. [reader note] Recruitment source confounded with wave. [reader note] Similar effects across sources asserted from null interactions with unreported power.
