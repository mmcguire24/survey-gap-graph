---
paper_id: jssam-smag041
doi: 10.1093/jssam/smag041
title: An Experimental Assessment of Sex Differences in Mode-Induced Social Desirability Bias
authors: ["Patrick Sturgis", "Jouni Kuha"]
journal: JSSAM
date: 2026-11
source_url: https://osf.io/p6wr8/download
source_version: submitted version (preprint on SocArXiv/OSF), CC BY-NC-ND; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-3 are only partly legible as extracted text (axis labels and a few point estimates); per-outcome estimates in Figure 2 and Figure 3 could not be read", "Appendices A and B (item wording, per-outcome charts) and the online appendix with full regression tables are not in the text file", "Pre-registration and replication code not inspected"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does randomised assignment to telephone (CATI) rather than web (CAWI) interviewing change reported answers on socially desirable and undesirable items, and does the size of that mode effect differ between men and women?

## Setup and estimand
Panel members were randomly assigned to CATI or CAWI. For each of 13 outcomes (7 positively and 6 negatively valenced) a linear model with mode, sex, a mode-by-sex interaction and covariates is fitted. The estimand is the average effect of mode on the outcome, overall and by sex, with the mode-by-sex interaction as the difference in effects. Under the 'more is better' rule, higher reports of undesirable and lower reports of desirable behaviour are taken as more accurate, so no criterion measure is used.

## Data
NatCen online probability panel (UK, address-based sample from the Postcode Address File), members with a telephone number; 6745 invited; fieldwork 1st to 28th May 2025; 3,745 assigned to CATI and 3000 to CAWI; 1207 CATI and 1,745 CAWI completes. Outcomes binary or ordinal (ordinal rescaled to 0-1). Public: data and code reported to be at a GitHub replication repository (access not checked).

## Methods
Linear regression (linear probability for binary outcomes) with covariates age, education, ethnic group, internet use frequency, party identification, relationship status, housing tenure, household type and children in household; weights for panel recruitment nonresponse, attrition and calibration; Wald tests and 95% intervals. Hypotheses H1 and H2 use the mode coefficient from main-effects models; H3 uses the interaction coefficient. A placebo test applies the same approach to 12 leisure activities.

## Assumptions (as stated or clearly required)
- After conditioning on covariates, mode assignment is as good as random (adjusts for differential nonresponse by mode)
- Linear mean function with a single constant mode effect per sex
- 'More is better' rule: higher reports of undesirable behaviour are more accurate
- Aural versus visual presentation does not itself change answers (checked only by the placebo test)
- Ordinal outcomes can be min-max rescaled and compared across outcome types

## Evaluation design
Randomised two-arm mode experiment, 13 outcome regressions with and without a sex interaction, forest plot of effects, and a placebo test on 12 non-sensitive leisure items.

## Key results (with numbers)
- Cooperation rate 32% for CATI and 58% for CAWI; mean interview length 22.6 minutes (CATI) versus 10.7 minutes (CAWI).
- General health: main effect 0.035 on a 0-1 scale (p<0.001); interaction p = 0.078; text gives 0.52 for women and .018 for men while Figure 1 labels 0.052 and 0.018.
- Eight of the thirteen outcomes (61%) show significant mode effects in the full sample; all seven positive outcomes and one negative outcome (PGSI above zero).
- Significant sex-by-mode interactions on four out of thirteen outcomes (30%); three with larger effect for women, voluntary work larger for men.
- On 11 out of 13 outcomes the direction of the effect is larger for women.
- Placebo test: no significant CATI-CAWI difference on all but one of 12 leisure activities (shopping).

## Stated limitations
- Differences may reflect differential sample composition despite randomisation and covariate adjustment
- Aural versus visual format of CATI may drive some or all of the differences
- Negative-valence item domain is narrow, so asymmetry between positive and negative items may be an item-selection artefact
- Sex-by-mode hypothesis H3 was not pre-registered
- Low power for interaction tests (about 0.3-0.4 at p<0.05 and about 0.5 at p<0.1 for an effect of around six percentage points)

## Stated future work
- Broaden negative items and use external benchmarks or validated indirect techniques
- Extend heterogeneity to age, education, ethnicity and interviewer-respondent concordance
- Replicate with pre-specified tests and larger topic-diverse item sets

## Claims and support
CATI inflates positively valenced reports relative to CAWI (H1) | application | 13-outcome regressions, Figure 2
CATI suppresses negatively valenced reports (H2) | application | only one of six negative outcomes significant; Figure 2
Women show larger mode-induced SDB than men (H3) | application | interaction tests at p<0.1, four of 13 significant
Effects are due to SDB and not selection or measurement artefacts | application | placebo test on 12 leisure items, Figure 3
Mode assignment is as good as random after covariate adjustment so effects are causal | argument | Section 3
Online self-completion is superior for normatively valenced items | argument | Discussion, relies on 'more is better'

## Reader notes
[reader note] Equation (1) is written with a CATI dummy, but the text defines it as a CAWI dummy and Equation (2) calls the ATE that of CAWI rather than CATI while figures plot CAWI -> CATI. With Male = 1, the mode effect for women is the mode coefficient and for men is that plus the interaction, the reverse of Equation (2). Sign and group labelling should be reported consistently (P.reporting).
[reader note] General health text gives 0.52 for women but Figure 1 shows 0.052; 0.52 on a 0-1 scale is implausible and the statement 'more than twice as large' fits 0.052 versus 0.018 only loosely (it is about 2.9 times, my own computation). The interaction p = 0.078 is described as significant only because the threshold was moved to p<0.1.
[reader note] Multiplicity: 13 outcomes times main and interaction tests, plus 12 placebo tests, with no FWER or FDR control (Holm, Benjamini-Hochberg). At the 0.1 level about 1.3 of 13 interaction tests would be significant by chance (my own computation), against four observed, and one is in the opposite direction; the evidence for H3 is thin. H3 was added after the pre-registration.
[reader note] The discussion says H2 is supported, but only one of six negative outcomes differs, and the 'more is better' rule means a null on negative items is not evidence of no SDB. Non-significant interaction tests at low power are also read as direction-of-effect evidence ('11 of 13'); a sign test across outcomes would need independence the outcomes lack.
[reader note] Nonresponse differs sharply by arm (32% versus 58% cooperation). Randomisation holds only at issuance; conditioning on respondents gives selection on observables (ignorability given the listed covariates). Because no mode-specific nonresponse model is shown, a bounds analysis (Lee 2009 trimming, or Manski bounds) would show how much of the effect could be selection. Using weights and covariates together without design-based variance (clustering, weight variability) may understate standard errors.
[reader note] The placebo test is a weak check: with 12 items and a non-equivalence design, finding few significant results is not evidence of no selection or format effect; an equivalence test (TOST) with stated margins would be appropriate. The aural versus visual confound and interviewer presence cannot be separated by a CATI/CAWI contrast, so 'interviewer-induced' is not identified from this design.
[reader note] Linear probability models with min-max rescaled ordinal items treat ordinal categories as cardinal; effects on a 0-1 scale across different outcome types are not strictly comparable. Contrasting mean-scale effects between sexes can also reflect baseline differences in prevalence.
