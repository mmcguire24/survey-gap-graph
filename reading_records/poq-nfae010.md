---
paper_id: poq-nfae010
doi: 10.1093/poq/nfae010
title: Public Reactions to Communication of Uncertainty: How Long-Term Benefits Can Outweigh Short-Term Costs
authors: ["Christine Stedtnitz", "Paula Szewach", "Robert Johns"]
journal: POQ
date: 2024-Summer
source_url: https://researchonline.lse.ac.uk/id/eprint/122850/1/Stedtnitz_POQ-22-0288.R1_text.pdf
source_version: author accepted manuscript (submitted/accepted version in institutional repository); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Tables 1, 2 and 3 not in the text file (only placeholders)", "Figures 1 and 2 not in the text file, so effect sizes and confidence intervals for most estimates were not seen", "Supplementary Material (sample characteristics, full OLS models, comprehension survey, questionnaire) not available"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does reporting a confidence interval around a vaccine's safety or effectiveness estimate lower belief in the figures or vaccination intention (cost), and does it soften the reaction when a later update comes in at the pessimistic end of the interval (benefit)?

## Setup and estimand
Two-stage online survey experiment on a hypothetical COVID-19 vaccine. Stage 1: respondents see manufacturer safety or effectiveness figures (two tracks) and are randomly assigned to point estimate only, point estimate with confidence interval, or interval plus explanation of why uncertainty exists. Stage 2, after a block of demographic items: an update at the negative limit of the earlier range. Estimands: average treatment effects of the two uncertainty arms versus the point-estimate arm on vaccine intention and perceived safety/effectiveness (0-6 scales), at Stage 1 and at Stage 2; plus differences in the share saying the update was worse than expected (mechanism).

## Data
Online survey fielded 22 December 2020 on Prolific, N=2165 UK residents, nonprobability opt-in sample, unweighted. Outcomes on 0-6 numerical scales; almost no don't-know option. Replication data on OSF (view-only link); sample characteristics in the Supplementary Material. Access: public via OSF.

## Methods
Randomised assignment to uncertainty condition crossed with safety/effectiveness track; OLS with controls (trust in NHS, vaccine manufacturers and the Prime Minister, age, gender, COVID history, self-reported vulnerability); paired-samples t-tests for overall change from Stage 1 to Stage 2; chi-squared tests on crosstabulations for the mechanism question.

## Assumptions (as stated or clearly required)
- Random assignment produced comparable arms
- Treating 0-6 scales as interval so OLS is meaningful
- Repeated measures at Stage 2 do not bias the between-arm comparison (memory and consistency effects equal across arms)
- Hypothetical vaccine and stated intention approximate real attitudes
- Treatment text is understood (checked in a separate comprehension survey)

## Evaluation design
Pre-stated hypotheses H1 (no costs), H2 (benefits) and H3 (mechanism), each tested separately for the safety and effectiveness tracks and for intention and perception outcomes. A pure control and a no-update condition exist but are not used in the analysis.

## Key results (with numbers)
- Stage 1: no cost of either uncertainty treatment on vaccination intentions in either track.
- Safety track: the explained-interval arm lowered perceived safety by 0.16 points on the seven-point scale, described as small and just significant; the authors do not read it as a clear effect of the explanation because the two uncertainty arms' intervals overlap.
- Overall Stage 2 update: significant declines in all three outcomes; intentions fell by 0.14 points, safety by 0.24 and effectiveness by 0.27.
- Stage 2: effectiveness track, both uncertainty arms gave significantly higher intention than the point-estimate arm (H2a); safety track similar but not quite significant; little support for H2b on perceptions, except a borderline case (explained interval, effectiveness).
- Mechanism: those shown an interval were more likely to say the update was as expected rather than a little less safe/effective; in the safety track 36 per cent of the point-estimate arm read the update as expected. The safety update was 6 in 10,000 versus 2 in 10,000 originally.

## Stated limitations
- Sample is relatively vaccine-willing, educated and liberal; hesitant people may react differently
- Only intentions, not actual vaccination
- COVID-19 is a high-salience case, so generalisation to other forecasts is unclear

## Stated future work
- Track respondents over real time as real information emerges
- Test settings where the incentive to process uncertainty is weaker
- Further work on wording of explanations of uncertainty (treated as a pilot)

## Claims and support
Uncertainty intervals do not reduce vaccination intention at Stage 1 | application | Figure 1, OLS
Explained interval slightly lowers perceived safety | application | Figure 1, safety track
An interval cushions the drop in intention after a negative update (effectiveness track) | application | Figure 2
Benefit operates by making the update less surprising | application | Table 3 crosstabs, chi-squared tests
Sample size gives considerable power | assertion | Data section
Null results show no costs | argument | Results (no equivalence test reported)
Repeated-measures bias is equal across arms | argument | Design section

## Reader notes
[reader note] H1 is a no-effect hypothesis but non-significance is used as acceptance; no equivalence test (TOST) or minimum detectable effect is reported in the text, so absence of cost is not shown at a stated margin.
[reader note] Many tests (two tracks, two arms, two stages, intention and perception) with no multiplicity adjustment is mentioned; the 0.16 safety result and the borderline effectiveness result are fragile under Holm or Benjamini-Hochberg.
[reader note] The mechanism H3 is tested by crosstabulation of a post-treatment question; this is correlational mediation evidence, and chi-squared on three-category answers does not establish mediation of the intention effect (sequential ignorability needed, cf. Imai et al. 2011).
[reader note] The Stage 2 effect is a comparison of post-update levels by Stage 1 arm; if Stage 1 arms differ slightly in level (intentions were if anything higher under uncertainty), the Stage 2 difference could partly be a carried-over Stage 1 difference, not a cushioning effect. A change-score or ANCOVA analysis with Stage 1 outcome is the check.
[reader note] Stage 2 updates are at the lower limit of the interval, so the update is by design 'just within'; the point-estimate arm saw no interval, so the contrast mixes surprise with an explicit worst-case anchor. Results for updates outside the interval are not tested.
[reader note] Prolific opt-in sample, unweighted; sample average treatment effects are not population effects. The paper cites Miratrix et al. (2018) on not weighting, but heterogeneity by vaccine willingness is not analysed, and the authors speculate on it in the limitations.
[reader note] 'Considerable power' is asserted with no power calculation in the text. Ordinal 0-6 outcomes analysed by OLS assume equal spacing; ordered-logit robustness is not mentioned.
[reader note] The chi-squared mechanism tables use slightly smaller Ns because of no-answer options, a differential-missingness risk across arms that is not examined in the text.
