---
paper_id: poq-nfag036
doi: 10.1093/poq/nfag036
title: Polling Across Borders: The Promise and Pitfalls of Convenience Samples in a Cross-National Context
authors: ["Christenson", "Flores-Macias", "Kreps", "Kriner"]
journal: POQ
date: 2026-06-10
source_url: https://academic.oup.com/poq/article/90/4/1343/8705245
source_version: publisher HTML, Vol 90(4) Winter 2026; full text served, marked all rights reserved (not CC)
read_method: web fetch returning a detailed summary of the full text (figures read from captions; reference list truncated)
read_date: 2026-12-01
gaps_in_reading: ["figures as images", "supplementary material A-F", "full reference list"]
record_version: 1
---

## Research question
Do two opt-in online platforms (Morning Consult and Lucid/Cint) give comparable sample composition, political measures and survey-experiment treatment effects across six countries?

## Setup and estimand
Six countries (Brazil, India, Japan, Nigeria, Philippines, US). Estimands: composition vs population benchmarks; attention-check pass rates and share of high-frequency takers; vote shares vs last election; ATE of a corruption allegation on support for a hypothetical mayor (4-point scale); HTE by gender and college; trust measures (0-10).

## Data
About 1,000-1,126 per country per platform; about 2,000-2,108 in the US. Fielded early 2025 in local languages. Brazil benchmark: probability sample from Weitz-Shapiro and Winters (2017), N about 2,002. Replication data on Harvard Dataverse (doi 10.7910/DVN/IRIEZZ), access terms not stated. Access level: public (to confirm).

## Methods
Identical instruments and two screeners (arithmetic item, fake media source). Difference in means within country; cross-platform differences tested within country; weighted and unweighted. Morning Consult supplied country weights; authors raked Lucid on age, gender, race/ethnicity (ipfweight). Education not weighted on either platform. Power: about 0.25 points detectable on the 4-point outcome at 80 percent.

## Assumptions (as stated or clearly required)
Random assignment within platform; source-credibility manipulation equivalent across countries after rewording; Morning Consult used as a relative baseline, not a probability sample; quotas and weights cannot remove MNAR selection (stated).

## Evaluation design
Cross-platform comparison in six countries; one probability benchmark (Brazil) for the experiment.

## Key results (with numbers)
Treatment lowered candidate support on both platforms in all six countries. Unweighted platform differences significant in 4 of 6 countries, direction inconsistent; weighting removed nearly all except the Philippines. Attention pass rates generally high (Philippines: about 70 percent Lucid vs 50 percent MC weighted). High-frequency takers about 60 percent US, 50-60 Japan, 40 Brazil, 10-25 India/Nigeria/Philippines. College graduates overrepresented everywhere except the US. India overrepresented BJP voters on both platforms. Mean trust about 4/10 except India about 6.5. Education HTE: larger penalties among college-educated in several countries.

## Stated limitations
Only Brazil has a probability benchmark; two platforms and one treatment; wording adapted across countries; Lucid weighting uses few variables; similarity may fail for treatments moderated by unobserved confounders; limited power for HTE.

## Stated future work
More providers; probability benchmarks; tracking platform change over time; other topics.

## Claims and support
Convenience samples give reliable causal estimates in diverse contexts | application (6 countries, 1 treatment) | abstract, conclusion
Weighting removes nearly all platform differences in ATEs | application | results
Attention-check pass rates similar and high across countries | application | results

## Reader notes
[reader note] Text says fielding January-March 2025 but Table 1 lists MC US on 12/16-17/25. [reader note] High-frequency definition differs between text (more than one per day) and caption (more than seven per week). [reader note] Education, the variable with the largest skew, is not weighted, yet education moderates the treatment effect; weighted-ATE agreement may not carry over. [reader note] Many cross-platform tests across countries and outcomes without multiplicity adjustment.
