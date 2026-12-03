---
paper_id: poq-nfaf010
doi: 10.1093/poq/nfaf010
title: Violence Against Politicians Drives Support for Political Violence Among (Some) Voters: Evidence from a Natural Experiment
authors: ["Alessandro Nai", "Patrick F. A. van Erkel", "Linda Bos"]
journal: POQ
date: 2025-Summer
source_url: https://europepmc.org/article/PMC/12369941
source_version: published version (PMC copy)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-6 (only captions)", "supplementary material tables A1-C17, section B power calculations, sections D-E preregistration and deviations", "full regression tables (only selected coefficients in text)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Did a real physical attack on a Dutch far-right party leader, occurring in the middle of survey fieldwork, change support for political violence, and did it do so differently for voters close to the victim's party and for voters with partisan Schadenfreude toward it?

## Setup and estimand
Unexpected event during survey design (UESD) nested in a rolling cross-section (RCS). Treatment is being interviewed after the attack of October 26 versus before it. Estimand is the before-after difference in a vignette-based index of support for out-party violence and five single items, overall and moderated by (a) FvD preference and (b) Schadenfreude among those disliking FvD. Hypotheses: H1 general drop, H2 rise among FvD sympathizers, H3 rise among high-Schadenfreude out-partisans. Identification needs temporal ignorability (no pre-trends, timing independent of outcomes).

## Data
Dutch Elections Monitor Survey (DEMoS) wave 1, unweighted, I&O online panel, fieldwork from October 2, 2023, 20 batches launched every other day, target 150 completes per batch. After removing speeders (1 percent fastest, N = 45) and batch 1 the sample is 3,403 respondents in 18 batches; batch 13 (concurrent with the attack) is dropped. Bandwidth samples: A N = 610, B N = 1,323, C N = 3,212. Replication data on OSF (public); supplementary material online.

## Methods
Before-after OLS comparisons at three bandwidths (4 days, 8 days, full wave) with education control in the full-wave model; interaction models with FvD preference, FvD propensity to vote, and Schadenfreude; balance tests; regression on day and a placebo split at the control-group median as pre-trend checks; Google Trends as attention check. Outcomes: five 1-7 items on a vignette of an in-party member punching an out-party attendee, plus their average; Schadenfreude is a four-item scale about a neighbor who lost a job.

## Assumptions (as stated or clearly required)
- Random assignment of respondents to batches makes the interview date independent of outcomes (temporal ignorability)
- No pre-treatment trend in outcomes (excludability)
- Schadenfreude and party preference are not themselves affected by the attack
- Vignette responses are valid measures of support for violence
- Averages of 1-7 items treated as interval scales

## Evaluation design
Natural experiment with preregistered (post-attack, pre-data) hypotheses; robustness over three bandwidths; balance and placebo checks; post-hoc power statement (details in supplement).

## Key results (with numbers)
- Balance: full-wave treatment group has more university graduates, chi2(1, N = 3,212) = 9.55, p = 0.002; left-right score lower after the attack in the narrow bandwidths, t(572) = 2.40, p = 0.017 (4 days) and t(1,234) = 2.55, p = 0.011 (8 days).
- No decrease in support for violence at any bandwidth (H1 not supported); at 8 days agreement that such violence happens all the time rose, b = 0.16, t(1,321) = 1.93, p = 0.053.
- FvD sympathizers: no systematic change (H2 not supported); only 'provoked' item at 4 days, b = -1.23, t(606) = -1.70, p = 0.091.
- Schadenfreude among those disliking FvD, 4 days: index b = 0.16, t(309) = 2.12, p = 0.035, beta = 0.26; 'justified' b = 0.36, t(309) = 2.66, p = 0.008, beta = 0.34; 'provoked' b = 0.26, t(309) = 1.80, p = 0.073.
- 8 days: index b = 0.11, t(656) = 2.11, p = 0.035, beta = 0.19; 'provoked' b = 0.23, t(656) = 2.27, p = 0.023; 'support' b = 0.11, t(656) = 1.72, p = 0.086; 'criminal charges' b = -0.22, t(656) = -1.97, p = 0.050. Effects absent in the full wave.
- Pre-trend checks: 'happens all the time' declines in control, b = -0.01, t(1,980) = -1.90, p = 0.057; placebo split b = -0.19, t(1,776) = -2.67, p = 0.008.
- Index alpha = 0.59 (M = 2.7, SD = 0.9); Schadenfreude alpha = 0.83 (M = 2.3, SD = 1.2).

