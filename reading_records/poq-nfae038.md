---
paper_id: poq-nfae038
doi: 10.1093/poq/nfae038
title: Ordering Effects versus Cognitive Burden: How Should We Structure Attributes in Conjoint Experiments?
authors: ["Lukas Rudolph", "Markus Freitag", "Paul W. Thurner"]
journal: POQ
date: 2024-Fall
source_url: https://kops.uni-konstanz.de/server/api/core/bitstreams/69c9bc46-860d-41b2-9822-a157c5ab165c/content
source_version: publisher version (repository copy, public domain per index)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-8 (only captions seen; AMCE plots and difference estimates not visible)", "supplementary material (tables S.1-S.7, figures S.1-S.3) not in text file", "hypothesis statements H1-H4 are garbled in the extraction; reconstructed from surrounding prose", "no numeric tests of response-time differences or AMCE differences are printed in the text"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does the order in which attributes are displayed in a conjoint table (complete randomization, purposeful ordering of theoretically important attributes first, or block randomization of conceptually related attributes) change respondents' cognitive burden or the estimated attribute effects (AMCEs)?

## Setup and estimand
Paired-profile conjoint with nine attributes in five theory-derived blocks on arms export policy. Respondents are randomly assigned to an ordering regime. Estimands: differences between ordering arms in first-task response time, in three 7-point self-reported ease items, and in AMCEs (attribute shown first versus not; block versus complete randomization). The authors frame estimate = estimand + bias + noise, with primacy effects as bias and cognitive burden as noise (attenuation of AMCEs).

## Data
Online survey fielded November 18, 2020 to December 30, 2020 in Germany and France, N = 6,617, quota-representative on education, region, age, gender, drawn from the opt-in Kantar panel (nonprobability). Six paired-profile choice and rating tasks per respondent. Replication data are public (Harvard Dataverse); preregistered on OSF.

## Methods
Randomized survey experiment. One third of respondents get complete randomization (order fixed within respondent), two thirds get block randomization (five blocks, order random across and within blocks). Within the block group, two fifths happen to see the important economic or normative blocks first (purposeful ordering) and three fifths do not. AMCEs estimated as in Hainmueller, Hopkins and Yamamoto (2014); differences compared between arms. Response time of the first task (cases above 10 minutes excluded) and a self-developed three-item battery serve as burden measures. Post hoc subgroup analysis: OLS of ease items on block randomization interacted with binary subgroup indicators, robust standard errors.

## Assumptions (as stated or clearly required)
- Random assignment of ordering regimes gives comparable arms
- Response time and self-reported ease are valid proxies for cognitive burden
- Blocks reflect genuine theoretical concepts chosen by the researcher
- No carryover or profile-order effects across tasks (discussed in a footnote)
- Opt-in panel respondents are informative about the general population

## Evaluation design
Preregistered hypotheses H1 to H4 (purposeful ordering and block randomization each reduce burden; first-presented attributes show larger AMCE spread; block randomization enlarges AMCEs by reducing noise). Comparisons of arms for timing, ease items and AMCEs, followed by inductive subgroup regressions outside the pre-analysis plan.

## Key results (with numbers)
- Respondents with important attributes first answer about one second faster against a median response time of around 65 seconds; not significant.
- Block randomization yields response times about one second longer on average; not significant.
- Perceived ease items differ little and insignificantly between arms; more than 60 percent agree they often did not know what to answer or missed information, and more than 70 percent disagree that deciding was easy.
- Subgroup differences in perceived complexity are mostly 0.2 to 0.4 scale points, between 4 and 17 percent of complete-randomization group means.
- Block randomization times high political interest on table missed information: coefficient -0.176 (p = 0.042), about 5 percent of control mean; times high issue salience: -0.199 (p = 0.035), about 6 percent.
- Only two of the nine attributes show a statistically significant AMCE difference when presented first; AMCE differences between block and complete randomization are mostly below one percentage point, with one exception (exports of other countries).
- Authors conclude ordering effects are of low relevance in this application.

## Stated limitations
- Subgroup analysis is inductive, with many comparisons and small differences
- Single substantive application with nine attributes
- Opt-in panel of habitual survey takers; device use may matter
- Refusal to answer not available (forced choice)
- Choice of bundles is a researcher decision
- Number of attributes, subject familiarity, real-world bundling and survey process not varied

## Stated future work
- Replicate subgroup finding in fresh samples
- Test longer tables and other attribute counts
- Test familiar choice tasks such as candidate choice
- Report attribute order in replication files

## Claims and support
Ordering type does not affect response time or perceived ease overall | application | Figures 2 to 5
Primacy effects on AMCEs are small (two of nine attributes differ) | application | Figure 7
Block versus complete randomization leaves AMCEs unchanged | application | Figure 8
Block randomization may reduce burden for engaged respondents | application (post hoc, tentative) | Table 2
Trade-off between cognitive burden and ordering effects is minimal | argument from null results | Discussion
Block randomization is a safe middle ground | argument | Discussion

## Reader notes
[reader note] Central conclusions rest on nonsignificant differences; no equivalence test (TOST) or minimum detectable effect is given, so absence of significance is not evidence of absence. The point estimate of about one second on a 65 second median is small, but the confidence interval width is not stated in the text.
[reader note] Figure 3 states N = 4,357 for the purposeful-ordering comparison while Figure 5 and Table 2 state 6,617; the text says purposeful ordering applies to two fifths of the block group only, so the effective comparison group sizes should be reported explicitly. The purposeful and block groups overlap, so the comparisons are not independent.
[reader note] Figure 7 tests every attribute level shown first versus not; no multiplicity correction is reported for these AMCE contrasts or for the subgroup interactions (two of six interaction coefficients in Table 2 at p below 0.05 are consistent with chance across a large exploratory family). Cite Benjamini-Hochberg or Holm.
[reader note] Response time of the first task only is a noisy proxy; time may rise with deeper processing, so direction of the burden interpretation is ambiguous. The reliability of the three-item ease battery is not reported, and the 7-point items are treated as interval (cardinal) in OLS.
[reader note] Attribute-order effects on AMCEs by design are not the same as bias in a fully randomized design: under complete randomization the marginalized AMCE averages over positions, so the estimand differs from a position-specific AMCE; the first-versus-not contrast is a position-specific heterogeneity test (see Hainmueller et al. 2014 on average over order). A variance formula with clustering at the respondent level (six tasks) is assumed but not stated.
[reader note] The two-sided noise-attenuation mechanism (Clayton et al. 2023) predicts larger AMCEs under block randomization; a pooled interaction test of all AMCE differences (omnibus Wald) would be more powerful than attribute-by-attribute contrasts.
