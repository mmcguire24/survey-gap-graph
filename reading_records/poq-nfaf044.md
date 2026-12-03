---
paper_id: poq-nfaf044
doi: 10.1093/poq/nfaf044
title: A Measurement Gap? Effect of Survey Instrument and Scoring on the Partisan Knowledge Gap
authors: ["Lucas Shen", "Gaurav Sood", "Daniel Weitzel"]
journal: POQ
date: 2025-Fall
source_url: https://europepmc.org/article/PMC/12695051
source_version: published version (PMC copy of the publisher version)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-3 (only captions in text)", "Supplementary Material (item wording, tables 2.1-2.5, 6.1-6.2, figures 2.6, 7.1-7.3, robustness checks)", "footnotes 1-5 are not in the text file (only superscript markers)", "equation 1 is partly garbled in extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How much of the partisan gap in political knowledge in US commercial-style polls comes from guessing-encouraging question features and from scoring every correct answer as knowledge, rather than from differences in confidently held beliefs?

## Setup and estimand
The gap is the difference in probability of a correct answer when the correct answer is congenial to the respondent's party versus when it is not (leaners coded with their party). Estimated by linear probability models with a congenial indicator, randomized design arms and their interactions. The estimand is the arm-by-congeniality interaction (effect of design or scoring on the gap). Congeniality is a property of item and respondent party, not randomized.

## Data
- MTurk 1: fielded July 9, 2017, 1,253 respondents randomly assigned to one of four multiple-choice conditions (plus a fifth confidence-coding condition), nine misinformation items; unweighted; opt-in; analysis tables use 628 respondents for Conditions 1-4; supplementary data only
- MTurk 2: fielded March 27, 2017, 1,059 respondents randomly assigned to multiple choice or confidence coding, four items (two Affordable Care Act, greenhouse gases, Trump executive order); unweighted; tables use 902 respondents
- YouGov: 2,000 respondents interviewed July 10 to 12, 2012, unweighted, two retrospective economic items with randomized Republican or Democratic cue (and a no-cue arm for unemployment); tables report 2,104 respondents
- Texas Lyceum telephone survey: 1,003 respondents interviewed September 10 to 21, 2012, unweighted; tables use 758 respondents
- Access level: supplementary data file is attached to the article; treated as public

