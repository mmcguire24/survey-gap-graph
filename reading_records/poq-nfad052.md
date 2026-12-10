---
paper_id: poq-nfad052
doi: 10.1093/poq/nfad052
title: The Reverse Backlash: How the Success of Populist Radical Right Parties Relates to More Positive Immigration Attitudes
authors: ["James Dennison", "Alexander Kustov"]
journal: POQ
date: 2023-Winter
source_url: https://ueaeprints.uea.ac.uk/id/eprint/101153/1/Dennison_Kustov_2024_POQ.pdf
source_version: submitted version (author preprint, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material (tables S1-S5, figure S1, variable descriptions, data sources and response rates) not in the text file", "Figure 1 is only axis labels in the text; trajectories not visible", "Table 1 minus signs and column layout were extracted with garbled characters"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does electoral success of populist radical right parties (PRRPs) relate positively (backlash), negatively (reverse backlash) or not at all to aggregate anti-immigration attitudes within European countries over time?

## Setup and estimand
Country-year panel. Outcome: aggregate anti-immigration attitude index. Exposure: vote or seat share of PRRPs in the legislature since the last election. Estimand: within-country association between change in PRRP success and change in aggregate attitudes, which the authors read as consistent with a reverse backlash but explicitly call associational, not causal.

## Data
Country-year panel, twenty-four European countries, 1989-2017. Outcome: average of the standardized 'immigration conservatism' index of Caughey, O'Grady and Warshaw (an IRT aggregation of cross-national survey items) and the 'immigration mood' index of Claassen and McLaren (r = 0.81 between them). Exposure: Popu-List with ParlGov for far-right populist vote and seat shares; Timbro Authoritarian Populism Index for right-wing populist vote share (r = 0.92). Controls: lagged immigrant population share, log unemployment, log GDP per capita. All main variables rescaled to 0-1. Public aggregate data; replication files on Harvard Dataverse.

## Methods
Linear regression with country fixed effects (main), adding lagged controls, and then year fixed effects as a robustness check. Heteroskedasticity-robust standard errors; country-clustered errors reported as a check in the supplement. Additional checks: each attitude index separately, a placebo outcome (economic conservatism index), and a country-election level version.

## Assumptions (as stated or clearly required)
- Parallel development: attitudes would have evolved similarly with and without the PRRP success
- Country-specific confounders are time-invariant
- Reverse causality from positive attitudes to PRRP success is implausible
- Aggregate indices are comparable across countries and years
- Errors are independent across country-years (relaxed only through the clustering check)

## Evaluation design
Observational panel regression; pooled cross-sectional correlations versus within-country trajectories; robustness by specification, index choice, placebo outcome and election-level aggregation.

## Key results (with numbers)
- Naive pooled cross-sectional correlation is positive, from 0.06 to 0.25 depending on operationalization.
- Table 1 country-FE coefficients on anti-immigration attitudes: seat share minus 0.226 (0.043), vote share minus 0.301 (0.048), right-wing populist vote share minus 0.266 (0.042) without controls.
- With controls: minus 0.158 (0.043), minus 0.233 (0.047), minus 0.167 (0.041).
- With controls and year FE: minus 0.135 (0.046), minus 0.208 (0.050), minus 0.136 (0.042).
- Observations 681, 660 and 666; adjusted R2 between 0.793 and 0.826.
- The authors read a one standard deviation rise in seat and vote share as associated with a 0.16 and 0.2 standard deviation rise in proimmigration sentiment.
- Placebo with the economic conservatism index shows no relationship.

## Stated limitations
- Reverse causality and omitted variables cannot be ruled out; findings are associational
- Effects may differ by voter type and cancel in the aggregate
- Data end in 2017
- Two-way fixed effects have an unclear counterfactual interpretation

## Stated future work
- Individual-level longitudinal data to study heterogeneity and mechanisms
- More credible identification strategies
- Retesting with post-2017 data

## Claims and support
PRRP success is negatively associated with aggregate anti-immigration attitudes within countries | application | Table 1
Result is robust to operationalization and specification | application | Table 1, supplement
Result is not driven by a general leftward drift (placebo shows nothing) | application | supplement table S4
The pattern reflects a reverse backlash via stigma, negative partisanship and thermostatic reaction | argument | Introduction and Discussion
Reverse causality would bias against the finding | argument | Discussion
PRRP success does not make the electorate more anti-immigration in the aggregate | argument | Discussion

## Reader notes
[reader note] The text says variables are rescaled to 0-1, yet interprets coefficients as per one standard deviation effects; the conversion is not shown, and the quoted 0.16 and 0.2 do not match any single Table 1 column (nearest are 0.158 and 0.208 or 0.233 in absolute value).
[reader note] Aggregate attitudes are an IRT-based index built from survey series with varying coverage; the index is itself a model output, and its uncertainty is ignored in the regression (errors-in-variables, see Caughey et al.), so standard errors are likely too small.
[reader note] Persistent, trending series in both variables: two-way FE and robust SEs without serial-correlation control (Bertrand, Duflo, Mullainathan 2004) can overstate precision; the clustered check is only in the supplement and is not shown here. With 24 clusters, wild-cluster bootstrap would be appropriate.
[reader note] Attitude indices are interpolated across years in country-year panels, and PRRP shares change only at elections, so country-year observations are not independent; the election-level check is in the supplement only.
[reader note] Anti-immigration attitudes can affect PRRP success with lags, and mean reversion after a peak in anti-immigration sentiment could mimic a negative within-country coefficient; the claim that reverse causality biases against the finding is asserted, not shown. Nickell-type bias is not an issue for static FE, but lead-lag tests would help.
[reader note] Adjusted R2 is high mostly because of country dummies. Observation counts differ (681, 660, 666) with no stated reason beyond lagged controls and the different Timbro coverage.
[reader note] Sample composition and survey mode or response rates vary across the source surveys (details only in the supplement), so aggregate measurement error and social desirability may change over time; a desirability account (respondents report more tolerance when PRRPs are salient) is observationally close to the reverse backlash account and is not separated.
