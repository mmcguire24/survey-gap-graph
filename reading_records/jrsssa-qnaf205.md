---
paper_id: jrsssa-qnaf205
doi: 10.1093/jrsssa/qnaf205
title: A network approach to detect Value Added Tax fraud
authors: ["Angelos Alexopoulos", "Petros Dellaportas", "others"]
journal: JRSS A
date: 2026-10
source_url: https://discovery.ucl.ac.uk/10220013/1/Dellaportas_qnaf205.pdf
source_version: published version, institutional repository
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplement"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can transaction-network features detect VAT fraud among firms?

## Setup and estimand
Firms as nodes in a VAT transaction network; fraud labels from tax audits; risk-adjusted network embeddings and anomaly scores ranking firms.

## Data
Bulgarian VAT transaction universe with audit outcomes; confidential administrative data.

## Methods
Network features (risk-corrected Laplacian embeddings), unsupervised anomaly detection, evaluation against audited cases.

## Assumptions (as stated or clearly required)
- Audited labels represent fraud in the population
- Audit outcomes are accurate

## Evaluation design
Detection share among audited fraud cases; precision of top-ranked firms.

## Key results (with numbers)
Method detects around half of fraud cases among audited labels at the chosen threshold.

## Stated limitations
- Audits selected by existing risk rules (selection bias)
- Audit quality unknown

## Stated future work
- Dynamic networks
- Combining with supervised models

## Claims and support
Detects about 50 percent of fraud: application on audited labels

## Reader notes
[reader note] Recall and precision computed on risk-selected audits are not population recall or precision.
