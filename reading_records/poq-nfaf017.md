---
paper_id: poq-nfaf017
doi: 10.1093/poq/nfaf017
title: Partisan Influence on Policy Preferences in Retrenching the Welfare State
authors: ["Miroslav Nem\u010dok", "Hanna Wass", "Juho Vesa"]
journal: POQ
date: 2025-Summer
source_url: https://europepmc.org/article/PMC/12369940
source_version: publisher version (open access via PubMed Central)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-4 (only captions seen, no plotted values)", "Supplementary Material (sections B, C, F, G, tables F1 and G1, footnotes 1-7 not in the text file)", "Footnote text on how consistent party preference was defined and on the first-difference specification"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do voters shift their policy preferences toward the position taken by their preferred governing parties, even when the party enacts welfare retrenchment that conflicts with its ideology and the voter's own interest?

## Setup and estimand
Two reforms enacted by the Finnish center-left government in December 2020: removal of the earnings-related unemployment benefit path for laid-off older workers (retrenchment) and extension of compulsory schooling from 16 to 18 (expansion). Respondents are split into government voters and opposition voters. The estimand is the within-person change in support (four-point agree scale) between waves for government voters relative to opposition voters, i.e. an interaction in a two-period difference-in-differences. Heterogeneity is examined by left-right self-placement and by a potential personal stake.

## Data
Original two-wave online panel (CAWI) run by the agency Taloustutkimus. Wave 1 on September 1-3, 2020 (n = 2,106), wave 2 on February 12-17, 2021 (n = 1,701). Frame: an actively managed internet panel of about 40,000 adult Finnish citizens, quota-selected on gender, age group and region; invitation to approximately one-quarter of the panel (n = 11,479). Analysis samples range from 944 to 1,108 unique respondents after listwise deletion, restriction to consistent party preference and exclusion of nonvoters. Individual responses are not described as public; supplementary data accompany the article. Access level: aggregate tables only in the paper.

## Methods
Descriptive before/after shares by party electorate; individual fixed-effects (first-difference) OLS with an after-reform indicator and its interaction with government-voter status, cluster-robust standard errors by individual; a variant adding left-right self-placement; subgroup interaction models by ideology (left, centre, right) and by stake (employed aged 55 to 63; households with minors).

## Assumptions (as stated or clearly required)
- Parallel trends between government and opposition voters absent the reforms (authors say it cannot be assessed with two waves)
- No other event between waves that differentially moves government and opposition voters
- Party preference is stable across waves and defines treatment status, not affected by the reforms (enforced by dropping switchers)
- Ordinal four-point responses can be treated as an interval scale in OLS
- Attrition and listwise deletion are unrelated to the change in preferences
- Wave 2 wording, which states that the reforms were enacted, measures the same preference as wave 1 wording

## Evaluation design
Natural quasi-experiment: two waves bracketing the policy decisions, same respondents. Comparison of government and opposition electorates. Robustness through first-difference models with and without a time-varying ideology control; heterogeneity subgroup models with confidence intervals read as evidence of null differences.

## Key results (with numbers)
- Wave 1 response 2,106 of 11,479 invited, reported as 18.3 percent; wave 2 return 1,701, reported as 80.1 percent
- Support for retrenchment rose by 17 percentage points to 22 percentage points across government electorates, except the Left Alliance where the rise was six percentage points
- Support for expansion among government voters rose by five to nine percentage points; opposition voters mostly fell by a comparable amount
- Table 2, retrenchment: after-reform coefficient 0.129 (SE 0.043) for opposition voters; interaction with government voters 0.281 (SE 0.057); 2,008 observations, 1,004 individuals; R2 0.808, within R2 0.106
- Table 2, expansion: after-reform coefficient -0.025 (SE 0.040, p = .521); interaction 0.259 (SE 0.049); 2,216 observations, 1,108 individuals; R2 0.866, within R2 0.044
- Text: retrenchment support increased by 13.3 percent (or 0.4 points on the four-point scale) among government voters against 4.3 percent among opposition voters; expansion 8.7 percent among government voters
- Gap relative to opposition voters 0.28 (retrenchment) and 0.26 points (expansion)
- No significant differences by left-right placement or by stake in the policy

## Stated limitations
- Only two survey waves, so parallel trends cannot be assessed
- Voting behavior in later elections is not observed

## Stated future work
None stated beyond the limitations.

