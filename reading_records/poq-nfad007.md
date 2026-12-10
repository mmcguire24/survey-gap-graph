---
paper_id: poq-nfad007
doi: 10.1093/poq/nfad007
title: "Deservingness" and Public Support for Universal Public Goods: A Survey Experiment
authors: ["Thomas Gift", "Carlos X. Lastra-Anad\u00f3n"]
journal: POQ
date: 2023-Spring
source_url: https://discovery.ucl.ac.uk/id/eprint/10187326/1/Deservingness%20and%20Public%20Support%20for%20Universal%20Public%20Goods%20A%20Survey%20Experiment.pdf
source_version: submitted version (author manuscript, institutional repository, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material (tables B1-B6, figures A1-A5, full vignette and question text in C) not in the text file", "Table 2, 3 and 4 minus signs are garbled in extraction (rendered as /C0); signs inferred from the text", "Table 2 coefficient and p-value layout is partly scrambled by extraction"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do voters lower their support for spending on a universal public good (the UK NHS) when they are prompted to think of users as noncontributors to the tax base, and more so when those noncontributors are portrayed as unmotivated to work rather than motivated?

## Setup and estimand
Three-arm randomized vignette experiment (control, motivated noncontributor, unmotivated noncontributor), crossed with a three-level randomized medical-need subtreatment (benign, serious, emergency), giving nine cells. Estimands are average differences between arms in the probability of preferring more or much more NHS spending, estimated by linear probability models; moderation by ideology, income and age is explored with non-randomized covariates.

## Data
Online opt-in panel of UK adults aged 18 and over, run by Survey Sampling International (now Dynata) in February 2018; quota-matched to the nation by age, gender and statistical region. 3,000 completed from 3,505 eligible starters. Binary outcome: more or much more spending on the NHS (coded 1). Analysis unweighted. Replication data public (Harvard Dataverse); supplementary tables not in the text file.

## Methods
Randomized vignette experiment; unweighted linear probability models with robust standard errors; ordered logit and OLS on the full 5-point scale as robustness; interactions with need and with ideology, income and age; secondary outcomes on rationing (co-payments, usage caps, priority for taxpayers).

## Assumptions (as stated or clearly required)
- Random assignment produced comparable arms (checked via covariate balance in the supplement)
- Employment status is a reasonable marker of noncontribution to NHS financing
- Vignette wording about two fictional users activates the intended concept (motivation) and not other things
- Dichotomizing a 5-point outcome is harmless
- Stated spending preferences in a survey reflect real preferences
- Panel respondents generalize to the UK public

## Evaluation design
Single survey experiment, not preregistered (authors call it a plausibility probe). Main contrasts: noncontributor versus control; unmotivated versus motivated; interactions with need and with covariates. Reported p-values are two-sided from robust SEs; no multiplicity adjustment.

## Key results (with numbers)
- Share preferring more or much more spending: 86.2 percent control, 83.2 percent motivated noncontributor, 80.2 percent unmotivated noncontributor; 81.7 percent for all noncontributors pooled.
- Pooled noncontributor effect on the linear probability scale: 0.0450 (p = .001) in Table 2; ordered logit 0.176 (negative) (p = .014).
- Unmotivated versus motivated: 0.0296 (negative) (p = .087), described in text as marginally significant (p = .09); ordered logit p = .142. Gap of 3.0 percentage points; unmotivated versus control about six percentage points.
- Need: Noncontributor x Serious p = .42 and Noncontributor x Emergency p = .90, so the effect does not clearly vary by need; main effects of serious (0.0261) and emergency (0.0539) are positive.
- Ideology: Unmotivated x Conservative 0.0476 (negative) (p = .095); conservatives 76.1 percent versus 83.7 percent (7.6 points), liberals 89.7 versus 91.4 percent (1.7 points).
- Income and age over 65 interactions not significant (p = .655 and p = .610).
- Authors state interaction SEs are about 50 percent larger than main-effect SEs, so these are underpowered.

## Stated limitations
- Effects are modest; more research needed before building on them
- Not preregistered; predictions post hoc, so results should be re-established
- Statistical power is limited for need, ideology, income and age subgroup analyses
- Ideology, income and age are not randomized, so moderation is conditional on non-experimental variables
- Vignettes are mild and may understate real-world effects
- Only one country, one good (NHS), pre-COVID-19

## Stated future work
- Replicate post-COVID-19 and for other universal goods such as education
- Replicate outside the UK, including in Nordic countries and the United States
- Study interaction of perceived motivation with race, gender and age

## Claims and support
Noncontributor framing lowers support for more NHS spending | application | Table 2 Models 1 and 2
Unmotivated noncontributors lower support further than motivated ones (motivation-based preferences) | application | Table 2 Models 3 and 4, p = .087 and .142
Effects do not depend on the medical need of users | application | Table 3 interaction terms, no power analysis
Conservatives react more to unmotivated noncontributors | application | Table 4 Model 1, p = .095, subgroup
Income and older age do not moderate | application | Table 4 Models 2 and 3, nulls without equivalence test
Randomization succeeded | citation | footnote 2, one of sixteen covariate differences significant, details in supplement
Results would be at least as large for less popular universal goods | argument | hard-test reasoning in text, not tested
Treatments underestimate the effect of stronger real-world rhetoric | argument | text only

## Reader notes
[reader note] Footnote 14 misreads a p-value as the probability that rejecting the null is an error; p = .09 is the probability of data at least this extreme under the null. The headline motivation contrast (p = .087 linear probability, .142 ordered logit) does not meet the usual 0.05 threshold, yet the abstract and conclusion state the result as established.
[reader note] Many models and subgroup contrasts (4 Table 2 models, 4 Table 3 models, 3 Table 4 models, rationing outcomes, less-spending outcomes, unreported employment interaction) are tested without any familywise or false-discovery correction; the .001 and .014 results are the only ones that plausibly survive Holm over the primary family.
[reader note] 3,505 eligible starters yielded 3,000 completers; differential breakoff by arm (vignettes of different length and tone) would break comparability of arms among completers. No attrition by arm is reported in the main text. Bounds (Lee 2009) would address this.
[reader note] Null findings for need, income and age are read as 'no difference' but the authors concede low power; the interaction SEs imply that only large moderation effects are detectable. An equivalence test or minimum detectable effect calculation is the appropriate tool.
[reader note] The opt-in panel is described as nationally representative on three quota variables; no probability design, and analysis is unweighted, so the estimand is a sample average treatment effect. Table B1 reportedly shows many more respondents not employed than in the population, relevant if effects vary by employment.
[reader note] The vignette bundle changes several things at once (unemployment, quote about effort, entitlement language); the contrast labelled motivation is also a contrast in tone and perceived blame, and the motivated arm adds an extra prompt of unemployment that the control lacks, so the pooled noncontributor effect mixes mention of unemployment with the absence of any quotes.
[reader note] Reported table layout is hard to check: Table 4 Control coefficient is followed by SEs (0.0160) while other entries are p-values, and the Income coefficient is listed with p = 0.000355 while the interaction coefficient has p = 0.655; the Table 2 and 3 signs and p-values would benefit from a consistency check against the replication files. The text gives 7.6 points for conservatives versus an interaction of 0.0476 (negative), which is plausible only after covariate adjustment and moderate-category handling.
[reader note] Linear probability on a ceiling-bound outcome (baseline above 80 percent) compresses effects; the ordered logit gives a weaker motivation contrast, so the conclusion depends on the specification.
