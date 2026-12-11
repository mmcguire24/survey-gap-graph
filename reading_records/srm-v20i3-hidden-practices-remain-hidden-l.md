---
paper_id: srm-v20i3-hidden-practices-remain-hidden-l
doi: 10.18148/srm/2026.v20i3.8532
title: Hidden Practices Remain Hidden? Lessons from a Failed Attempt to Measure Purchasing Sexual Services Using the Item Count Technique
authors: ["Carmen M. Leon", "Eva Aizpurua"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8532/7988
source_version: publisher version (Survey Research Methods, open access, CC BY)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Appendices A-F (sample quotas, exact item wording, expected prevalence of control items, Poisson tables, complete-case sensitivity Table 3A, distribution of counts) are referenced but not in the text file", "Online supplementary material not seen"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does an item count technique (list experiment) give a higher estimate of the prevalence of purchasing sexual services in Spain than a direct question, and why does it fail if it does not?

## Setup and estimand
Respondents are randomly assigned to a control list of three neutral statements or the same list plus the sensitive statement 'I have paid for sex'. Prevalence is the treatment minus control difference in mean counts. A direct yes/no question (with a prefer-not-to-answer option), asked before the list, serves as comparison. A combined list-direct estimator and diagnostics for design effects and placebo checks are also used.

## Data
Online survey on the Netquest opt-in panel in Spain, 21 to 24 February 2022, quotas for gender, age and habitat size; 62% of invited panelists completed; N = 1603 residents (52% women), age 18 to 88; control n = 776, treatment n = 827; up to 93 items, median completion time 18.3 min. Microdata access not stated in the text (supplementary material is referenced).

## Methods
Randomised list experiment with three control items (beer in last 30 days, video-on-demand subscription in last 6 months, credit card stolen in last 12 months); t test of mean counts; separate analysis by gender; Poisson regression of count on condition and gender with 20 multiple imputations (fully conditional specification) plus complete-case check; combinedListDirect estimator and ict.test design-effect test from the R package list (Bonferroni corrected); placebo-style comparison of treatment-control differences within direct-question answer groups.

## Assumptions (as stated or clearly required)
- Random assignment to arms
- No design effect: adding the sensitive item does not change answers to control items
- No liars: respondents who have the behaviour include the item in their count
- Direct 'yes' answers are not false positives (needed for the combined estimator)
- Missing data are missing completely at random given observed covariates (Little's test)
- Ceiling and floor effects are limited

## Evaluation design
Single two-arm experiment; ICT estimates compared with the direct-question prevalence overall and by gender; internal diagnostics of ICT assumptions. No replication, no experimental variation in list length or question order, no external benchmark.

## Key results (with numbers)
- Direct question: 10% report having paid for sex; 20% of men versus 1% of women (chi2 = 176.13, df = 2, p <= 0.001, V = 0.33); prefer not to answer 3% of men versus 1% of women.
- ICT: no significant difference in mean counts between arms (t = 1.59, df = 1600.03, p = 0.113). Men: 1.20 (SD = 0.81) in control, 1.18 (SD = 0.91) in treatment. Women: 1.06 (SD = 0.78) control, 0.97 (SD = 0.83) treatment. Implied prevalence 0% for both.
- Combined list-direct estimate: -0.012 (SE = 0.04).
- Expected treatment mean increase if ICT matched DQ: approximately 0.195 for men (observed decrease of 0.02) and approximately 0.007 for women (observed decrease of 0.09).
- Design-effect test: Bonferroni-corrected p = 0.013.
- Among DQ 'yes' (n = 157) the treatment-control difference is 0.52 (SE = 0.14, p < 0.001) against an expected value of about 1; among DQ 'no' (n = 1413) it is -0.12 (SE = 0.04, p = 0.005) against an expected value near zero.
- Poisson: women IRR = 0.82 (SE = 0.04, p < 0.001); treatment IRR = 0.95 (SE = 0.04, p = 0.190).
- Control list: mean count M = 1.10; 21-28% of respondents select zero items.
- Gender is the only significant imbalance between arms (chi2 = 6.42, df = 1, p = 0.011).

## Stated limitations
- Three-item control list with low variability (floor effect) and no mutually exclusive items
- Low statistical efficiency of ICT for a low-prevalence behaviour
- DQ always preceded the ICT, so order effects are possible
- Late placement in a long questionnaire (satisficing)
- Unfamiliar format with no explanation given to respondents
- Opt-in online panel; no probability sample

## Stated future work
- Administer DQ and ICT to independent samples or counterbalance order
- Place ICT earlier in the questionnaire
- Pretest control lists (cognitive interviews, pilots); use four or five control items; consider double-list experiments and a placebo item with known prevalence
- Test in probability-based samples

## Claims and support
- ICT failed to give a plausible (positive, DQ-consistent) prevalence | application | Sections 4.3, estimates -0.012 and treatment means below control
- Adding the sensitive item changed answers to control items (design effect) | application | ict.test, Bonferroni p = 0.013, and DQ-'no' placebo difference of -0.12
- Even self-admitted purchasers only partially included the item in the ICT | application | placebo difference of 0.52 versus expected 1
- Failure is due to short low-variance control list, low efficiency, order, satisficing, unfamiliar format, opt-in panel | argument | Discussion; no design variation to separate these
- Placebo items, routine DQ plus ICT and double-list designs would improve ICT | citation | Aronow et al. 2015, Riambau and Ostwald 2021, Glynn 2013

## Reader notes
[reader note] The paper offers six candidate explanations but the single design cannot separate them. Two are directly testable with the paper's own diagnostics: a design effect (-0.12 among DQ-no) and incomplete disclosure (0.52 among DQ-yes).
[reader note] Ceiling avoidance can only remove the sensitive item's contribution for purchasers whose control count is already 3. If credit-card theft is rare this cannot account for the shortfall from 1 to 0.52 among DQ-yes; the shortfall needs misreporting or satisficing, not just limited variability. The Appendix F distribution is needed to quantify this.
[reader note] Derived by me, not in the paper: weighting the two placebo differences by the DQ group sizes (157 'yes', 1413 'no') gives a pooled difference of about -0.06 per respondent on the 1603 base, more negative than the combined estimate of -0.012; the gap must come from how the 33 prefer-not-to-answer or missing DQ cases and the weighting are handled, which the text does not explain.
[reader note] The 'no liars' and 'no design effect' assumptions (Imai 2011; Blair and Imai 2012) and the combined estimator (Aronow et al. 2015) require DQ 'yes' answers to be truthful and DQ 'no' respondents to have true count differences of zero. The two placebo results violate exactly these; the paper nonetheless reports -0.012 as a prevalence, which is uninterpretable under the violations and should be treated as a diagnostic, not an estimate.
[reader note] The design-effect test is a Bonferroni-corrected test of inequality constraints on the count distributions; its size under gender-imbalanced arms (p = 0.011 for gender) and its power for a design effect of about 0.12 on a three-item list are not examined.
[reader note] Section 3.3 says the Poisson model has only condition and gender as predictors, yet income (22% missing), political orientation, religiosity and the DQ variable are multiply imputed; the role of those variables in the analysis model is not stated. Little's test is described as MCAR given covariates, which is not what the test examines. Poisson regression on a bounded count (0 to 3 or 4) with SD below the mean is conservative and a test on the difference in means is already reported.
[reader note] The gender imbalance (45% versus 52% men) is the sole significant balance test out of about nine; one p of 0.011 among nine tests is not strong evidence of failed randomisation, and because men and women differ little in control means (1.20 versus 1.06), it cannot explain the negative difference.
[reader note] The reported placebo p = 0.005 with difference -0.12 and SE = 0.04 implies z about 3 (p near 0.003); this is small rounding but worth checking.
[reader note] The sample is an opt-in quota panel; no weights are used and no design-effect or variance inflation for quota/nonprobability selection is reported, so all SEs assume simple random assignment within a convenience sample (internal validity only).
