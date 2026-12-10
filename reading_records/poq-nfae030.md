---
paper_id: poq-nfae030
doi: 10.1093/poq/nfae030
title: Where Are the Sore Losers? Competitive Authoritarianism, Incumbent Defeat, and Electoral Trust in Zambia's 2021 Election
authors: ["Nicholas Kerr", "Matthias Kr\u00f6nke", "Michael Wahman"]
journal: POQ
date: 2024
source_url: https://centaur.reading.ac.uk/117575/1/nfae030.pdf
source_version: submitted-version label in index; the file text carries the CC-BY published-version cover page from the Reading repository (CentAUR); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material (tables A1, C1-C10, figures A1, C1-C3, sections A-C) not in text file", "Figures 1-5 are images; only captions and the text description were seen", "Table 2 column headers are garbled in extraction (model labels, which columns hold which model)"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does an electoral turnover (incumbent defeat) in a competitive authoritarian regime raise perceived election quality among both winners and losers, or does partisan motivated reasoning dominate?

## Setup and estimand
Two hypotheses: H1 turnover raises overall trust in elections; H2 it raises trust among both incumbent (PF) and opposition (UPND) supporters. Outcome: within-person change in perceived election quality between panel round 2 (late campaign, before the vote) and round 3 (after the August 2021 election), on a 0-3 scale. Estimand: mean change overall and by intended vote choice (UPND, PF, abstain), reported as before-after differences with no untreated comparison group.

## Data
Zambian Election Panel Survey (Lust et al. 2021): three-round telephone panel, 8 June to 3 October 2021, about 1,300 respondents in 74 districts; rounds 2 and 3 used. Frame built from earlier face-to-face surveys since 2019 (stratified multistage PPS sample in two regions: 50km of Lusaka and 100km of the Zambia-Malawi border); not nationally representative and skewed toward government strongholds. Analysis n = 1,209 (Table 1), 1,200 and 1,015 observations in regressions. Replication data public (Harvard Dataverse, doi 10.7910/DVN/QNQCDP); Afrobarometer used for context.

## Methods
Wilcoxon signed-rank tests of R3-R2 change, pooled and by vote choice; OLS of the change score on intended vote choice (R2) with controls (ECZ procedural capacity index measured in R3, fear of violence, knows MP, age, gender, education, urban, income); margins plots; robustness (ordinal models, clustering by enumeration area, R2 level as control, R3 level as outcome, dropping UPND respondents at ceiling, strength of partisanship, perceived economic performance) in the supplement.

## Assumptions (as stated or clearly required)
- Change between rounds is attributable to the turnover (no other events between rounds)
- Intended vote choice in R2 is a valid, pre-treatment measure of partisanship
- Question 'will be/was' free and fair measures the same construct before and after
- Panel attrition and item nonresponse ('don't know' dropped) are ignorable
- Ordinal 0-3 responses can be differenced and averaged as a cardinal scale
- Respondent answers are truthful in phone interviews

## Evaluation design
Observational before-after panel comparison across partisan groups; no randomization and no untreated control. Descriptive tests, then OLS with covariates and a battery of supplementary robustness checks.

## Key results (with numbers)
- Mean perceived election quality rose from 2.02 in R2 to 2.59 in R3 (change 0.56, 28 percent, pooled n 1.209), Wilcoxon p 0.00
- Between R1 and R2 the increase was only 3 percent
- By vote choice (Table 1): UPND n 336, 1.68 to 2.56 (0.88, 52 percent); PF n 454, 2.25 to 2.58 (0.33, 15 percent); Abstain n 410, 2.07 to 2.63 (0.56, 27 percent); Others n 9, 1.11 to 2.11 (1.00, 90 percent, p 0.04)
- 46 percent (N=566) increased, 10 percent (N=119) decreased, 43 percent (N=524) unchanged
- OLS Table 2: UPND 0.550 and abstain 0.233 relative to PF, constant 0.328, R-squared 0.041 (1,200 obs); with controls UPND 0.524, abstain 0.240, ECZ capacity 0.541, fear of violence 0.126, know MP -0.169, R-squared 0.117 (1,015 obs)
- Predicted change: UPND 0.86, abstain 0.58, PF 0.34 (all p 0.00)
- By strength of partisanship: strong UPND 0.83, weak UPND 0.76, weak PF 0.6, strong PF 0.25
- Robustness controlling for R2 level: groups no longer distinguishable by vote choice

## Stated limitations
- Sample is not nationally representative; cannot estimate national trust levels
- Round 3 was fielded after the new president took office, which may itself have signalled legitimacy
- Short-term change only; long-term trust formation needs more research
- Floor/ceiling effects in panel change scores (addressed with controls)

## Stated future work
- Study longer-term creation of electoral and institutional trust after turnovers

## Claims and support
Turnover raised trust overall (H1) | application | Table 1, Wilcoxon tests
Turnover raised trust among both winners and losers (H2) | application | Table 1, Table 2, figures 4-5
Winning opposition supporters increased most | application | Table 1, Table 2
Effect holds for strong PF supporters (0.25) | application | figure 5, Supplementary table C8
Results robust to ordinal DV, clustering, ceiling effects | application | Supplementary tables C4-C10 (not seen)
Zambia is a conservative case so effects likely larger elsewhere | argument | case selection section
Increase is caused by the turnover rather than time or other events | argument | R1-R2 change small (3 percent)

## Reader notes
[reader note] Identification: a before-after change with no comparison group measures turnover plus anything else between R2 and R3 (post-election campaign fatigue, inauguration, respondent conditioning by repeated interviewing, end of pre-election fear); the 3 percent R1-R2 change is a weak placebo, not a parallel-trend test. Causal wording ('turnovers increase') overreaches.
[reader note] Measurement: the item is prospective in R2 ('will be') and retrospective in R3 ('was'); the question changes meaning, so differencing assumes invariance that is untested. Treating a 0-3 ordinal as cardinal and reporting percent increases of means (e.g. 52 percent from 1.68) is scale-dependent.
[reader note] Regression to the mean and ceiling: UPND started lowest (1.68) and PF highest (2.25) in R2, so group differences in change are mechanically tied to baseline level; the authors' own R2-controlled models erase the vote-choice differences, which weakens the claim that winners gained most. This is the classic change-score versus ANCOVA discrepancy (Lord's paradox).
[reader note] Reporting inconsistencies: text gives UPND N=410 and PF N=537 and 37 percent abstain, while Table 1 gives UPND n 336, PF 454, Abstain 410. Text refers to Models 1A-B and 2B while the table labels are garbled. Table 2 says standard errors in parentheses but headers say p val. The 'Others' group (n 9) gets a 90 percent increase and p 0.04, trivial. The pooled 0.56 versus 2.59 minus 2.02 is a rounding matter. Intended vote choice for 'abstain' lumps don't know and refused with abstainers.
[reader note] Attrition and nonresponse: about 1,300 respondents versus n 1,209, 1,200, and 1,015 in regressions; the drop to 1,015 (item missing on controls) and listwise deletion of 'don't know' are not examined for selection by partisanship; phone panel with a frame from earlier face-to-face surveys adds coverage error. Inverse-probability attrition weights or bounds (Lee 2009) are natural.
[reader note] Bad control: ECZ procedural capacity is measured in R3, after the treatment, so conditioning on it is post-treatment adjustment. Also no multiplicity control over many subgroup and robustness tests; sample size by partisanship strength groups not shown.
[reader note] Social desirability in phone interviews after a change of government may inflate reported trust among respondents of the winning side and shape PF supporters' reports; list experiments or interviewer-effect checks absent. Clustering in enumeration areas is only in the supplement.
