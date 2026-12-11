---
paper_id: poq-nfag066
doi: 10.1093/poq/nfag066
title: Voting for Democracy? Testing Political-Cultural Constraints on Democratic Backsliding
authors: ["Christopher Claassen"]
journal: POQ
date: 2026-09-11 (online)
source_url: https://eprints.gla.ac.uk/391917/2/391917.pdf
source_version: submitted version (author manuscript), institutional repository, CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 and 2 (plots) not visible in the text; only captions and the prose summary were read", "Supplementary Material tables S1-S16 (scale items, reliability, full ATME and LPM tables, BH q-values, robustness tables) not in the text file"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Are democratic orientations (support for democracy, institutional trust, political tolerance, sociopolitical values) associated with resisting antidemocratic candidates, including when party loyalty or ideological proximity points the other way, and which of six measures does this most consistently?

## Setup and estimand
Paired-profile candidate-choice conjoint in which each pair always contains one prodemocratic and one antidemocratic candidate. Main estimand: the average treatment moderation effect (ATME), the difference between the slopes of candidate choice on a culture measure Z for the prodemocratic and the antidemocratic candidate. A parallel estimand is the linear-probability association between Z and choosing the prodemocratic candidate. Both are observational with respect to Z, since only candidate attributes are randomized. Three scenarios: all choices, cross-party (prodemocratic out-party vs antidemocratic in-party) and cross-ideology (prodemocratic candidate distal, antidemocratic proximate).

## Data
Three online surveys by Savanta, 5-19 September 2025, United States, Poland, South Korea, quota samples on age group and gender, target about 2,000 per country. Analytic samples 1,983 (US), 2,001 (South Korea), 1,967 (Poland) after dropping speedsters (33, 27 and 43 cases). Each respondent judged 12 candidate pairs. Cross-party subsets: 1,077 US, 874 South Korea, 1,271 Poland respondents. Nonprobability, unweighted. Replication data on Dataverse (public); access level public.

## Methods
Seven randomized attributes per profile (age, gender, background, party, redistribution stance, gender-policy stance, a six-level political-system attribute covering polling stations, court rulings, prosecution of journalists). Six culture scales standardized within country. ATMEs and LPMs with respondent-clustered standard errors; two control sets (full including the other culture measures, and basic). Logit first differences for magnitudes. In-party defined as party thermometer rating 6-10, out-party 0-4. Ideological proximity defined by distance 0.5 on four issue items. Robustness drops overlapping items from the liberal-democracy scale (not preregistered).

## Assumptions (as stated or clearly required)
- Candidate attributes randomly assigned (stated); no carryover across the 12 tasks (not discussed)
- Culture scales measure what they claim and mean the same across countries (not tested in the main text)
- Linear specification of choice on Z and controls
- Quota sample adequate for association estimates; unweighted analysis
- Observational Z: associations only, adjusting for measured confounders

## Evaluation design
Preregistered hypotheses H1-H3 (ATMEs: overall, cross-party, cross-ideology) and H4-H6 (LPM analogues), compared across six measures and three countries; descriptive decile plots; predicted-probability first differences; leave-out robustness for overlapping scale items.

## Key results (with numbers)
- Bivariate LPM, one-SD increase in support for liberal democracy: 0.055 in Poland, 0.037 in South Korea, 0.087 in the United States
- Democracy-autocracy preference bivariate: 0.021, 0.030 and 0.078 for the same countries in that order
- Support for liberal democracy is positive in every country-specific ATME and significant in 11 of 12 tests; the South Korean cross-party test is the exception
- Only support for liberal democracy is positive and significant overall in all three countries; institutional trust shows little or no association
- One-SD increase in liberal-democracy support: about 2.2 to 6.8 percentage points overall, 1.9 to 11.8 across party lines, 1.8 to 4.2 (redistribution) and 2.3 to 4.9 (gender policy) across ideology
- Dropping the judicial-oversight item: two South Korean full-control estimates lose significance; dropping three overlapping items: two Polish cross-ideology estimates also lose significance, but all estimates stay positive
- In cross-party choices the 50 percent threshold for choosing the prodemocratic out-party candidate is reached only in the US sample

## Stated limitations
- Culture measures are observed, so results are associations and not causal effects of political culture
- Nonprobability online quota samples, not probability samples; no sampling error margins, no weights, no response rate
- Design cannot separate punishing antidemocratic candidates from rewarding prodemocratic ones
- Some overlap between liberal-democracy items and conjoint treatments; the leave-out analysis was not preregistered
- Lower precision in the South Korean cross-party test

## Stated future work
Not stated explicitly; the text points to democratic norms as a further aspect of political culture.

## Claims and support
- Support for liberal democracy is the most consistent predictor of prodemocratic choice | application | ATME and LPM results across three countries, S9
- The association remains under party and ideological cross-pressure | application | cross-party and cross-ideology ATMEs, magnitudes 1.9 to 11.8 percentage points
- Institutional trust is unrelated to prodemocratic choice and this is not a measurement problem | argument | scale described as highly reliable, S4 not seen
- Result is not an artifact of items overlapping the treatment | application | leave-out robustness, S14 and S15
- Democratic orientations are insufficient to produce majority support for out-party prodemocratic candidates | application | predicted levels below 50 percent in Poland and South Korea

## Reader notes
- [reader note] Sample is an opt-in quota panel, unweighted, with no disposition counts. The ATME is a conditional slope and is robust to selection on Z alone, but not to selection on unobservables that also modify the candidate effect; this is untested.
- [reader note] Z is observed with error (scale scores standardized within country). Control for five correlated culture measures (the text reports correlations of 0.47 and 0.68) causes unequal residual confounding and attenuation by differing reliabilities; the ranking of measures is partly a ranking of reliability and proximity. See regression calibration/SIMEX literature (Carroll et al. 2006).
- [reader note] 'Significant in some samples and not in others' is used to rank measures; the difference between significant and nonsignificant is not itself tested (Gelman and Stern 2006). No confidence set for the rank of the six ATMEs is given.
- [reader note] The text reports 12 country-by-scenario tests for liberal democracy but the cross-ideology scenario has two issue dimensions; counting should be checked against S9, which was not available. Intro states a range of 2 to 12 percentage points while the results section gives 1.9 to 11.8; consistent after rounding.
- [reader note] Cross-party subset is defined by respondent thermometers and includes only respondents with both an in-party and an out-party; this changes the target population across subsets and countries, so comparing the South Korean null with others confounds precision and population.
- [reader note] Cross-country comparison of SD-standardized slopes assumes the seven-item scale has the same loadings in English, Polish and Korean; invariance is not reported in the main text. Same-wording overlap of the judicial item with a treatment is a design contamination only partly handled by item deletion, which also changes the scale's reliability.
- [reader note] Method has direct survey relevance (conjoint moderation in web panels), so questions stay in the paper's setting.
