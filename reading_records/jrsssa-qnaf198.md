---
paper_id: jrsssa-qnaf198
doi: 10.1093/jrsssa/qnaf198
title: Investigating impacts of health policies using staggered difference-in-differences: the effects of adoption of an online consultation system on prescribing patterns of antibiotics
authors: ["Kate B. Ellis", "Ruth H. Keogh", "Geraldine M. Clarke", "Stephen O'Neill"]
journal: JRSS A
date: 2026-10
source_url: https://arxiv.org/pdf/2305.19878
source_version: arXiv preprint (title and authors match the journal article), v2 June 2023 (may predate revisions)
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: []
read_date: 2026-12-01
record_version: 1
---

## Research question
Did adopting an online consultation system change antibiotic prescribing in English general practice?

## Setup and estimand
Group-time ATTs aggregated to overall, by group and by time since adoption; items per 1,000 patients per month.

## Data
6,397 practices, 176 adopters (41 early, 135 late), 2018-2022; public NHS prescribing data.

## Methods
Callaway-Sant'Anna doubly robust staggered DiD with never-treated controls; TWFE and 2x2 comparisons; Rambachan-Roth and Bilinski-Hatfield sensitivity.

## Assumptions (as stated or clearly required)
Conditional parallel trends; no anticipation; overlap; controls may use other systems.

## Evaluation design
Observational quasi-experiment with sensitivity analyses.

## Key results (with numbers)
Overall ATT 1.7 [1.1, 2.4] (4.4 percent). Early 2.9, late 1.2. Rambachan-Roth breakdown M about 0.9-1.1; linear violations remove significance.

## Stated limitations
Residual confounding; contaminated controls; ITT; generalisability.

## Stated future work
Mechanisms; other systems; synthetic control.

## Claims and support
Adoption raises prescribing | estimate | Results
Effect grows with exposure | estimate | event study

## Reader notes
[reader note] Contaminated controls (other OC systems) bias toward zero by a computable factor if contamination share is known. [reader note] The 'effect grows' claim has no test of trend.