## Stated limitations
- Effects small and short-lived
- FvD preference variable extremely skewed, few supporters, models suboptimal
- FvD models possibly biased by post-treatment effects
- Slight pre-attack downward trend in one item
- Schadenfreude measure is general, not about the attack
- Single case in a low-polarization country with a minor party and mild attack; mechanisms (media framing, norm violation) not tested

## Stated future work
- Test mechanisms such as media framing and campaign content
- Include perceived norm violation in causal models
- Replicate in more polarized countries such as the United States

## Claims and support
- Attack did not lower support for political violence | application | figure 4, supplement C6-C8
- Attack normalized violence (it 'happens all the time') | application | p = 0.053 at 8 days only
- No uptick among FvD sympathizers | application | supplement C9-C14
- Uptick among Schadenfreude out-partisans in the short and medium term | application | figure 5, supplement C15-C17
- RCS plus UESD gives unbiased estimation of the effect | argument | cites Johnston and Brady 2002, Munoz et al. 2020
- Sample sufficient for small effects with power above 80 percent | none | post-hoc calculation only in supplement
- Results are conservative for other settings | argument | design features of the case

## Reader notes
- [reader note] Randomization into batches protects invitation date, not response date: respondents answer over several days and nonrespondents differ by batch. The significant left-right imbalance at 4 and 8 days (p = 0.017, p = 0.011) and education imbalance in the full wave are evidence that timing of completion is not ignorable; omitting left-right as a covariate to avoid post-treatment bias leaves this imbalance uncontrolled. Better: weight by invited-batch (intention-to-treat on invitation date) or use the batch of invitation as the instrument for completion date (Angrist-Imbens-Rubin).
- [reader note] Schadenfreude and FvD preference are measured in the same post-treatment survey, so the moderation analyses condition on possibly post-treatment variables (Montgomery, Nyhan, Torres 2018); the authors note this only for FvD models. Moderators are not randomized, so interactions are descriptive.
- [reader note] No multiplicity control: six outcomes, three bandwidths and several moderators; many cited results sit at p between 0.05 and 0.1 (0.053, 0.073, 0.086, 0.050) and are reported as significant or supportive. Under Holm or Benjamini-Hochberg most would not survive; the p = 0.035 index results at two bandwidths are not independent (nested samples).
- [reader note] The 'two to three times as likely' statement in the conclusion misreads regression coefficients on a 1-7 scale as probabilities or ratios.
- [reader note] The placebo split gave a significant effect (p = 0.008) on the one item that also moved in the main analysis, so the 'normalization' finding is confounded with a pre-trend; a local-linear or day-trend-adjusted before-after estimator would be the standard check (Imbens and Lemieux 2008).
- [reader note] Cronbach alpha of 0.59 for the index with a reversed item is weak; the index mixes justification, provocation, support, charges and prevalence and probably is not unidimensional. Items are treated as interval scale.
- [reader note] Power was computed post hoc, which is uninformative about the true effect; a minimum detectable effect or equivalence bound for the null findings (H1, H2) would be needed to read them as absence of effect. The H2 test has few FvD supporters, so the null is weakly informative.
- [reader note] Text says the sample covers 18 batches while batch 13 and batch 15 (not fielded, per footnote) are excluded or missing; the batch accounting should be clarified. Unweighted data from an online panel are compared with population margins (46.2 percent female vs 50.3 percent), so generalization to the Dutch electorate is not supported.
