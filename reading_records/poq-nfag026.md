---
paper_id: poq-nfag026
doi: 10.1093/poq/nfag026
title: Is There a Partisan Divide in Citizens' Preferences on Ukraine Support? Survey-Experimental Evidence from the US
authors: ["Lukas Rudolph"]
journal: POQ
date: 2026-Winter
source_url: https://osf.io/5whx9/download
source_version: submitted version on SocArXiv (OSF Preprints), CC BY-NC-ND, dated November 26, 2025; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-6 and SM figures are only axis labels in the text; point estimates and intervals read only where tables repeat them", "Supplementary tables SM.2-SM.9 were read as extracted; layout of coefficient/p-value pairs is inferred", "replication data and preregistration (osf.io/tvzsa) not seen", "reference list not in the file"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Do Democrat-leaning and Republican-leaning US voters differ in how they trade off political outcomes for Ukraine, human costs, domestic economic costs and escalation risk when choosing among Ukraine support strategies, beyond differences in overall level of support?

## Setup and estimand
Paired-profile conjoint (nine attributes, four rounds, binary choice plus 7-point rating) and a single-round 1x6 vignette experiment on aid types. Estimands are attribute-level AMCEs and marginal means, estimated separately by subgroup (past 2020 vote Biden vs Trump; strong vs moderate Republicans by a median split of left-right self-placement), and differences between subgroup AMCEs/MMs (interaction terms). Vignette outcomes are agreement with an aid type and perceived consequences.

## Data
Own survey, YouGov opt-in online panel with custom quota scheme and rake weights, fielded June 15 to August 20, 2023, N = 2334 US voting-age citizens; analysis sample of 2020 voters N = 1497 (Democrat 758, Republican 739; moderate Republican 345, strong 394); 837 non-voters or other-candidate voters excluded from main analyses. Conjoint choice analyses use 2 profiles x 4 tasks per respondent. Completion rate 78.78%; response rate not computable. Replication data on Harvard Dataverse (doi:10.7910/DVN/G8BI88); public. Preregistration at osf.io/tvzsa (partisan analysis is exploratory).

## Methods
Linear regressions with respondent-clustered standard errors and survey weights for AMCEs and MMs; attribute-by-attribute estimation that drops profile pairs with the same level (ties) to reduce attenuation; interaction models with joint F-test of all subgroup interactions; multiple-testing adjustment by the Romano-Wolf/List-Shaikh-Xu bootstrap (FWER) and Benjamini-Hochberg FDR at 0.05 and 0.30; a back-of-envelope 'willingness to pay' ratio of AMCEs; robustness with standard AMCEs, with non-voters added using vote intention and party identification, and a stability/no-carryover test across rounds.

## Assumptions (as stated or clearly required)
- - Random assignment of attribute levels and vignettes (uniform draws, block-random attribute order fixed within respondent)
- - Stability and no carryover across the four conjoint rounds (tested)
- - Quota sample with rake weights represents the voting population; survey experiments generalize beyond the opt-in panel
- - Recalled 2020 vote correctly classifies partisanship (the author notes misreporting)
- - Forced-choice AMCE and ratings treated as interpretable on a cardinal scale
- - Linearity and combinability of military and economic aid for the willingness-to-pay calculation (stated as strong)
- - Earlier arms-transfer conjoint in the same survey does not prime Ukraine responses

## Evaluation design
Randomized survey experiments with observational subgroup contrasts (partisanship is not randomized). Subgroup differences are judged by interaction coefficients, a joint F-test, and adjusted p-values. 'Similar trade-offs' is concluded from visual and substantive similarity of AMCEs plus few significant interactions, not from an equivalence test.

## Key results (with numbers)
- Republican-leaning respondents rate any support strategy by, on average, 0.36 scale points lower than Democrat-leaning respondents (p <0.001, 10% of the rating average, 20% of its standard deviation).
- Choice probability rises with fewer Ukrainian casualties by up to 19%-points for Republicans; higher US aid is discounted by up to 17%-points among Republicans; lower escalation risk raises choice by up to 15%-points; no concessions and full sovereignty raise choice by up to 19/34%-points for Republicans/Democrats.
- Republicans are more favorable to low and less favorable to high economic aid by 8%-points each (p = 0.020), a 16%-point gap; Democrats show higher favorability for full sovereignty by 7.8%-points (p = 0.0202) and lower favorability for Russian influence by 5.9%-points (p = 0.0205), a 14%-point gap.
- Joint F-test of all Democrat/Republican interaction effects: p=.00125. For strong vs moderate Republicans the F-test gives p = 0.0338, and differences hold only at a lenient FDR of 30%.
- Willingness to pay for full sovereignty (full integrity): 1% (1.53%) of GDP for Democrats, 0.24% (0.26%) of GDP for Republicans.
- Vignettes: Republicans rate military aid types 3.5-3.8, US troops 2.5 (Democrats 3.5), doubling economic aid 3.3 (Democrats 4.8); sanctions 4.9/5.4 for Republicans/Democrats.
- Stability test: none of the 56 task interaction coefficients is significant at p <0.05; F-tests p= 0.5144 (all rounds).

