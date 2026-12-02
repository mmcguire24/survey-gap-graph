---
paper_id: jssam-smaf021
doi: 10.1093/jssam/smaf021
title: Assessing the Efficacy of In-the-Moment Surveys Triggered by Geolocation Data
authors: ["Carlos Ochoa"]
journal: JSSAM
date: 2026-04
source_url: https://academic.oup.com/jssam/article/14/2/321/8328231
source_version: publisher HTML, CC BY
read_method: web fetch returning a detailed summary of the full text
gaps_in_reading: ["supplementary prompt and tables"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Do geofence-triggered in-the-moment surveys differ from conventional recall surveys in participation, evaluations, data quality and substantive results?

## Setup and estimand
Observational comparison of in-the-moment (on-site or post-visit) and conventional retrospective surveys of beach visits; group differences adjusted for demographics.

## Data
Netquest opt-in panel in Spain; in-the-moment invited 1,771, valid 454; conventional invited 1,336, valid 465; summer 2024; access not stated.

## Methods
Fisher and t tests, FDR within families, logistic and linear regressions with covariates, mixed models; ChatGPT coding of open answers.

## Assumptions (as stated or clearly required)
- Observed covariates capture group differences
- Conventional visit prevalence (73 percent) closer to truth than geolocation (38 percent)
- Weather-station temperature valid benchmark

## Evaluation design
Non-randomized comparison; one external benchmark.

## Key results (with numbers)
Similar participation after adjustment; rounding lower for post-visit (OR 0.60); temperature reports closer to station data in-the-moment (0.1 vs 3.3 degrees C gap); false-negative detection about 48 percent under the prevalence assumption.

## Stated limitations
- Single opt-in panel
- Non-randomized design
- Small on-site group (136)

## Stated future work
- Larger on-site samples
- Probability panels

## Claims and support
Similar participation: tests | Better recall in-the-moment: weak after correction | More credible reports: one benchmark

## Reader notes
[reader note] The false-negative rate rests on treating the conventional survey prevalence as truth; it is identified only as a bound.
