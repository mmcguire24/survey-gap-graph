---
paper_id: poq-nfaf004
doi: 10.1093/poq/nfaf004
title: Race in a Pandemic: Asian American Perceptions of Discrimination and Political Preferences in the 2020 Election
authors: ["Vivien Leung", "Natalie Masuoka"]
journal: POQ
date: 2025-Spring
source_url: https://europepmc.org/article/PMC/12166976
source_version: publisher version (Public Opinion Quarterly), open access via PubMed Central
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-4 (only captions and notes in text)", "Supplementary Material (question wording, tables C1-C9, figures B1-B4)", "table layouts flattened by extraction; column alignment inferred", "replication data not opened"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Are Asian Americans' perceptions of discrimination against their group stable during 2020 despite the rise of anti-Asian hate in the COVID pandemic, do preexisting beliefs shape later assessments, and do those beliefs moderate how perceived discrimination relates to turnout and Biden vote choice?

## Setup and estimand
Individual-level panel association analysis. Quantities: wave-to-wave mean change in a 5-point discrimination item; regression association of Wave 1 belief with later COVID-discrimination item; association of COVID-discrimination with vote likelihood and Biden choice, pooled and within-person, plus an interaction with the Wave 1 belief. Descriptive and associational, with no causal identification strategy, though the framing (events 'influence' beliefs) is causal in tone.

## Data
Original three-wave online panel of Asian American adults fielded by Bovitz, Inc. (panel recruited by digital advertising and address-based sampling; English only). Wave 1 February 26 to March 4, Wave 2 May 12 to 23, Wave 3 November 11 to 25, 2020. Respondents: Wave 1 n = 1,606; Wave 2 n = 1,080; Wave 3 n = 666; all three waves 664 (analysis sample). Poststratification weights built from the 2020 census on national origin, nativity and gender. Access: replication data on Harvard Dataverse (public); Supplementary Material not seen.

## Methods
Distributions and sample means by wave with a difference-of-means test; wave-specific means of COVID Discrimination by Wave 1 General Discrimination with bootstrap 95 percent intervals; OLS with HC3 errors of COVID Discrimination on Wave 1 belief plus controls; vote-likelihood OLS and Biden-choice logit (Model 1), poststratification-weighted version (Model 2), within (fixed effects) estimator (Model 3), and an interaction of COVID Discrimination (Waves 2 and 3) with Wave 1 General Discrimination (Model 4); bivariate correlations by Low, Moderate, High preexisting-belief group; footnoted multiple imputation and sensemakr sensitivity analysis.

## Assumptions (as stated or clearly required)
- Wave 1 item measures preexisting belief and is comparable over waves
- Five-point ordinal items treated as interval scales
- Complete-case panel (664 of 1,606) is adequate; weights are said to handle attrition and representativeness
- Linear (or logit) mean model with the stated controls is correct
- No omitted variables beyond those probed by sensitivity analysis
- Online English-language opt-in panel speaks to Asian Americans generally

## Evaluation design
Observational panel analysis with no experiment. Hypotheses H1 to H5 are checked by significance tests of wave means, regression coefficients and one interaction term; robustness through weighting, fixed effects, multiple imputation (supplement) and sensemakr (supplement).

## Key results (with numbers)
- General Discrimination sample means: 3.06 (s.d. = 0.98) Wave 1, 3.02 (s.d. = 0.99) Wave 2, 2.92 (s.d. = 0.97) Wave 3; Wave 1 versus Wave 3 difference p = 0.04
- COVID Discrimination: 70.2 percent said discrimination increased a lot or some in Wave 2, 63.5 percent in Wave 3; means 3.90 (s.d. = 0.78) and 3.80 (s.d. = 0.80), p = 0.006
- Wave 2 COVID Discrimination mean 3.08 for Wave 1 belief of 1 and 4.29 for Wave 1 belief of 5
- Table 2 Wave 1 belief coefficient 0.19 (p < 0.001) for Wave 2 and 0.21 (p = 0.001) for Wave 3
- Vote likelihood: COVID discrim 0.074 (p = 0.098) in Model 1, 0.074 (p = 0.120) weighted, -0.081 (p = 0.126) within; interaction -0.027 (p = 0.857)
- Biden choice odds-ratio-labelled coefficient 3.534 (p < 0.001) Model 1, 3.836 weighted, 0.029 (p = 0.681) within; interaction -4.752 (p = 0.026)
- Self-reported: 66.6 percent likely to vote in Wave 2, 77 percent voted in Wave 3; 69.7 percent of likely voters intended Biden, 72.4 percent of voters chose Biden
- Group sizes Low 199, Moderate 261, High 204

