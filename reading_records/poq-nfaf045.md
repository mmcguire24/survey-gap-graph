---
paper_id: poq-nfaf045
doi: 10.1093/poq/nfaf045
title: Susceptibility to Moral Arguments Among Liberals and Conservatives
authors: ["Fredrik Jansson", "Pontus Strimling"]
journal: POQ
date: 2025-Fall
source_url: https://europepmc.org/article/PMC/12695052
source_version: publisher version (open access via PMC, hybrid)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material sections A to G (item-level results, power calculations, attention-check sensitivity, protocol) not in the text file", "Figures 1 and 2 not visible, only captions and the numbers quoted in the text", "Table 2 and 3 layout flattened by extraction; column assignment inferred from the caption and text"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do moral arguments rooted in individualizing foundations (care, fairness) or binding foundations (loyalty, authority, purity) change stated opinions, and does susceptibility differ by political ideology and by respondents' own foundation endorsement?

## Setup and estimand
- Pretest-posttest control-group experiment: opinion on nine moral stances measured on a -100 to 100 scale, then re-measured one week later after random assignment to control, binding arguments or individualizing arguments (all arguments push toward more agreement).
- Outcome: per-respondent average change over the nine stances. Estimands are arm contrasts against control, overall and by ideology (liberal vs conservative, and a -3 to 3 scale), plus association of change with Moral Foundations Questionnaire scores within each arm.
- Hypothesis H: both groups respond to individualizing arguments, only conservatives to binding arguments, with sub-hypotheses H1, H2 (a, b, with (i) and (ii)), H3.

## Data
Amazon Mechanical Turk, United States only, February-March 2018 (200 participants) and April-May 2018 (1,000 participants). Prescreening for ideology, all conservatives and moderates plus 56 percent of liberals invited. 859 offered the first survey, 795 accepted, 466 completed the second, 375 retained after two attention checks. Final sample 55 percent women, mean age 38 years. Individual data are not in the text; access level: aggregate only (supplementary tables).

## Methods
- Welch two-sample t-tests of arm versus control within ideology groups, with Cohen's d.
- OLS of average change on condition, ideology (dichotomous or -3 to 3 scale) and their interaction; separate OLS within each arm on ideology plus individualizing and binding MFQ scores (0-5).
- Posttreatment-bias check: one-way ANOVA of MFQ scores across arms. Nested-model F test for adding ideology.

## Assumptions (as stated or clearly required)
- Random assignment to arm yields comparable groups, also after exclusions by attention checks and loss between waves
- The 9-item average is a meaningful composite although items differ in effects; -100 to 100 scale treated as interval
- Arguments labelled individualizing or binding differ only in moral foundation (length matched, average difference 9 percent)
- No carryover from the first measurement to the second beyond what the control arm captures
- MFQ measured after treatment is unaffected by treatment (checked by ANOVA)
- Linear model with normal-theory inference is adequate

## Evaluation design
Single randomized experiment, no simulation. Tests are two-sided Welch t-tests and OLS t-tests; power is reported as a range from supplementary calculations. Robustness: repeating analyses without attention-check exclusions, excluding three item arguments with unexpected signs, and controlling for initial opinions (all in supplement).

## Key results (with numbers)
- Mean change (SD) for conservatives: -3.5 (16.3) control, 4.5 (19.7) binding, 5.7 (17.7) individualizing; for liberals: -3.3 (17.2), -5.5 (19.4), 5.6 (17.5).
- Conservatives vs control: binding t(106.1) = 2.32, p = 0.022, d = 0.44; individualizing t(102.6) = 2.77, p = 0.007, d = 0.54.
- Liberals: individualizing t(95.5) = 2.53, p = 0.013, d = 0.51; individualizing vs binding t(93.2)= 2.98, p = 0.004, d = 0.60; binding vs control t(90.1) = -0.59, p = 0.56, d = -0.12.
- Binding effect larger for conservatives than liberals: t(98.7) = 2.59, p = 0.011, d = 0.51. Individualizing vs binding for conservatives t(107.9) = 0.34, p = 0.73, d = 0.06.
- Nominal-ideology OLS: binding x conservative beta = 10.3, t(302) = 2.01, p = 0.045; individualizing beta = 8.8, t(302) = 2.43, p = 0.016.
- Table 2 (scale ideology): individualizing args 7.56 ± 2.27 (<0.001), binding args 3.07 ± 2.29 (0.180), binding x conservative 3.23 ± 1.27 (0.011); adjusted R2 0.024 without and 0.046 with ideology; adding ideology F(3,369) = 3.78, p = 0.010.
- Table 3: in the binding arm binding score 6.92 ± 2.73 (0.013) and individualizing score -7.77 ± 3.24 (0.018); in the individualizing arm individualizing score 10.70 ± 2.39 (<0.001); control arm all near zero, F-statistic 0.07 (0.976).
- Mean individualizing vs binding MFQ scores: 3.7 versus 1.8 liberals, 3.5 versus 2.6 moderates, 3.2 versus 2.9 conservatives. MFQ not different across arms: F(2,364) = 1.2, p = 0.302 and F(2,367) = 0.13, p = 0.883.
- Power of the tests ranges from 0.63 to 0.88. Excluding three items with unexpected binding effects raises adjusted R-squared from 0.050 to 0.071.

