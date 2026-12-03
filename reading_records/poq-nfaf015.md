---
paper_id: poq-nfaf015
doi: 10.1093/poq/nfaf015
title: Catch Questions Can Increase Lookups on Political Knowledge Questions
authors: ["Matthew H. Graham"]
journal: POQ
date: 2025-Summer
source_url: https://osf.io/svn3m/download
source_version: author submitted manuscript (OSF preprint, dated November 5, 2024, with supplementary material, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figure SM-1 (pilot plots) is only available as axis text; its values are taken from Tables SM-9 and SM-10", "Replication data and preregistration documents (AsPredicted) are linked but not read", "Table 1 columns are flattened in extraction; assigned to studies by order and cross-checked with the SM tables"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Does asking a catch question (a hard-to-guess, easy-to-search item meant to flag respondents who look things up) before a political knowledge battery make respondents more likely to look up the answers to the battery items? Secondary: does the effect fade across the battery, and does a pledge not to cheat weaken it?

## Setup and estimand
Respondents were randomized (half and half) to see the catch question before or after a battery of knowledge questions, and independently to a pledge or no pledge. Outcome: indicator that a response to a knowledge item was flagged by window-switching paradata, one row per respondent by question. Estimands: the mean difference in the flagged share, catch first minus catch last (H1), its interaction with question position (H2), the pledge effect (H3) and the catch-by-pledge interaction (H4).

## Data
Study 1: Amazon Mechanical Turk, fielded August 12, 2022, N = 4,810 respondents after exclusions (33670 respondent-question rows), 7 knowledge questions. Study 2: Lucid Marketplace, October 13-19, 2022, N = 6,121 (24484 rows), 5 knowledge questions. Both are opt-in convenience samples of US adults. Two pilots (Pilot 1 MTurk, N = 6,351; Pilot 2 Lucid, N = 6,905) randomly embedded the catch question inside the battery. Outcome is window-switching paradata, a proxy for lookups. Access: summary tables in the paper; replication data referenced but restricted to what is in the supplement for this reading.

## Methods
OLS linear probability models with question fixed effects (and question by pledge fixed effects), standard errors clustered by respondent. H2 adds a catch-first by question-order interaction scaled 0 to 1. H4 adds a catch-by-pledge interaction. A bias correction for window-switching error divides the flagged share minus the false-positive rate by the detection rate minus the false-positive rate, using a proxy false-positive rate from questions that cannot be looked up and an external detection rate (0.750). A secondary analysis uses the share of correct answers as outcome. Preregistered on AsPredicted; one-sided tests for H1 to H3, two-sided for H4.

## Assumptions (as stated or clearly required)
- Random assignment of catch position and pledge was implemented as planned
- Window-switching on knowledge items reflects lookups; false positive and detection rates are the same in all arms
- Respondents excluded or lost before the knowledge battery do not differ by arm
- Linear change of the effect in question order
- Observations independent across respondents

## Evaluation design
Two preregistered between-subject experiments (2 by 2 factorial: catch first or last, pledge or not), plus two earlier pilots with random within-battery placement used as motivation. Robustness: results with and without question fixed effects, bias-corrected effects, effect on correct answers.

## Key results (with numbers)
- H1: Study 1 flagged share 14.9% with catch last and 17.7% with catch first, effect 2.9 pp (s.e. = 0.8, p < 0.001); Study 2 5.5% versus 7.3%, effect 1.6 pp (s.e. = 0.5, p < 0.001)
- Bias-corrected: Study 1 from 18.0 to 21.9%, 3.8 pp; Study 2 from 5.2 to 7.3%, 1.9 pp
- Correct answers: increase about 0.8 pp in Study 1 and 1.8 pp in Study 2
- H2: predicted effect on first versus last question 3.2 versus 2.5 pp in Study 1 (difference 0.7, p = 0.223); 2.3 versus 1.2 pp in Study 2 (difference 1.1, p = 0.042)
- H3: pledge effect -3.8 pp (Study 1) and -3.4 pp (Study 2), both p < 0.001
- H4: effect of catch without pledge +3.4 (Study 1) and +2.9 (Study 2); with pledge +2.3 and +0.4; difference in effects -1.1 (s.e. 1.6, p = 0.498) and -2.6 (s.e. 0.9, p = 0.003)
- Pilots: Pilot 1 overall effect 0.004 (s.e. 0.005), Pilot 2 0.008 (s.e. 0.003)

## Stated limitations
- Window-switching is highly but not perfectly correlated with lookups (detects 70 to 80% of lookups, about 10% of switches have other reasons)
- Effect on correct answers is not expected to be one to one with lookups
- Differences between studies are probably noise; MTurk versus Lucid explanation is speculative
- Mechanism (inferred permission versus catching on) not tested directly

## Stated future work
- Test how catch questions change respondents' beliefs about researcher expectations
- Pretest catch and trap questions for unintended effects on the behavior they target
- Check whether other traps (attention checks) change later behavior

## Claims and support
- Catch question placed first increases flagged lookups | application (randomized experiment) | Table 1, SM-1
- Backfire effect shrinks but does not vanish across the battery | application, weak in Study 1 | Table 1, SM-2
- Pledge reduces lookups | application | Table 1, SM-3
- Pledge mitigates the backfire effect | application, significant in Study 2 only | Table 1, SM-4
- Bias-corrected effect is similar or larger | application with external inputs | SM-6
- Accuracy increase is consistent with a lookup effect | application, descriptive | SM-7

## Reader notes
[reader note] Text and table disagree on the H4 direction in Study 2: the main text says the catch question raised lookups by 2.9 pp when the pledge was present and 0.4 pp when absent, but Table 1 and SM-4 show +2.9 without pledge and +0.4 with pledge. The text is reversed.
[reader note] Several numbers differ between text, Table 1 and SM tables: pledge effect in Study 1 is -3.8 in Table 1 and -3.9 in the text; the bias-corrected Study 1 effect is 3.8 pp and 21% in the main text but 4.0 pp and 22% in SM-B.2, while SM-6 prints 0.038 and 0.214; Study 2 is 1.9 pp and 39% in the text, 2.0 pp and 42% in SM-B.2, 0.021 and 0.415 in SM-6; SM-B.2 quotes the uncorrected Study 1 effect as 3.0 pp and Study 2 as +29% versus 30% in the main text. Standard errors in H2 and H3 text (0.09, 0.07, 0.08, 0.05) are 10 times smaller than the table and SM (0.9, 0.7, 0.8, 0.5). Study 2 accuracy gain is 1.8 pp in the main text and 1.7 pp in SM-B.3, and the SM-B.3 flagged-share arithmetic (60.9 versus 61.6) does not give 0.8. In SM-A the Study 2 flow 13,096 minus 334 refusals is 12,762, not 12,752. These are P.reporting problems.
[reader note] The outcome is a proxy that may itself be affected by treatment. A respondent who looked up the catch item may keep switching windows out of habit or for non-lookup reasons, so a higher flag rate in the catch-first arm can be partly a change in P(flag | no lookup). The bias correction fixes P(flag | look) at 0.750 and the false-positive rate from unrelated items in all arms, and reports no standard error for corrected effects; a delta-method or bootstrap interval is needed and the 0.70 to 0.84 range from Graham (2023) should be propagated.
[reader note] Multiplicity: four hypotheses in two studies (eight primary tests) with one-sided tests for H1 to H3; the H2 Study 2 result (p = 0.042 one-sided) and the Study 1 versus Study 2 contrast in H4 would not survive Holm adjustment. The claim that the pledge mitigates the backfire effect rests on one study, and a difference between significant and non-significant estimates is not itself a test (Gelman and Stern 2006); the author does note the study difference is under two standard errors.
[reader note] Selection: Study 2 dropped 5,804 of 12,752 for failing an attention check (45.5%) and 701 quit before the battery; the inference holds for this screened, opt-in population only. Attrition before the knowledge battery by arm is not reported. Exclusions by prior window-switching are pre-treatment, which is fine.
[reader note] Ratio of accuracy effect to lookup effect (SM-B.3): treating catch position as an instrument for lookups, the Wald ratio is the accuracy gain per induced lookup. Derived here, not in the paper: with Study 2 gain of 1.8 pp over a flagged-share gain of 1.6 pp the ratio exceeds 1, which is above the 0.5 benchmark cited and hard to square with a bounded per-lookup gain unless lookups are underflagged or the catch question changes accuracy by another channel (exclusion restriction, Angrist, Imbens and Rubin 1996).
[reader note] Pilots are described as suggestive but show a mixed pattern (Pilot 1 overall 0.004, not distinguishable from zero); preregistered main studies are the sturdier evidence. A linear-in-order interaction for H2 is an untested functional form and has low power given the interaction standard errors.
