---
paper_id: srm-v20i3-male-librarians-cause-more-confu
doi: 10.18148/srm/2026.v20i3.8579
title: Male Librarians Cause More Confusion than Female Engineers: Evidence on the Difficulties in Correctly Assessing the Gender Composition of Occupations from a Survey Experiment
authors: ["Lena Hipp", "Sandra Leumann"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8579/7949
source_version: publisher version (Survey Research Methods, open access, CC BY)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-7 are not in the text (only captions and axis labels): the point estimates and confidence intervals of Fig. 4, 6 and 7 and the occupation-level means of Fig. 5 were not seen", "No appendix, preregistration or occupation list beyond the examples named in the text"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Why did a preregistered factorial survey experiment find no penalty in perceived dating desirability for people in gender-atypical occupations, and does a failed manipulation (respondents misreading the occupation's gender composition) explain the null?

## Setup and estimand
Intended estimand: causal effect of working in a gender-atypical occupation on the perceived dating desirability of an opposite-sex vignette person. Treatment is defined from official occupational gender composition (more than 70% or less than 30% women). Because the effect runs through the respondent perceiving the occupation as typed, the authors say the design identifies only an intent-to-treat effect of assignment, not the effect of perceived typing.

## Data
Factorial survey experiment run in 2019-2020 by a commercial company on a nonprobability opt-in panel with quotas for gender, age and education. Vignette universe of 96 conditions per age group (gender 2, financial situation 2, attractiveness 2, place of birth 2, occupational gender composition 2, status 3); a D-efficient sample of 60 vignettes in 12 decks; 60 occupations. Each respondent rated five vignettes plus an unused anchor. Outcome: 0-100 slider. Manipulation check: respondent estimates the share of women or men in the shown occupation. Achieved N = 657 versus 1200 planned. Reported analysis Ns vary: 650 (Fig. 5), 611 (Figs. 6-7), 697 women and 889 men vignette ratings (Fig. 4). Access level: proprietary panel data; not stated as public in the text.

## Methods
OLS of perceived desirability on a gender-typical dummy with vignette controls and respondent-clustered standard errors, separately by respondent and vignette gender, using actual (external statistics) versus perceived (respondent estimate at least 70%) typing. Linear probability models of correct classification of the occupation's gender composition on respondent, vignette and quality (speeding, straightlining) covariates, separately for female- and male-dominated occupations. Two attention checks screened out respondents.

## Assumptions (as stated or clearly required)
- Gender composition from 4-digit official statistics applies to the specific 5-digit job titles shown
- Random assignment of vignettes to decks (but occupations only partly randomized within decks)
- Perceived typing is measured accurately by a single end-of-survey estimate
- Respondent estimates in the check reflect perceptions at the time of rating

## Evaluation design
Post-hoc diagnosis of a null: compare effects using actual versus perceived typing, tabulate share of correct classifications by 70% and 60% thresholds, and regress correct classification on status, vignette gender, education and quality indicators; no simulation or power calculation.

## Key results (with numbers)
- Effect of a gender-typical occupation on perceived dating desirability is close to zero with wide 95% confidence intervals
- Around 40% of ratings (1337 out of 3250 across 60 occupations) did not match the 70% classification, and around 25% with a 60% threshold
- Correct classification of male-dominated occupations about 70% (n = 1138), female-dominated only about 50% (n = 775); with the 60% threshold approximately 85% and 63%
- Higher education raised correct classification by 13-20 percentage points
- Medium- and high-status female-dominated occupations misclassified more than low-status ones by approximately 25 percentage points
- Accuracy for female-dominated occupations higher with a female vignette person (a 13-percentage-point difference)
- Speeding (under 5 min; median 11.57 min) lowered correct classification; straightlining only n = 7
- Using perceived rather than actual typing gives a pattern closer to the other project studies, but still imprecise

## Stated limitations
- Achieved N = 657 versus 1200 planned, reducing power
- Occupation partly confounded with vignette gender because of the deck design
- Gender composition known only at the 4-digit level while job titles are 5-digit
- Many occupations per cell raise heterogeneity in perceived typing
- Mechanism (status associated with masculinity) not identified causally
- Residual satisficing despite attention checks

## Stated future work
- Use fewer, clearly typed occupations or stylized designs
- Distinguish assigned from perceived treatment and validate operationalization of sex-typing
- Check treatments are strong and consistently perceived across subgroups, beyond pretesting

## Claims and support
No dating penalty for gender-atypical occupations in the FSE | application | Sec. 4.1, Fig. 4
Respondents often misperceive occupational gender composition | application | Sec. 4.2, Fig. 5
Misperception is systematic (female-dominated, medium/high status, male vignette) not random | application | Sec. 5.2, Figs. 6-7
Misperception attenuated the average treatment effect and explains the null | argument | Secs. 4.2, 6; no formal attenuation calculation
Design features (many occupations per cell, partial confounding, low N) further weakened the signal | argument | Sec. 5.3
The design identifies an intent-to-treat effect | argument | Sec. 2 and Sec. 6

## Reader notes
[reader note] The null is called an absence of evidence, yet no equivalence test or minimum detectable effect is reported; the width of the interval is described only in words, so a TOST or MDE would show what effect sizes are excluded (Lakens 2017).
[reader note] The claim that misperception attenuates the effect is not tested. Under one-sided noncompliance, ITT = compliance share times effect on compliers (Angrist-Imbens-Rubin), so the perceived-typing contrast is an IV problem; the perceived-typing regression in Fig. 4 is not randomized and is confounded by respondent traits (education predicts classification), so it is not a valid complier analysis.
[reader note] Perception was measured after rating, in a design where the gender reference in the question was randomized; this may differ from what respondents thought during rating, and the check is itself noisy (respondent estimates versus a threshold at 70%).
[reader note] Counts do not reconcile cleanly: 3250 ratings at N = 650 implies five per respondent, 3055 assessments at N = 611 in Figs. 6-7, achieved N = 657 elsewhere; the 1337 mismatches out of 3250 differ from what 1138 and 775 correct out of 1500 and 1555 would imply. The 70% correct for male-dominated is also not equal to 1138 of 1500. The sample sizes in Fig. 4 (697 and 889) are not explained. Several analysis samples without a flow description.
[reader note] Treatment defined by a threshold on a 4-digit aggregate: the classification error is a known measurement-error-in-treatment problem; the binary dummy with misclassified treatment attenuates toward zero but can also be bounded (Manski; Kreider et al. 2012 for misreported binary regressors).
[reader note] Many hypotheses (four respondent-vignette gender subgroups, two typing definitions, many covariates in Fig. 6) with no multiplicity control; the subgroup differences in Fig. 6-7 are exploratory.
[reader note] Clustering is at the respondent level, but occupation-level clustering (60 occupations, at least 47 raters each) is ignored; occupation-level effects and respondent-by-occupation crossed random effects would be appropriate and likely widen intervals.
[reader note] Opt-in panel with quotas: effects are internal to the sample; the null cannot be generalized, and screening out 113 and 88 respondents by attention checks after treatment exposure is post-randomization selection if failure rates differ by arm.
