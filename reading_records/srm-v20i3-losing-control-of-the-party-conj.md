---
paper_id: srm-v20i3-losing-control-of-the-party-conj
doi: 10.18148/srm/2026.v20i2.8550
title: Losing Control (of the Party): Conjectural Bias in Survey Experiments
authors: ["Alexander G. Theodoridis", "Stephen N. Goggin"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8550/7975
source_version: publisher version (open access, CC BY)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-7 are images; only axis labels and captions were extracted, so plotted means and confidence intervals were not seen", "No tables, no regression output, no sample sizes by cell or by respondent party in the text", "Footnote-linked replication data (Harvard Dataverse) not opened", "The DOI printed in the text (v20i3) differs from doi_found in the index (v20i2); not resolved"]
read_date: 2026-12-11
record_version: 1
---

## Research question
When a survey experiment uses a vignette with the party label omitted as the control condition, do respondents silently infer the missing party, and does this bias comparisons with the labelled arms?

## Setup and estimand
Respondents are randomly assigned to read a news story about a fictional Senator labelled Democratic, Republican, or unlabelled. The intended effect is the label versus a no-label baseline. The authors argue that the no-label cell is a blend of untreated respondents and respondents who infer a party and so self-select into the other arms. The only well-defined contrast is therefore Democratic versus Republican. Conjectural bias is claimed when (1) the omitted label is conspicuous, (2) the vignette is positive or negative in tone, and (3) respondent identity makes them assign positive targets to their own party and negative ones to the other party.

## Data
Study 1: fictional news report about a Senator admitting to lying about his opponent, fielded by YouGov in the 2010 Cooperative Election Study, N = 1674, three arms (Democratic Senator, Republican Senator, Senator), five 9-point agree/disagree items summed and rescaled to 0-1, higher meaning more negative. Study 2: positive or negative news story about a fictional candidate, between-subjects, sample of the U.S. voting-age population recruited through Survey Sampling International in 2014, N = 1609, outcomes are credit deserved (1-5 Likert) and a 1-5 guess of party (Democrat to Republican, rescaled to 0-1). Replication data and code are public on Harvard Dataverse; opt-in panel samples.

## Methods
Between-subjects randomized survey experiments with plotted cell means and 95% confidence intervals by respondent party identification. Study 2 adds a post-outcome party-guess question, used as a control check. Subgroup analyses condition on the guessed party and on the no-guess midpoint response. No formal test or model is reported in the text.

## Assumptions (as stated or clearly required)
- Random assignment to arms is valid and conjecture does not invalidate it
- The guess item measures the inference respondents made while rating (a valid proxy, with no reactivity from asking it after the outcome)
- Differences in credit by guessed party reflect the guess and not other traits correlated with guessing
- Respondent party identification is a stable moderator
- Ordinal 5-point and 9-point items are treated as interval scales when averaged

## Evaluation design
Study 1 is a three-arm design whose pattern motivated the work; Study 2 is a two-arm (positive vs negative) design with a direct guess measure. Evidence is descriptive mean plots by respondent party, by vignette valence and by guess. There is no test of interaction, no multiplicity control, and no preregistration is stated.

## Key results (with numbers)
- Study 1 (N = 1674): for both Democratic and Republican respondents the no-label control mean is far closer to the out-party condition than to the copartisan condition.
- Study 2 (N = 1609): partisan respondents guess that the positive story is about a copartisan and the negative story about the other party.
- Conditional on guessed party, respondents rate the presumed copartisan as deserving more credit (pooled across vignettes).
- Respondents who chose the midpoint (no guess) on the positive vignette rate close to the midpoint of the Democratic-guess and Republican-guess groups; on the negative vignette they rate much closer to the out-party, which the authors read as conjecture persisting without an explicit guess.
- A literature search finds more than two dozen articles in five journals (2008-2023) omitting party in candidate vignettes.
- No point estimates, standard errors or p-values are given in the text.

## Stated limitations
- Analysis by respondent party does not remove conjectural bias without assumptions on its nature and symmetry
- Party Independent labels and local-office framing do not guarantee respondents will not infer party
- Control checks may miss respondents who infer without reporting it
- Generalization to race, religion, gender and other identities is conjectured, not shown

## Stated future work
- Apply control checks that ask respondents to guess omitted information
- Report estimands that compare party conditions with each other
- Other identity domains (race, religion, ethnic group, gender)

## Claims and support
Omitting a salient party label in the control arm produces a robust bias | simulation | application: Study 1 and Study 2 figures (descriptive)
Respondents infer the missing party from vignette valence and own identity | application | Figure 4
Guessed copartisans receive higher credit ratings | application | Figure 5
Bias persists among respondents who report no guess for negative vignettes | application | Figure 6 versus Figure 7 (no test)
No-label arm is a mixture of untreated respondents and respondents selecting into other arms | argument | Section 2
Only abandoning no-label conditions certainly eliminates the bias | argument | Sections 5 and 6
Control checks give some reassurance | argument | Section 5
The problem likely extends to race, religion, gender and similar | argument | Discussion

## Reader notes
[reader note] The first claim line is labelled application, not simulation; the evidence is purely descriptive mean plots with 95% intervals and no formal interaction test, so words like robust bias are not backed by any reported effect size or standard error in the text.
[reader note] Figures 5 to 7 condition on the guessed party, which is a post-treatment, post-outcome variable. Guessers are self-selected and the guess may be rationalised from the credit rating itself (reverse causation), so the conditional differences are not causal effects of the inferred label. Principal stratification or Manski-type bounds apply.
[reader note] The mixture argument means the control mean is a convex combination of the two label potential-outcome means with respondent-specific weights; the control-vs-label contrast is then bounded by the party-vs-party contrast, which gives a testable implication (the control mean lies between the two label means) that can be tested without the guess item.
[reader note] The no-guess midpoint group is a finite and likely selected subgroup; reading its mean as equal to the midpoint of the guess groups is an equivalence claim that needs a TOST-style test with a stated margin, and the divergence for the negative vignette needs a test of the valence-by-guess interaction.
[reader note] Pooling positive and negative vignettes in Figure 5 mixes the two mechanisms the paper predicts have opposite signs on guess; a stratified analysis is needed. No multiplicity control across party x valence x guess cells.
[reader note] Study 1 and Study 2 differ in sample (YouGov opt-in matched sample versus SSI panel), year, outcome and design; cell sizes by respondent party are not reported, and Independents (a third column in every figure) are not discussed. Both are nonprobability samples, so nothing is said about population partisan composition, though the paper argues the bias depends on it.
[reader note] Means of 5-point and 9-point Likert items are treated as interval; additive scaling of five items (two reverse coded) assumes one dimension, with no reliability reported.
[reader note] The DOI in the text header (v20i3) differs from the one found in the index (v20i2).