## Methods
Randomized split-ballot experiments. Study 1 varies four guessing-encouraging features (no Don't Know, social proof, neutral information in the stem, non-discouraging preamble) across four arms with the number of inflationary features falling from 4 to 0. Study 2 randomizes a partisan cue in the question stem. Study 3 compares multiple-choice scoring with a confidence coding design (CCD), where respondents rate each claim from 0 (definitely false) to 10 (definitely true) and an answer counts as known only if the correct option is rated at least c = 10 and wrong options at most t = 0. Reliability by average inter-item correlation and Cronbach's alpha; criterion validity by correlation with education, political interest and participation. Linear probability models, item fixed effects, respondent-clustered or robust standard errors.

## Assumptions (as stated or clearly required)
- Random assignment to arms was implemented as planned
- Party identification with leaners coded as partisans, and congeniality of each correct answer coded correctly
- Don't Know is scored as incorrect, so DK counts as no knowledge
- Confident correct answer on the 0 to 10 scale is a valid proxy for knowing the fact
- Differences in proportion correct are comparable across scoring schemes on the additive scale
- Unweighted opt-in and telephone samples; no population inference is claimed

## Evaluation design
Within-study randomized arm contrasts (interaction coefficients with 95 percent confidence intervals), pooled and item-specific; robustness to demographic controls and to c = 8; reliability and criterion validity of the nine-item scale by condition; random-effects style meta-analysis of the two cue experiments.

## Key results (with numbers)
- Study 1: in the baseline with all four inflationary features, the gap is 35 percentage points; Conditions 3 and 4 are about 14 percentage points lower, described as a 40 percent relative drop (abstract: roughly 40 percent smaller)
- Table 2 column 3: Congenial 0.351; Congenial*Cond. 2 0.024 (0.046); Congenial*Cond. 3 -0.173 (0.046); Congenial*Cond. 4 -0.132 (0.048); respondents 628, respondent-items 5,652
- Study 2 YouGov: Congenial x Democratic cue 0.155 (0.041) for unemployment and 0.067 (0.021) for deficit; Texas Lyceum Congenial x Democratic cue 0.196 (0.079); meta-analysis gives a 16-percentage-point increase in the gap; federal tax item gives no clear conclusion (Congenial x Democratic cue 0.112 (0.088))
- Study 3 MTurk 1: gap in best multiple-choice condition is 0.22; confidence scoring removes nearly half, a nearly 11-percentage-point drop; items with no significant gap rise from two to four; introduction says the gap is 50 percent smaller still
- Study 3 MTurk 2 (Table 6 column 5, pooled): Congenial 0.025 (0.023); CCD -0.377 (0.018); Congenial x CCD 0.024 (0.026); item-level Congenial x CCD ranges from -0.098 to 0.031
- Table 7 (criterion validity, average of 3): Cond. 1 0.110, Cond. 2 0.204, Cond. 3 0.259, Cond. 4 0.297, CCD 0.346; Cronbach's alpha 0.737, 0.637, 0.748, 0.652, 0.812; average inter-item correlation 0.237, 0.163, 0.248, 0.172, 0.325
- Substantive: partisans know less than commercial toplines suggest; guessing by the ignorant, not cheerleading by the knowledgeable, is the main inflator

## Stated limitations
- Many items are misinformation items where people can confidently know the wrong thing; the paper measures gaps in correct knowledge, not misinformation
- Federal tax item in Texas Lyceum has standard errors too large to conclude anything
- Reliability results are mixed across conditions; high reliability can come from partisan guessing creating correlated errors
- All data are from the United States; generalization to other countries is argued, not tested

## Stated future work
Study partisan gaps in misinformation (confidently held wrong beliefs); examine other countries and multiparty systems.

## Claims and support
- Guessing-encouraging features inflate the partisan gap (about 14 points, 40 percent) | simulation/application (randomized experiment) | Study 1, Table 2, Figure 1
- Removing inflationary features gives higher reliability and criterion validity | application | Table 7 (reliability mixed for Conditions 2 and 4)
- Confidence scoring shrinks the gap by a further large share | application | Figure 2 (MTurk 1), Table 6 (MTurk 2 pooled estimate not significant)
- Partisan cues move estimated gaps, with an adversarial cue giving the least contaminated estimate | application | Tables 3 and 4
- Bias is mostly guessing by the ignorant rather than cheerleading by the knowledgeable | argument | inferred from the effect of DK and confidence; no direct test separating the two
- Partisans know less than toplines suggest | application | Table 6 intercepts and CCD coefficients

## Reader notes
- [reader note] Text and Table 2 disagree: the text says the gap falls from 0.35 and 0.38 to 0.21 and 0.22, but column 3 gives 0.351 plus -0.173 for Condition 3 and 0.351 plus -0.132 for Condition 4. Derived, not printed: these sum to about 0.178 and 0.219, so Condition 3 does not match 0.21 and the 14-point average reduction mixes two unequal arms.
- [reader note] The text reports the Condition 1 average correlation as 0.011 and the Condition 4 value as 0.35, while Table 7 prints 0.110 and 0.297 (0.346 is the CCD column). The text compares Condition 4 and CCD jointly; this is a reporting inconsistency.
- [reader note] Reporting problems: Table 4 column 2 repeats the column 1 p-value of 0.103 for a different coefficient and SE; Table 5 R2 of 0.0214 equals the Table 3 column 3 R2; respondent counts (2,104 vs 2,000 interviewed; 758 vs 1,003; 628 vs 1,253; 902 vs 1,059) are unexplained; the text calls Equation 3 'Equation (1)'.
- [reader note] The abstract says 40 percent smaller, the introduction says 50 percent smaller still, Study 3 says nearly half and nearly 11 points; the pooled MTurk 2 interaction (0.024, SE 0.026) is positive and not significant, so 'nearly disappears' rests on the intercept shift, not on a gap shrink. Under confidence scoring the baseline proportion correct falls sharply (CCD -0.377), so the additive gap must shrink mechanically near the floor; a relative (ratio) gap or a mixture model is needed before attributing the drop to guessing.
- [reader note] Bundled treatments: Condition 3 changes both the DK option and the preamble, so the DK, preamble and neutral-information effects are not separately identified. DK is scored incorrect, so differential DK use by party or by item congeniality moves the gap without any change in knowledge (Mondak 1999 style hidden-knowledge argument). Cheerleading versus guessing is not separately identified by any arm.
- [reader note] Multiplicity: nine item-level gaps, several arms and robustness choices (c = 8, pooled and unpooled) with no correction; 'items with significant gaps doubles from two to four' compares significant with non-significant (Gelman-Stern fallacy) and no test of the difference is given. A null interaction in Table 5 is not evidence of equivalence.
- [reader note] Opt-in MTurk, unweighted, 2012 and 2017 data; Study 1 respondents who are Independents without leaning are dropped. Scoring uses ordinal 0 to 10 confidence treated through thresholds, so conclusions depend on arbitrary c and t (identifying constraint style). Likely differential confidence use across partisans (expressive responding in extreme ratings) is untested.