## Stated limitations
- - Only probability sampling with unbiased take-up allows proper extrapolation to the population; sample is a quota opt-in panel
- - Recalled vote subgroup is subject to misreporting
- - Low statistical power for the strong vs moderate Republican comparison
- - Earlier conjoint in the survey may have primed respondents
- - Willingness to pay requires strong assumptions
- - Data are from 2023; elite discourse and the war have changed
- - Partisan-specific argument is exploratory, beyond the preregistration

## Stated future work
- - Re-assess US preferences after 2023
- - Test whether differing 'ground game' perceptions come from values or elite/media cues
- - Study how strong elite cues under the 2025 administration shift partisan preferences

## Claims and support
- Republicans support Ukraine less in absolute terms | application | Section 4.1, ratings difference
- Both parties resolve trade-offs similarly | application | Figures 2-3, joint F-test (note it rejects equality)
- Economic cost and sovereignty trade-offs differ by party | application | Table SM.2, adjusted p-values in SM.8
- Strong and moderate Republicans solve trade-offs similarly | application | Figure 4; differences vanish after FWER/FDR 0.05 adjustment
- Republican aid opposition arises from perceived consequences | application | Figures 5-6, Table SM.7 (descriptive, not mediation)
- Preferences constrain 2025 US policy | argument | Discussion, assumes stable preferences
- Order/priming from earlier conjoint does not bias effects | citation | Sheagley and Clifford 2025

## Reader notes
- [reader note] The headline 'similar trade-offs' is a null claim, but the joint F-test rejects equal interactions for Democrat vs Republican (p=.00125) and several single interactions are significant after FWER adjustment. Absence of significance is not equivalence; an equivalence (TOST) test or minimum detectable difference is needed, in the spirit of Leeper, Hobolt and Tilley 2020 for subgroup conjoint inference.
- [reader note] Tie probability is misreported. With two profiles drawn independently and uniformly over 3 levels, P(tie) is 1/3 (4 levels: 1/4), not 1/9 (1/16) as the appendix says. Observation counts agree with my figure: about 7980 of 11976 profile rows kept (roughly 2/3).
- [reader note] Dropping tied profiles conditions on a post-randomization event for the attribute only; because levels of other attributes remain independent this is valid for a conditional AMCE, but the estimand differs from the standard forced-choice AMCE and cross-attribute comparisons (Ganter 2023) of effect size are not on one scale.
- [reader note] Strong-Republican coding is inconsistent: main text says the 11-point scale median split puts 9/10/11 as strong, Supplement 1.3 says 8/9/10. The appendix cites Figures 2 and 4 as choice-task figures, but Figure 2 is ratings and Figure 3 is the choice AMCE by party.
- [reader note] Willingness-to-pay arithmetic does not match labels. Dividing the concessions AMCE by the cost slope gives the 1% (Democrats) and 0.238% (Republicans) values, which the SM.4 note calls 'sovereignty' but the main text calls integrity-or-sovereignty in the opposite order; the printed coefficients (-0.115, -0.125) differ from the quoted -.114, -.124, and the quoted p-value 0.028 differs from the table's 0.018. No interval is given for a ratio of two estimates; Fieller or delta-method intervals are needed.
- [reader note] Text p-values (0.0199, 0.020, 0.0202, 0.0205) differ from Table SM.3 p-values (0.007, 0.000, 0.000, 0.004), apparently bootstrap vs clustered-asymptotic. This is not stated in the main text.
- [reader note] Multiplicity is controlled only over the 19 interaction terms per comparison; the F-tests, the 9 attribute models, the vignette outcomes and 7 consequence outcomes form further unadjusted families. Benjamini-Hochberg is valid under positive dependence (Benjamini-Yekutieli 2001), plausible here for overlapping attributes but unchecked.
- [reader note] Partisanship is not randomized and 2020 voters are a selected subgroup (age, education, religion differ, Table SM.1); partisan contrasts in AMCEs are descriptive of group differences, not causal effects of party. Recall misclassification would attenuate subgroup differences.
- [reader note] The quota panel with rake weights is nonprobability; weighted subgroup effects assume ignorable selection given quota variables, and 331 oversampled respondents were added post hoc against the plan. Standard errors ignore weight variability in the raking step.
- [reader note] Vignette cells hold about 250 respondents each (1497/6), so single arm contrasts have low power, and consequence ratings (7-point) are used as interval-scaled; conclusions about 'ground game' perceptions are descriptive, not mediation (no sequential ignorability). Dem marginal mean for robust military aid computed from SM.7 is 5.27, versus 5.4 in the text.
