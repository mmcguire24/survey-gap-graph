---
paper_id: srm-v20i3-triggering-without-deceiving-an
doi: 10.18148/srm/2026.v20i3.8551
title: Triggering without Deceiving—An Attempt at Designing a Non-Deceptive Male Identity Threat Treatment
authors: ["Selina Hofstetter", "Anna M. Wilke", "Tinghua Yu"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8551/7951
source_version: publisher version (published version, CC BY 4.0)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary information (Tables A2-A7, Figures A1-A2, sections C and D)", "figure axis labels garbled; point estimates and confidence intervals not readable, only some p-values", "regression equation partly garbled"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a non-deceptive treatment (truthful negative feedback on a gender-connoted reasoning task linked to economic success) induce male identity threat, and does it change gender identity importance and out-group attitudes?

## Setup and estimand
Randomized survey experiment. Treatment: truthful feedback on a logical reasoning question after an introductory screen linking men, investment banking and logic; control: no feedback. Estimand: average treatment effect of negative feedback among men who answered wrong or left blank (N = 413), in control-group SD units, on importance of being a man to identity (first stage) and on feeling thermometers toward transgender people, ethnic in- and out-groups and partisan in- and out-groups.

## Data
The American Social Survey wave 11 (TASS), AmeriSpeak probability panel, 1013 respondents, including N = 468 adult men (510 women also in sample, not analysed). Outcomes: feeling thermometers 0 to 100, one 5-point identity item. Data and replication materials on Dataverse (public); pre-analysis plan on OSF.

## Methods
Simple randomization to treatment or control; OLS with 13 pre-registered de-meaned covariates and treatment-by-covariate interactions (Lin 2013), heteroskedasticity-robust errors; exact p-values by randomization inference with 10,000 permutations under the sharp null; pre-registered one-tailed tests for some outcomes and two-tailed for gender identity and transgender warmth; four pre-registered subgroups; chained-equations imputation (mice) for missingness.

## Assumptions (as stated or clearly required)
- Random assignment valid and treatment does not affect task performance (checked in Table A4)
- Incorrect-answer restriction is determined before treatment, so it does not condition on a post-treatment variable
- The single identity-importance item measures identity threat (first stage)
- Sharp null for randomization inference
- Missingness (at most 2%) ignorable for imputation
- Changed wording of pre- and post-treatment identity items does not affect the contrast

## Evaluation design
Covariate balance (Table A3), effect on correctness (Table A4), pre-test of task difficulty, results with and without covariates and without blank answers (supplement), subgroup estimates, minimum detectable effects (Table A7).

## Key results (with numbers)
No evidence of a treatment effect on gender identity strength among all 413 men with wrong or no answer, nor in four pre-registered subgroups (White men n = 267, Republican men n = 163, gender-conservative men n = 283, strong gender-identity men n = 251). No evidence of effects on any downstream outcome (n = 336 for partisan warmth, 402 and 406 for ethnic in-/out-group, 413 for transgender). Randomization-inference p-values in the figures range from 0.316 to 0.973 for downstream outcomes and from 0.385 to 0.742 for the first stage. Almost 90% of men gave no or incorrect answers in pre-test. Detectable effects 0.235–0.272 control SD. Task performance correlated weakly negatively with identity strength. Missingness never above 2%.

## Stated limitations
- Low power; effects smaller than 0.235–0.272 SD cannot be excluded
- Single manipulation check; no measure of perceived threat or masculinity salience
- No explicit performance benchmark (average man or woman); task too difficult for truthful below-average feedback
- Logic/finance may not link closely to masculinity
- Pre-testing limited to task difficulty among few respondents
- Possible offsetting effects across men

## Stated future work
- Two-survey design: elicit performance distribution, then give truthful feedback on position
- Multiple tasks of varying difficulty
- Income feedback compared with average man or woman in industry
- Descriptive and qualitative research on masculinity dimensions, reference groups and performance
- Larger samples and additional manipulation checks

## Claims and support
No effect of treatment on gender identity importance | application | Fig. 1 and Table A5
No effect on downstream attitudes | application | Fig. 2
Assignment cannot affect task performance, so restriction to incorrect answers identifies the effect of negative feedback | argument | Section 1.1, Table A4
Study could detect 0.235–0.272 SD | application | Table A7 (supplement, not seen)
Null is consistent with manipulation failure, not evidence against social identity theory | argument | Discussion

## Reader notes
[reader note] Absence of evidence is not equivalence: no equivalence tests (TOST) or confidence-interval based bounds are discussed in the text; with the stated MDE the null region is wide.
[reader note] Several one-tailed outcome tests and subgroup analyses (five outcomes, five groups) have no stated multiplicity correction; since all results are null this inflates nothing in the headline but matters for any reported positive.
[reader note] Conditioning on a wrong or blank answer is legitimate because it precedes treatment, but the effect is then local to low performers; blanks (non-response) are pooled with errors.
[reader note] Pre- and post-treatment identity items differ in wording; the footnote argument holds for the contrast but not for covariate adjustment on the pre-treatment item as a close proxy.
[reader note] Imputation by mice of at most 2% missing, with treatment status presumably in the model, is unlikely to matter; with n near 400 the Lin estimator with 13 covariates plus interactions uses many parameters, and HC standard errors may undercover (Lin 2013 discusses HC2/HC3).
[reader note] Figure axis labels are garbled in the text extraction; mapping of p-values to individual outcomes was not recoverable.
[reader note] The first-stage null makes an IV-style Wald ratio for downstream effects uninformative (weak first stage); Anderson-Rubin intervals would be the valid way to bound the effect of threat itself.