## Claims and support
- Government voters raised support for both reforms more than opposition voters | application | Table 2, Figures 1-2
- Shift occurs even though retrenchment contradicts the party's ideological profile | application | Table 2 model 1, Figure 1
- Effect is the same regardless of left-right ideology and personal stake | application | Figures 3-4, tables F1 and G1 (supplement)
- Null heterogeneity cannot be attributed to lack of power | argument | read from confidence intervals in Figures 3-4, no power computation
- Quasi-experimental design makes the findings reliable and causal | argument | natural experiment, first-difference models; parallel trends untested
- Elastic preferences reduce grounds for holding parties accountable | argument | discussion only, no electoral outcome data

## Reader notes
- [reader note] The text reports retrenchment support up by 13.3 percent (0.4 points) for government voters and 4.3 percent for opposition voters. Table 2 gives 0.129 for opposition and 0.129 + 0.281 = 0.410 for government (derived). The 0.4 points matches, but the percent figures are not defined (percent of what baseline? of the scale?), and 0.129 points is not obviously 4.3 percent unless it is divided by 3 (the range of a four-point scale). The measure behind the percent figures should be stated.
- [reader note] Reported return rate of 80.1 percent does not match 1,701 / 2,106, which is about 80.8 percent (derived). Possibly a different base (e.g. completes versus invitations after exclusions), but the text does not say.
- [reader note] Table 2 shows 1,004 individuals in the retrenchment models and 1,108 in the expansion models, while the sample range is 944 to 1,108. The different n per outcome comes from item missingness (including Don't know) but is not reported; Don't know is dropped, which may be correlated with treatment.
- [reader note] A time-invariant covariate (left-right self-placement measured in wave 1) is absorbed by individual fixed effects. Models 2 and 4 report a main coefficient on it, which is only identified if it enters as an interaction with the after-reform indicator, or if it varies over time. The text says it adjusts for time-variant ideological shifts, but the wave 2 political attitudes were deliberately not used, so the specification is unclear.
- [reader note] With two waves the fixed-effects model is a two-period difference-in-differences, and the interaction is identified only under parallel trends (Roth et al. 2023 review; Rambachan and Roth 2023 give sensitivity bounds for violations). Government and opposition voters may follow different trends in COVID-era attitudes, in which case 0.281 mixes a trend with the cue effect. The retrenchment reform was split in the opposition (Finns Party against, National Coalition for), so the comparison group is heterogeneous.
- [reader note] Wave 2 wording tells respondents the reform was enacted, wave 1 asked about a proposal. The change in wording is itself a treatment of both groups, but it can interact with party: asking about an enacted decision of one's own government (an endorsement frame) differs from asking an opposition voter. The DiD cannot separate cue effects from a question-wording-by-party interaction.
- [reader note] Attrition (about one in five of wave 1 respondents lost) and the restriction to those with consistent party preference condition on a post-treatment variable if the reforms moved vote intention. The effect estimate is then for stayers; no attrition weights or bounds are given. Nonprobability opt-in panel with 18.3 percent initial response, so generalization to the Finnish electorate is not warranted by design.
- [reader note] The outcome is a four-point ordinal scale analysed by OLS. DiD effects on an ordinal scale are not invariant to monotone transformations (see Roth and Sant'Anna 2023 on functional form of parallel trends), and ceiling effects differ by baseline support (government voters began lower on retrenchment). Magnitudes comparing retrenchment and expansion are therefore scale-dependent.
- [reader note] Evidence of no heterogeneity rests on non-significant interactions and inspection of confidence intervals. The paper claims the nulls are not due to low power, but non-significance is not evidence of equivalence; an equivalence test or minimum detectable effect against a stated margin is needed. Subgroup cells (employed aged 55 to 63; left-wing government voters) are small in a sample of about 1,000. Several subgroup tests are run with no multiplicity control, though the direction of the concern here is toward false nulls.
- [reader note] Standard errors are clustered by individual, which with two periods per person is the same as a heteroskedasticity-robust SE on first differences. This ignores clustering of respondents within parties or regions; with a few parties as treatment units, inference on a treatment defined at party level may be too optimistic (cf. Bertrand, Duflo and Mullainathan 2004 for serial correlation, Cameron and Miller 2015 for group-level clustering).
- [reader note] The accountability conclusion goes beyond the data: changed policy attitudes do not show that vote choice is unchanged, and the authors say vote behavior is unobserved.
