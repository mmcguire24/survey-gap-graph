---
paper_id: poq-nfaf003
doi: 10.1093/poq/nfaf003
title: The Effects of Forecasts on the Accuracy and Precision of Expectations
authors: ["Matthew Barnfield", "Joseph B. Phillips", "Florian Stoeckel", "Benjamin A. Lyons", "Paula Szewach", "Jack Thompson", "Vittorio M\u00e9rola", "Sabrina St\u00f6ckli", "Jason Reifler"]
journal: POQ
date: 2025-Spring
source_url: https://kar.kent.ac.uk/105902/7/nfaf003.pdf
source_version: institutional repository copy, CC BY (index lists it as submittedVersion; the file header says publisher pdf); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-5 (effect plots and treatment screenshots) not in the text file, so point estimates and confidence intervals are not visible", "Supplementary Material SM1-SM15 (sample demographics, tabulated OLS results, preregistration, moderator analyses) not available", "Some accented characters garbled in extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do real election forecasts, shown in different formats (projected vote share, numerical probability of reaching the runoff, qualitative likelihood), change how accurate and how precise voters' expectations are about candidates' vote shares and about who reaches the second round?

## Setup and estimand
Respondents were randomly shown none, one, two or three formats of the same Economist forecast of the 2022 French presidential election. Two codings of exposure: eight mutually exclusive conditions versus the pure control, and three overlapping binary treatment indicators (any exposure to each format). Estimands are mean differences in (a) the stated vote share expectation, (b) the absolute error of that expectation against the forecast and against the actual result, (c) the width between stated lowest and highest plausible vote share, and (d) the probability of correctly naming Macron and Le Pen as the two runoff candidates.

## Data
Preregistered online survey experiment run by YouGov, April 1-8 before the 2022 French first round, N=2,934, nonprobability panel sample (matched and weighted by YouGov to be nationally representative, but all analyses unweighted); a response rate cannot be given. Vote share items in percent (0-100) for Macron, Le Pen and one randomly assigned third candidate (Mélenchon, Zemmour or Pécresse). Replication data are on OSF (public).

## Methods
OLS regressions of each outcome on condition dummies (baseline: pure control) or on the three treatment indicators, with controls for gender, age and education; moderators (candidate support, political interest, trust in experts) examined in supplementary material; listwise deletion of missing data; results shown as marginal effects with 95 percent confidence intervals.

## Assumptions (as stated or clearly required)
- Random assignment of forecast formats and their number was implemented as planned
- Linear additive effects of the three format indicators in the treatment specification
- Absolute error of a stated percentage is a meaningful accuracy measure
- Stated lower and upper bounds measure the respondent's subjective uncertainty
- Respondents in the panel sample generalize to French voters

## Evaluation design
Single randomized survey experiment with a factorial-like exposure structure (eight conditions), analysed by OLS; no simulation or external validation.

## Key results (with numbers)
- Macron vote share expectation falls by nearly 5 percentage points with vote share only (p < 0.001) or vote share plus qualitative (p = 0.004), and rises by a similar amount with probability only (p = 0.003) or probability plus qualitative (p = 0.035)
- Combining vote share with probability shows no difference from control (p = 0.863), nor does adding the qualitative format (p = 0.155)
- Total effect of vote share format on expectations: Macron p < 0.001, Le Pen p = 0.011; of probability format: both p < 0.001
- Mélenchon (p = 0.050) and Pécresse (p = 0.009) are lowered by the vote share format
- Expectations are generally overestimates (SM6), so vote share formats raise accuracy and probability formats lower it; qualitative format has little effect
- Precision: qualitative format narrows Macron's range alone (p = 0.024) and with vote share (p = 0.004); vote share plus probability narrows Zemmour's range (p = 0.014)
- Total effect of probability format widens the range for Macron (p = 0.004), Le Pen (p = 0.002) and Pécresse (p = 0.046); vote share format narrows it for Macron (p = 0.024) and Zemmour (p = 0.021)
- Correct second-round prediction improves only with vote share plus probability, without (p = 0.004) or with (p = 0.041) the qualitative statement; total effects of vote share (p = 0.013) and probability (p = 0.027) formats are significant and of equal size; response time for this prediction falls (p = 0.008)

## Stated limitations
- Moderators not examined, such as political sophistication, existing electoral knowledge and numerical literacy, may matter
- Effects may differ for nonelectoral forecasts
- A nonprobability panel, so no conventional response rate

## Stated future work
- Study moderators such as numerical literacy
- Study forecast interpretation across social, political and economic domains
- Normative debate on whether voters should hold precise or wide expectations

## Claims and support
Vote share format makes vote share expectations more accurate and sometimes more precise | application | Figures 2-4, OLS
Probability format makes expectations less accurate and less precise | application | Figures 3-4, OLS
Vote share and probability formats cancel out for vote share expectations | application | Figure 2, p = 0.863
Combining the two formats helps identify the runoff pair | application | Figure 5
Qualitative format has negligible effects | application | Figures 2-5 (non-significance)
Results generalize because a real forecast and election were used | argument | Discussion
Effects of polls on expectations underlie the observational link between polls and accuracy | argument | Discussion

## Reader notes
[reader note] Dozens of tests (eight conditions plus three treatment indicators, five candidates, three outcome families) are reported with unadjusted p-values, several near 0.05 (0.050, 0.046, 0.041, 0.035); no Holm or Benjamini-Hochberg control is mentioned in the text, so the sporadic precision findings may be chance.
[reader note] The abstract says voters become more accurate and precise with vote share forecasts, but the results say precision improves only sometimes (Macron, Zemmour); the abstract overstates.
[reader note] Absolute error as outcome conflates direction and size: a shift that lowers expectations helps only because most respondents overestimate. Effects would reverse for a candidate that respondents underestimate.
[reader note] The treatment specification gives a dummy the value 1 whenever a format is seen, so its coefficient averages over co-exposure with other formats; with the interaction between vote share and probability evident in the condition results, these totals are design-weighted averages and depend on the randomization probabilities.
[reader note] Conditions with three formats or pairs are small relative to N=2,934 split over eight arms, so nonsignificance (qualitative 'negligible' claim, cancel-out claim p = 0.863) is not evidence of no effect without equivalence tests or minimum detectable effects (Lakens 2017 TOST).
[reader note] Listwise deletion plus unweighted analysis of a nonprobability panel: internal validity rests on randomization, but differential missingness by arm (for the upper/lower bound items) is not reported in the text; the bound items also have a constraint (not beyond the point estimate), which truncates width.
[reader note] The third candidate is randomly assigned, so effects for Mélenchon, Zemmour and Pécresse rest on about a third of the sample each; low power explains many null results.
