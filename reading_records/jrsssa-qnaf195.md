---
paper_id: jrsssa-qnaf195
doi: 10.1093/jrsssa/qnaf195
title: Measuring a country's digital industrial structure: commercial websites and weakly supervised classification
authors: ["Giulia Occhini", "others"]
journal: JRSS A
date: 2026-10
source_url: https://academic.oup.com/jrsssa/advance-article/doi/10.1093/jrsssa/qnaf195/8490488
source_version: publisher HTML, open access
read_method: web fetch returning a detailed summary of the full text (two passes)
gaps_in_reading: ["supplement"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can commercial website text classify firms into digital industries better than official SIC codes?

## Setup and estimand
Weak supervision with seed words and labelling functions on website text; classifier assigns firms to digital sectors; counts aggregated by sector and region.

## Data
UK firm websites linked to company registers (only firms with websites); validation sample hand-labelled (about 1 percent); public web data, register links partly restricted.

## Methods
Weakly supervised text classification tuned on a small validation sample; comparison with SIC counts; Greater London case study.

## Assumptions (as stated or clearly required)
- Firms with websites represent the economy
- Classifier errors do not bias aggregates
- Validation sample representative

## Evaluation design
Precision, recall and F1 on hand-labelled sample; comparisons with SIC.

## Key results (with numbers)
Classifier identifies digital activity missing from SIC codes; F1 moderate; regional patterns reported.

## Stated limitations
- Coverage limited to firms with websites
- Small validation sample used for tuning and evaluation

## Stated future work
- Longitudinal updating
- Other countries

## Claims and support
Better industry measurement than SIC: application | Classifier accuracy: validation sample

## Reader notes
[reader note] Aggregate counts from a classifier inherit misclassification bias unless corrected with the confusion matrix; tuning and evaluating on the same small sample overstates accuracy.