## Stated limitations
- No COVID question in Wave 1, so the COVID item is observed only in Waves 2 and 3
- Online, English-only sample differing from the national Asian American population (more native born, more Chinese)
- Analysis limited to the 664 who completed all waves; attrition 33 percent (Waves 1 to 2) and 38 percent (Waves 2 to 3)
- Group-specific multivariate models only suggestive because of sample size and low variation in vote choice
- Omitted-variable bias may remain

## Stated future work
- More research on how respondents report discrimination in surveys and on preexisting attitudes
- Finer survey measures of context-specific discrimination experience

## Claims and support
General discrimination perceptions were stable across 2020 | application | Figure 1, means, p = 0.04 test
Majority saw COVID-specific discrimination increase | application | Figure 2, 70.2 percent
Preexisting beliefs predict later COVID Discrimination (H3) | application | Figure 3, Table 2
Change in perceived discrimination did not affect election preferences | application | Model 3 in Tables 3 and 4
Preexisting beliefs moderate the discrimination to Biden-choice relationship | application | Model 4 interaction p = 0.026, Figure 4
Strong believers are least movable (H4) and explain past inconsistent findings | argument | Discussion, bivariate correlations; no direct test of H4

## Reader notes
[reader note] The stability claim rests on two nonsignificant or weakly significant mean differences from a single ordinal item; a null is not evidence of stability without an equivalence test or a stated minimum detectable change. The Wave 1 versus Wave 3 mean difference (p = 0.04) is described as barely significant yet used to argue little net change; a paired test on the same 664 respondents is not stated.
[reader note] Item counts conflict: Figure 1 and 2 notes give 664 as sample n with 112 and 110 Wave 2 nonresponses, while Table 2 reports N of 546 and 612 and footnote 7 says nonrespondents were dropped. Analytic N changes across tables (1,035, 1,048, 760, 768) without a reconciliation.
[reader note] Attrition: roughly one third lost between Waves 1 and 2 and over a third between Waves 2 and 3, handled by complete-case restriction plus poststratification on census margins. Weights on national origin, nativity and gender do not address nonresponse that depends on the outcome (discrimination beliefs, partisanship); the paper lacks an attrition analysis or bounds (Manski; Lee 2009 trimming bounds). Model 2 is reported as the weighting check but the weights are not shown to use panel-attrition propensities.
[reader note] Tables 3 and 4 have internal problems. Table 4 is titled odds ratios yet headed beta and noted as standardized coefficients; an interaction of -4.752 cannot be an odds ratio and the Model 3 'fixed effects' entries (0.029, RMSE 0.13, AIC -922.4) look like a linear within estimator on a binary outcome, not a conditional logit. Table 3 Model 3 reports adj R2 of -1.416 and BIC 1901.1 against AIC -1915.9. Table 5 repeats identical values for Filipino, Japanese and Vietnamese in the Moderate and High columns (0.14 (0.35)) and the Low column repeats 0.22 (0.42) for all three, which is implausible for distinct groups and mutually exclusive categories. These are P.reporting problems.
[reader note] The interaction finding (p = 0.026) is one of several tests across two outcomes, four models and three subgroup analyses with no multiplicity control; in a logit the sign and size of an interaction coefficient is scale-dependent (Ai and Norton 2003), and it is estimated on 760 observations from 393 participants with clustered repeated rows while HC3 errors are not cluster-robust. A clustered or panel-robust variance is needed because each person contributes two rows.
[reader note] The Model 3 within estimator uses only two waves and a small amount of within-person change, so the null for change in COVID Discrimination is low-powered by construction; for the Biden outcome only those who switch intent versus vote contribute. The text attributes the null to lack of belief change, but that is exactly what low within variance does to a fixed-effects estimate (power, not absence of effect).
[reader note] Measurement: a single five-point item with response error produces regression to the mean and attenuation; Wave 1 coefficient in Table 2 is therefore a lower bound on persistence, and a Wave 1 'High' or 'Low' group mixes true belief with noise. Treating ordinal items as interval (A.cardinal_scale) affects means and interaction. Reliability of the item over the Wave 1 to Wave 3 gap cannot be separated from true change with two or three measurements without a model (Heise 1969; Wiley-Wiley).
[reader note] The vote-choice and partisanship controls are measured in later waves and are plausibly post-treatment or endogenous to the COVID item; the causal wording ('influenced by external events') is not supported by this design. Wave 1 belief is also correlated with party identification.
[reader note] The footnote 12 and text numbering of hypotheses is inconsistent (H4 and H5 in the expectations, 'fourth hypothesis' in the moderation section; H5a tested only through an interaction and bivariate correlations, not a group-by-group test with intervals). Text says 'rise in hate attacks beginning around April 2022', which is presumably a typo for 2020.
