---
paper_id: poq-nfae061
doi: 10.1093/poq/nfae061
title: Did Trump's Indictments Rally His Base? Evidence from the Counterfactual Format
authors: ["Soubhik Barari", "Alexander Coppock", "Matthew H. Graham", "Zoe Padgett"]
journal: POQ
date: 2024-Winter
source_url: https://osf.io/csh8g/download
source_version: OSF preprint, submitted version dated April 10, 2024, CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figure 1 is only available as axis labels, so the plotted proportions were not seen", "Appendix tables (A-1 weighted demographics, A-2 threshold results, party-identification splits) are not in the text file", "Table 2 was extracted as flattened text; column alignment was reconstructed by the reader"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How did Trump's federal indictment over classified documents change beliefs and vote intentions, as measured by retrospective self-assessments, and does the counterfactual question format avoid the response-substitution bias of the usual change format, including when a finer response scale is used?

## Setup and estimand
Because about 92 to 93 percent of people already knew of the indictment, a pre/post randomized exposure is impossible (the pretreatment problem). Respondents were randomized to one of two question formats. Change format: one question asking whether the indictment made the respondent more likely, less likely or no change. Counterfactual format: report current attitude on a 0-100 scale, then report the attitude they would have given had they not known of the indictment. The estimand is the mean self-perceived effect (actual minus counterfactual) by primary-voting group, and, for the change format, the percent more likely minus percent less likely.

## Data
SurveyMonkey river-sample (nonprobability, opt-in) web survey of 5,011 Americans completed out of 6,877 who began, fielded June 22-27, 2023. Weighted by multi-stage raking to age, gender, race, education, region, Census division and state, using the 2019 American Community Survey. Respondents split by plan to vote in the Republican primary, the Democratic primary or neither. Access level: authors' own survey; no data release is mentioned in the text, so treat as restricted or unknown.

## Methods
Randomized split-sample experiment between two question formats (half and half). Counterfactual-format effect is a within-person difference of two 0-100 answers, averaged with weights; standard errors are robust. Change-format results are differences in weighted percentages. A descriptive device (Figure 1) varies the threshold in absolute points at which a counterfactual difference is counted as 'change', to compare category shares with the change format.

## Assumptions (as stated or clearly required)
- Respondents can report counterfactual attitudes (the second answer reflects what they would have said without knowing); the authors say respondents can be wrong
- Raking on demographics makes the opt-in sample adequate for the weighted estimates
- Random assignment between formats gives comparable arms
- The counterfactual format is plausibly free of response substitution; the authors state this is not proven
- No anchoring or straightlining between the two consecutive questions (acknowledged as untested)

## Evaluation design
Between-format comparison within party-primary subgroups. Validity of weighting checked by comparing weighted Biden approval with a poll average. Explanation of format discrepancy tested by threshold plots: if undersensitivity of the counterfactual format explained the gap, shares at the smallest threshold would match the change format.

## Key results (with numbers)
- Republican primary voters, counterfactual format: belief Trump mishandled documents 27.1 actual vs 24.6 if not indicted, difference +2.5 (s.e. 0.6); primary vote 64.1 vs 65.7, difference -1.6 (s.e. 0.6, p = 0.02)
- Republican primary voters, change format: 43% more likely and 16% less likely to support Trump; 16% more likely and 40% less likely to believe he mishandled documents
- Democratic primary voters, counterfactual: belief 85.3 vs 79.5, difference +5.8 (s.e. 0.6); vote for Trump 11.1 vs 10.1 (difference 0.9, s.e. 0.8, p = 0.22)
- Democratic primary voters, change format: 76.0 more likely to believe, 60.2 less likely to vote for Trump
- Neither group, counterfactual: belief 55.7 vs 54.2; vote 42.2 vs 41.9; change format difference 21.6 (s.e. 3.9) for belief and -10.5 (s.e. 4.0) for vote
- Text reports the neither-group belief effect as +1.8 pp (s.e. = 0.9, p = 0.05) and the vote effect as +0.1 pp (s.e. = 0.9, p = 0.89), while Table 2 prints 1.5 and 0.3
- Weighted Biden approval 40.4% vs 40.3% from FiveThirtyEight; completion rate 73%
- Figure 1: the change and counterfactual formats agree among those in neither primary, but not among partisans even at the smallest threshold

## Stated limitations
- Counterfactual format only approximates the causal effect; respondents may be wrong about their own counterfactual
- Possible anchoring and straightlining across the two consecutive questions
- Response substitution explanation is suggestive, not proven
- Overall response rate cannot be computed for a river sample
- Change and counterfactual formats were not compared at matched scale granularity in the same survey

## Stated future work
- Put granular versions of change and counterfactual formats in the same survey
- Separate the two counterfactual questions to reduce anchoring
- Screen likely straightliners with adapted mock vignette checks

## Claims and support
Change format overstates congenial change (response substitution) | application | Table 2, Figure 1
Indictment slightly lowered Trump primary support among Republican primary voters | application | Table 2 (-1.6 pp, p = 0.02)
Gap between formats is not due to coarse scales | application | Figure 1, suggestive only
Weighting works as expected | application | Biden approval 40.4% vs 40.3%
Counterfactual format outperforms change format in any news setting | argument | Discussion
Counterfactual format is plausibly free of response substitution | argument | Introduction, Discussion

## Reader notes
[reader note] Inconsistencies between text and Table 2: the text gives +1.8 pp for belief and +0.1 pp for vote among those in neither primary, while the table gives 1.5 and 0.3. The table's printed differences also do not always equal the difference of printed means (for example 11.1 minus 10.1 vs 0.9), which is probably rounding of unrounded means.
[reader note] Table 2 reports 6 groups by outcome and many starred tests with no multiplicity control; the -1.6 pp primary effect (p = 0.02) would not survive a Bonferroni correction over the six counterfactual contrasts (threshold 0.05/6). The headline 'indictment lowered support' rests on it.
[reader note] Counterfactual effect = difference of two answers by the same person, so any anchoring or consistency motive biases the difference toward zero; that is also what a 'small effect' conclusion looks like. The format is validated only against the change format, not against a ground-truth effect. A benchmark (Graham and Coppock 2021 style, or a randomized exposure of unexposed respondents) is absent.
[reader note] The comparison of formats is across different outcome types (3-category vs 0-100). The Figure 1 threshold device treats any threshold as a different measurement; no sampling uncertainty is shown for the shares. Bootstrap bands would let the claim of 'approximately similar' among independents be tested.
[reader note] The raking checks (one Biden approval comparison) do not show that a river sample is ignorable for the outcome; opt-in samples have nonignorable selection into primary-voter subgroups. Standard errors ignore weight variability only to the extent 'robust' means HC; design effects from raking are not reported.
[reader note] Subgroups defined by primary intention are post-randomization-independent (measured before the format questions), so randomization balance is preserved, but the Republican-primary stratum relies on a self-report; misclassification would dilute subgroup contrasts.