## Stated limitations
- MTurk demographic skew, US only, replication elsewhere needed
- Order of measures and treatments may induce priming; MFQ placed last risks posttreatment bias
- Composite outcome hides item-level contributions; three items move in unexpected directions
- Small effects (about five points on the scale); persistence beyond immediate effect not studied
- Causal direction between foundation support and ideology cannot be separated
- Argument construction and validation limited by resources

## Stated future work
- Replicate in other settings and countries
- Study persistence and internalization of changed opinions
- Vary the sender of the arguments
- Larger samples to estimate item-by-argument interactions

## Claims and support
- Individualizing arguments raise agreement for both liberals and conservatives | application | Welch t-tests and OLS in Results, Table 2
- Binding arguments raise agreement among conservatives but not liberals | application | Welch tests, interaction beta = 10.3, Table 2 interaction
- Susceptibility follows own foundation endorsement beyond ideology | application | Table 3 within-arm regressions
- MFQ is unaffected by treatment | application | one-way ANOVA across arms
- Results provide a mechanism for liberal-direction population opinion change | argument | Discussion, citing aggregate studies
- Composite design makes the test conservative and does not raise Type I error | argument | Discussion

## Reader notes
- [reader note] About a dozen hypothesis tests are reported (H1a-c, H2a(i)-(ii), H2b(i)-(ii), H3a-b, plus extras) with no multiplicity control; several key p-values are 0.045, 0.022, 0.016, 0.013 and would not all survive Holm or Bonferroni adjustment across the family.
- [reader note] Analysis sample is post-randomization: random assignment occurred at the second survey, but only 466 of 795 completed it and 375 passed attention checks that include MFQ-embedded items measured after treatment. Differential loss by arm is not reported. Table 3 Ns (125, 113, 125) sum to 363, not 375 (derived), and the ANOVA denominators (364 and 367) imply yet other counts, so the text and tables are not mutually consistent.
- [reader note] Table 3 reports adjusted R2 for only two of three arms, Table 2 reports the individualizing x conservative term as -0.00 without a standard error, and the text states the dichotomous model df as 302 although the dichotomous liberals plus conservatives subset is not given a count. These are reporting problems.
- [reader note] The null for binding arguments on liberals (p = 0.56) is treated as evidence of no effect; with the stated SDs and roughly 45 per cell (derived from Welch df) the confidence interval is wide and an equivalence test (TOST) is needed. Difference between significant and nonsignificant is not itself significant (Gelman and Stern 2006); the formal contrast is the interaction test, p = 0.011 for the binding-by-ideology comparison.
- [reader note] The control arm moves -3.5 and -3.3 on average, while treatments push in one direction; there is no counterbalancing of argument direction, so acquiescence or demand effects of reading any argument cannot be separated from foundation matching. The individualizing and binding arms differ from control and from each other only in text; the argument content is also confounded with stance-specific wording since only one argument per foundation per item exists (stimulus sampling, Judd, Westfall and Kenny 2012), so inference is to these arguments, not to foundations.
- [reader note] Table 3 regresses change on both MFQ scores measured after treatment within arm; if treatment alters MFQ responses for some respondents the coefficients are conditional on a post-treatment variable (Montgomery, Nyhan and Torres 2018). The ANOVA on arm means has limited power to rule out heterogeneous effects. The large negative intercept in the individualizing arm (-38.26) shows extrapolation far from the data.
- [reader note] Treating the -100 to 100 single item as cardinal and averaging nine heterogeneous items assumes comparable scale use; the SD per item of 48 versus 18 for the composite suggests substantial item noise. MTurk opt-in sample with ideology-driven selection into the full survey: effects are internal to the sample, not population effects.
