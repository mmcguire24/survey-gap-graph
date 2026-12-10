---
paper_id: poq-nfad034
doi: 10.1093/poq/nfad034
title: Privacy Attitudes toward Mouse-Tracking Paradata Collection
authors: ["Felix Henninger", "Pascal J. Kieslich", "Amanda Fern\u00e1ndez-Fontelo", "Sonja Greven", "Frauke Kreuter"]
journal: POQ
date: 2023
source_url: https://osf.io/6weqx/download
source_version: author submitted manuscript (preprint dated March 15, 2022), CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1 and 2 (only captions seen)", "online appendix on OSF (ordinal models, interactions, doubly hypothetical item)", "footnote 5 interaction analyses reported only in words"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does mentioning mouse-tracking in a survey consent lower willingness to participate, does a separate opt-in versus joint consent change how many people give both survey participation and mouse data, and does stating a purpose raise consent?

## Setup and estimand
Vignette experiment on a hypothetical 15-minute online questionnaire. Two crossed factors: consent structure (mouse-tracking part of the overall consent, conditions 1-5, versus a separate later opt-in, conditions 6-10) and stated purpose (none, generic science, understanding responses, improving the survey, both). Outcomes: willingness to participate on a 0-10 scale and its dichotomization above the midpoint. Estimands are arm contrasts in mean willingness and in log odds of assent.

## Data
Online panel run by Respondi ag, July 2019, 1504 recruited, 1498 analysed after dropping three repeat and three incomplete cases; German public aged 18 to 69 (750 female, 748 male, M = 44.3, SD = 14.3). Opt-in panel, nonprobability. Anonymised data and code on OSF (public).

## Methods
Linear regression on the 0-10 response and logistic regression on the response dichotomized at the scale midpoint, with contrast-coded condition predictors. Purpose contrasts are run separately within each consent structure. For the separate-consent arm, mouse-tracking willingness is analysed only among those willing to take part in the survey. Ordinal models and gender/age interactions are in the appendix.

## Assumptions (as stated or clearly required)
- Random assignment to the ten conditions
- Stated willingness in a hypothetical scenario reflects real consent behavior
- Response above the midpoint is a sensible proxy for assent
- The 0-10 scale is treated as interval in linear models
- Panel members are informative about the German public

## Evaluation design
Between-subject randomized vignette experiment, ten cells, approx 150 per cell implied by total n (not stated). Significance tests per contrast without stated multiplicity control. Replication of main result with ordinal models in appendix.

## Key results (with numbers)
- Willingness to participate was lower when mouse-tracking was in the vignette (M = 7.22, SD = 3.17) than when not mentioned (M = 8.36, SD = 2.32), b = 1.14, 95% CI = [0.85, 1.42], t(1496) = 7.94, p < .001.
- Dichotomized assent: 86% without mouse-tracking versus 75% with it, log odds change = 0.73, 95% CI = [0.46, 1.00], z = 5.41, p < .001.
- Separate arm: among the 86% willing to take part, mouse-tracking willingness averaged 7.03 (SD = 3.18) and 72% assented; overall share willing to do both was 62%, lower than the 75% in the joint arm, log odds change = -0.60, 95% CI = [-0.83, -0.37], z = -5.30, p < .001.
- Joint arm purposes (Table 2): no reason vs any b = -0.31, p = .289; vague vs specific b = -0.18, p = .554; one vs both b = 0.17, p = .593; understanding vs improving b = -0.73, 95% CI [-1.45, -0.01], p = .047.
- Separate arm purposes (Table 3): no reason vs any b = -0.65, 95% CI [-1.26, -0.04], p = .037; vague vs specific b = -0.56, p = .083 (logistic p = .050); other contrasts non-significant.
- Stated purposes gave no benefit and sometimes reduced willingness.

## Stated limitations
- Vignette study: unclear whether results hold in a real survey, especially with incentives forgone
- Mapping from continuous willingness to a binary decision and the cut-off are uncertain, so absolute consent rates should be read with caution
- Purposes tested may have been unpersuasive; tailored explanations not tested

## Stated future work
- Test study-specific, tailored justifications (Contextual Integrity)
- Client-side feature extraction or real-time processing that avoids storing raw mouse data

## Claims and support
Mentioning mouse-tracking lowers willingness to participate | application | Results, Figure 1
Joint consent yields more people giving both participation and mouse data than separate opt-in (75% vs 62%) | application | Results, Figure 2
Separate opt-in yields higher overall participation | application | Results
Explaining purposes does not raise and may lower consent | application | Tables 2 and 3
Consent structure should be chosen to match survey aims | argument | Discussion
Majority open to mouse-tracking in all conditions | application | Discussion

## Reader notes
[reader note] Roughly eight purpose contrasts per outcome type are tested in Tables 2 and 3 with no multiplicity correction; the two headline purpose effects (p = .047, p = .037) would not survive Holm or Bonferroni, and the text reads them as evidence of harm.
[reader note] The paper's hypotheses were one-sided for purposes (contrasts coded so positive agrees), yet two-sided p-values are reported; effects 'contrary to hypotheses' are interpreted with no pre-specified alternative.
[reader note] Text says only adding a specific reason was significant in the logistic model of Table 3, but the table shows p = .050 for that contrast, a borderline value with CI [-0.96, -0.01]; wording overstates.
[reader note] Null purpose results are read as 'no benefit' without equivalence tests or power statements; with roughly 150 per cell (derived, n/10) the CIs of about plus or minus 0.6 scale points cannot exclude modest benefits.
[reader note] The 62% overall rate is a product of 86% and 72% (derived: about 61.9%); its comparison with 75% uses cell sizes that are not reported and the test treats two different questions (joint willingness versus two-stage consent) as comparable constructs; the first-stage in the separate arm is a different vignette page, so the contrast conflates structure with sequential elicitation.
[reader note] Dichotomizing at the midpoint (assent if above 5) discards information and makes level claims ('majority open') threshold dependent; the authors acknowledge this but still report rates. Treating 0-10 as interval is the usual cardinal-scale assumption.
[reader note] Sample is an opt-in panel, accustomed to surveys, with a hypothetical 5 euro incentive; generalization to probability samples and real nonresponse (Groves leverage-saliency type heterogeneity) is untested, and the real consequence, nonresponse bias in substantive estimates, is not examined.
[reader note] The abstract says explaining motivations 'in some cases reduced' willingness, but the effect sizes are small and sign-inconsistent between consent structures, consistent with noise.
