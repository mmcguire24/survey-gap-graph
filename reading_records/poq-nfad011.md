---
paper_id: poq-nfad011
doi: 10.1093/poq/nfad011
title: Women Experts and Gender Bias in Political Media
authors: ["Adam L. Ozer"]
journal: POQ
date: 2023-Summer
source_url: https://researchonline.lse.ac.uk/id/eprint/119203/1/nfad011.pdf
source_version: submitted version in institutional repository (CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material B (full regression tables B1-B3), C (respondent gender) and D (manipulation checks) not in the text file", "table layouts extracted as flat text; minus signs garbled in places", "no figures seen"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does making a news source's expertise salient widen the gap in perceived credibility and article selection between otherwise identical women and men, and does a competing partisan cue override this gap?

## Setup and estimand
Two within-subject selection (paired-headline) survey experiments. Respondent chooses which of two fabricated headlines to read; outcome is selection of the pro-author article (1 = pro-author). Treatments on the pro-author: expertise cue (high, low, control), gender via first name (woman, man, control), and in Study 2 partisan congruence via network affiliation (Fox News or MSNBC, coded in-party or out-party). Estimands are predicted selection probabilities by cell and the gender gap (woman minus man) within expertise level; interaction of gender and expertise tests H3.

## Data
Study 1: Lucid opt-in panel, 525 respondents, 6 headline sets each, 3,150 observations, fielded October 19-21, 2019 (53 percent female, 74 percent white, median age 45, 55 percent Democrat/lean Democrat, 34 percent Republican/lean Republican). Study 2: Lucid, 804 respondents, 6 sets each, 4,824 observations, March 18-20, 2020; pure independents omitted. Replication data on OSF (public).

## Methods
Difference-of-means tests for preliminary results; logistic regression with dichotomous treatment indicators, a fixed effect for issue frame and a random effect for respondent, from which predicted probabilities are reported; Study 2 reports cluster-adjusted standard errors. Six issues (birth control, parental leave, wage discrimination as feminine-stereotyped or women-affecting; automatic voter registration, drone strikes, tariffs). Expertise cues are issue-specific occupations (for example medical doctor vs journalist). Presentation order of headline sets randomized.

## Assumptions (as stated or clearly required)
- Random assignment of expertise, gender and party cues
- Name change signals gender only (names generated as generic Anglo-sounding)
- Expertise manipulations are not confounded with perceived ideology (checked in Supplement D)
- Lucid census-matched sample is informative for the US population
- No carryover across the six repeated headline sets
- Stated selection of a headline equals news consumption

## Evaluation design
Study 1 is a 3 x 3 design (high/low/control expertise by control/man/woman pro-author) with 9 pair combinations; Study 2 is a 2 x 3 x 2 design (woman or man pro-author, high/low/control expertise, in-party or out-party), with no two-man control pair. Hypotheses H1 (expertise), H2 (gender gap), H3 (expertise cues widen gender gap). Manipulation checks in the supplement.

## Key results (with numbers)
- Study 1 Table 3: share selecting the pro-author is 62.2 for high expertise, 53.5 for control, 44.1 for low expertise; credible 61.5, 51.1, 36.3
- Table 4: woman pro-author credible 45.6 vs man 51.8 (gap 6.2); selected 51.8 vs 55.1 (gap 3.3)
- Table 5 selection of woman vs man pro-author: control 53.2 vs 53.6 (men ahead by 0.4, p = .347); high expertise 61.3 vs 66.5 (men ahead by 5.2, p = .001); low expertise 41.6 vs 46.2 (men ahead by 4.6, p = .001)
- Text: woman gain from high expertise 8.1 percent, man 12.9 percent; low expertise lowers woman by 11.6 and man by 7.4 percent; text gives low-expertise gap as 4.3 percent
- Table 6 feminine issues gaps (men ahead) 0.3, 4.3, 5.0; masculine issues 0.70 (p = .015), 5.70, 5.10
- Study 2 Table 7 predicted selection: in-party 0.64, out-party 0.502, high expertise 0.64, low 0.495, control 0.573, man 0.572, woman 0.569
- Table 8 (e.g. out-party high expertise man 0.578, woman 0.57; in-party high expertise man 0.697, woman 0.718) shows little gender difference once party is cued

## Stated limitations
- Subtle gender cue (name only) may understate gender effects under strong partisan cues
- Network cues are an indirect partisan manipulation
- Selection of headline, not reading or persuasion
- Null baseline gender gap without expertise cues left unexplained
- No images or video, so weaker gender cue than real television

## Stated future work
- Video panel experiments with explicit gender cues
- Open-ended and qualitative follow-ups on the null baseline
- Add other factors such as race, conflict of interest, attractiveness

## Claims and support
Expertise cues raise selection of high-expertise and lower it for low-expertise sources (H1) | application | Tables 3, 5, 7
Women are less credible and selected less than men (H2) | application | Table 4
Expertise cues widen the gender gap in selection, shown by smaller gain and larger loss for women (H3) | application | Table 5 gap p-values; no direct interaction test reported in the text
Pattern holds across feminine- and masculine-stereotyped issues and respondent gender | application | Table 6, Supplement C
Partisan cues overwhelm gender in selection | application | Tables 7 and 8
Lucid results replicate on probability samples | citation | Coppock and McClellan 2019

## Reader notes
[reader note] H3 is a difference in differences (gender by expertise interaction) but the paper reports p-values for gender gaps within each expertise level, not a test of whether the gaps differ across levels. A significant gap at high expertise and a null gap at control does not show the gaps differ; the interaction contrast with its variance is needed (Gelman and Stern 2006).
[reader note] Table 5 text and table disagree: the low-expertise gap is 4.6 in the table but 4.3 in the text; the stated 11.6 minus 7.4 is a difference of the control-relative changes, while 46.2 minus 41.6 is the table gap.
[reader note] Table 6 feminine-stereotyped high-expertise row lists man pro-author at 58.0 (same as control) and woman 65.8 with a printed gap of 4.3 favouring men, which is arithmetically inconsistent (the gap would be positive); likely a typo in the man column. Masculine control gap 0.70 has p = .015 while the text calls the baseline gap null, and the feminine control gap 0.3 has p = .368 with similar size; p-value reporting looks inconsistent.
[reader note] Cell sizes do not add up: Table 5 n sums to fewer than the stated 3,150 observations, Table 3 n sums to 3,127, Table 8 sums to about 4,200 vs 4,824 stated (pure independents dropped, but not reconciled). Table 7 'standard errors' are printed as -0.002 to -0.003, negative and implausibly small for these n, so likely not standard errors of predicted probabilities; a reporting problem.
[reader note] Table 7 in-party 0.64 vs out-party 0.502 differ by 13.8 points (my computation), while the text says 12.8 percent.
[reader note] Many p-values are printed as .001 (a floor) across dozens of tests with no multiplicity control; the analysis is multi-hypothesis (6 issues, subgroups, respondent gender).
[reader note] Percent differences are percentage points, not relative percents; the text says 'percent'. Standard errors in Study 1 are not clustered as stated, though the random effect handles repeated respondents; units of inference (respondent vs observation) need clarity. Each respondent saw six headline sets with the same gender cues repeated, so carryover and demand effects are plausible (Clifford et al. 2021 cited but not tested).
[reader note] The 'control' for gender is a man-man pair, absent in Study 2, so Study 2 cannot separate women penalty from pair composition; the Study 2 null on gender is a failure to reject with no power analysis or equivalence test, so 'gender is overwhelmed' is not established (TOST would be needed).
[reader note] Treatment is assigned to the pro-author only, while the con-author takes the complementary cue; the estimated effect is therefore a relative contrast of two simultaneously varied authors and depends on the con-author cell, so effects are not for one source alone.
