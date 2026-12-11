---
paper_id: jssam-smag010
doi: 10.1093/jssam/smag010
title: Survey Behavior and Cognition Across the Life Course: Evidence from the Panel Study of Income Dynamics
authors: ["Malak B Kalasho", "Esther M. Friedman", "Thomas F. Crossley"]
journal: JSSAM
date: 2026-10
source_url: https://europepmc.org/article/PMC/13675063
source_version: publisher version (PMC open access copy)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Tables 1-3 and Figures 1-7 are not in the text file (only quoted in prose)", "Supplementary appendices A-G (item lists, full regression tables, Lasso check, pooled web+PAPI analysis) not available", "Equations are garbled but recoverable from the prose"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How much of the variation in cognitive ability, left unexplained by basic demographics and education, can be captured by survey response behaviour (skips, backups, timeouts, response time, contradictory answers), and does this differ over the life course and across behaviours?

## Setup and estimand
Outcomes are IRT-scored verbal reasoning and numeracy and a binary AD8 dementia screen (2017, 2019, 2021). Estimand is the partial R-squared of SRB measures relative to a base model, and of education relative to race and sex, computed within overlapping age windows. Descriptive/predictive, no causal claim.

## Data
2016 PSID Wellbeing and Daily Life supplement, self-administered; 10,689 eligible, 8,341 completed (response rate 78 percent); web n = 6,182, PAPI n = 2,077, telephone n = 82. Analysis sample is web respondents aged 30 and above, n = 6,147. Linked to PSID main surveys 2017, 2019, 2021 (AD8 for age 65+, 33 to 35 percent proxy responses) and the SHELF file. Public use (paradata and supplement released publicly).

## Methods
2-PL IRT scores for cognition; OLS (linear probability model for AD8, logistic as comparison) with race and sex baseline, then education, then five SRB measures; partial R-squared across 10 overlapping age windows; PSID weights, strata and clusters used; DFFITS and qq plots for outliers; Lasso with interactions as a specification check.

## Assumptions (as stated or clearly required)
- SRB measures (119 items in seven sections) are valid proxies of cognition and not of satisficing or effort alone
- Linear additive specification adequate (checked by Lasso)
- Web respondents are informative about the broader population (mode not randomised)
- Cross-sectional age differences are read as life-course differences despite birth-cohort mixing
- AD8 (partly proxy-reported) measures dementia risk without differential error

## Evaluation design
In-sample partial R-squared comparisons by age window for SRB jointly, education, SRB given education, and each SRB individually given race, sex and education; joint p-values for selected windows.

## Key results (with numbers)
- Verbal reasoning: SRB partial R-squared consistently around 2-4 percent across working ages, rising to 7.8 percent in the oldest window; education 10.6 percent at ages 30-50, declining and below SRB in the oldest group.
- Numeracy: SRB 4.6 percent at the youngest, declining to 2.2 percent, then 4.5 percent at the oldest; education about 11-13 percent, 8.3 percent for the oldest.
- AD8: SRB power rises with age from 65 and exceeds education in all three windows; significant only at 75 and older for 2017.
- Individual measures below 2.5 percent at all ages below 70; response time and errors lead at young ages, backups (and skips for verbal) at older ages.
- Full models explain 15 to 30 percent of variance. Lasso total R-squared never exceeds the standard specification.

## Stated limitations
- Web respondents only; mode not randomised so mode differences cannot be studied; fewer measures on paper
- Only section-level, not item-level, timing
- No variation in item complexity to test Schneider et al. (2024)

## Stated future work
- Explore SRB and cognition across modes and in mixed-mode surveys
- Richer timing data and item complexity
- Other uses of SRB to augment survey data over the life course

## Claims and support
SRB give modest but consistent incremental explanatory power at all ages from 30 | application | Figures 2-3, Table 3
SRB explanatory power is below education except at the oldest ages for verbal reasoning and for AD8 | application | Figures 2-4
Which SRB matter differs by age: errors and response time young, skips and backups old | application | Figures 5-7
SRB power not diminished by adding education | application | Figures 2-4
Model misspecification does not hide SRB power | application | Appendix G Lasso check (not seen)
SRB could augment models lacking cognitive data | argument | Discussion

## Reader notes
[reader note] Partial R-squared is an in-sample statistic with a positive finite-sample bias that grows with the number of SRB dummies and falls with window size; the oldest window is smallest and DFFITS flags influential points exactly there, where 7.8 percent is reported. No standard errors or intervals are given for partial R-squared, only joint p-values for selected windows.
[reader note] The age-window comparison of SRB versus education is read across overlapping windows, so adjacent estimates are strongly dependent and an apparent crossing is not a tested difference. Figure 1 also shows outcome variance changing with age, so partial R-squared (a variance share) mixes changes in signal and in residual variance.
[reader note] The Lasso check compares total R-squared in-sample; a Lasso never beating OLS in-sample is uninformative about misspecification; cross-validated comparison is needed.
[reader note] Web-only restriction is selection on mode and probably on cognition, digital skill and age; the PSID weights target the full supplement population, not web respondents. Backup is web-only, which drives the oldest-age result.
[reader note] AD8 combines self and proxy reports (33 to 35 percent proxy) while SRB belong to the respondent; with a linear probability model on a binary outcome with prevalence about 14 to 17 percent, R-squared is bounded well below 1.
[reader note] Education is available as a stronger predictor but its partial R-squared is computed relative to race and sex only; SRB are relative to a model with different base, so the two numbers are not on a common denominator. Discussion says SRB are 'consistent' while the text reports no significance for numeracy at 65-74.
[reader note] Relation to known results: the proxy-variable use argued by de New and Schurer (2023) relies on the proxy satisfying redundancy conditions (Wooldridge 2010, ch. 4); low partial R-squared suggests only a small part of omitted-variable bias is removed.
