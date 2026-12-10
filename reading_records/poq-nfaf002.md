---
paper_id: poq-nfaf002
doi: 10.1093/poq/nfaf002
title: The Preference-Expectation Gap in Support for Female Candidates: Evidence from Japan
authors: ["Gento Kato", "Fan Lu", "Masahisa Endo"]
journal: POQ
date: 2025-Spring
source_url: https://europepmc.org/article/PMC/12166979
source_version: publisher version (Europe PMC / PMC copy of the published article)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 and 2 (marginal-mean plots) not in text; only the prose description was seen", "Supplementary Material sections A to H (full results, AMCE, gender and party moderation, preregistrations) not seen", "No confidence intervals or standard errors appear in the text"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do Japanese voters personally prefer female candidates (first-order preference) while expecting other voters to favour male candidates (second-order expectation), and does this preference-expectation gap explain mixed evidence on voter bias against women?

## Setup and estimand
Forced-choice paired conjoint tasks with randomly generated candidate profiles. Preference tasks ask which profile is more desirable; expectation tasks ask which is more likely to win. Estimand: marginal mean probability of choosing a female (vs male) profile in each task type, and the gap, defined as the expectation-task marginal mean minus the preference-task marginal mean. Hypotheses H1 (no less preference for women) and H2 (expect women less electable) were preregistered.

## Data
Two online conjoint experiments fielded via Rakuten Insight (nonprobability opt-in pool), Qualtrics. Experiment 1: January 21 to 25, 2022, 1,803 participants, six tasks each, 10,606 preference and 10,612 expectation cases. Experiment 2: March 16 to 24, 2022, 2,406 participants, eight tasks each, House of Representatives condition 9,558 preference and 9,492 expectation cases, municipal council condition 9,420 preference and 9,358 expectation cases. Cooperation rates (AAPOR COOP1) 9.7 percent and 10.0 percent. Quotas on gender, age, region; all analyses unweighted. Replication data public (Dataverse).

## Methods
Marginal means with cluster-robust standard errors (cregg, R). Gap = difference of marginal means across task types. Robustness with AMCEs (supplement). Exploratory moderation by gender-role attitudes (nine-item battery, single-factor principal factor score, Bartlett method, split at the median), participant gender, and candidate party. Order of task types randomized for half the sample. Candidate attributes: gender, party, age, experience, education, marital status, children, living near parents; Experiment 2 adds policy focus and a municipal council condition.

## Assumptions (as stated or clearly required)
- Random assignment of profile attributes and of task order and election level
- Respondents answer the two task types sincerely and the wording contrasts (desirable vs likely to win) isolate preference vs expectation
- No carryover between preference and expectation tasks (order randomized to address this)
- Hypothetical profile choices reflect real voting-relevant judgments
- Gender-role attitude score captured by one factor and median split is a valid moderator

## Evaluation design
Preregistered hypothesis tests on marginal means across three experimental conditions; exploratory subgroup analyses by gender-role attitude, participant gender and candidate party; AMCE as robustness check.

## Key results (with numbers)
- Preference tasks: female profiles favoured in all conditions, marginal-mean advantages between 3.5 to 5.4 percentage points
- Expectation tasks Experiment 1: male profiles have a 3.1 percentage point advantage in expected chances of winning the House of Representatives election
- Experiment 2 municipal condition: female disadvantage 1.4 percentage points smaller but still significant
- Preference-expectation gap in Experiment 1: 4.3 percentage points; Experiment 2: 3.5 to 3.7 percentage points; all p < 0.001
- Gap widest among liberal gender-role participants and among female participants; no systematic moderation by candidate party
- Nonresponse (skipping) 1.9 percent in Experiment 1, 0.6 percent in Experiment 2

## Stated limitations
- Does not assess whether the gap actually drives strategic discrimination in vote choice
- Moderation analyses are exploratory, not preregistered
- Cross-level comparisons between experiments are tentative

## Stated future work
- Test behavioral consequences of the gap in Japan and in comparison with other democracies
- Test whether the gap affects women's political choices more than men's
- Examine interaction with electoral system
- Extend to party elites and candidate nomination

## Claims and support
- Japanese participants prefer female over male candidates (H1) | application | Figure 1, preference tasks
- Participants expect male candidates more likely to win (H2) | application | Figure 1, expectation tasks
- Preference-expectation gap exists and is robust to policy focus and election level | application | Figure 1 right column, Experiment 2
- Gap is wider for liberal gender-role and female participants | application | Figure 2, supplement E
- No systematic moderation by candidate party | application | supplement F
- Difference in wording (support vs prefer) explains mixed prior findings | argument | introduction and footnote 1; not tested directly
- Gap is a mechanism of strategic discrimination | citation | Bateson 2020, Green, Schaffner and Luks 2023

## Reader notes
- [reader note] Opt-in Rakuten panel with COOP1 near 10 percent and unweighted analysis; the sample-average marginal mean is a sample quantity, so the generalisation to Japanese voters is an unaddressed selection assumption (nonprobability, no weights). Within-person randomisation of profiles protects internal validity only.
- [reader note] The key contrast compares two within-person task types, but the gap's standard error needs the covariance between the two marginal means within respondent. The text does not state how clustering handles this (clusters by respondent, joint estimation); the 'highly significant' claim cannot be checked without it.
- [reader note] The wording differs in more than the construct: 'more likely to win' (Experiment 1) vs 'more likely to be elected' in Experiment 2, and 'desirable' vs 'win' also changes the strategic content. The gap measures stereotype beliefs and also possible reading of 'win' as a judgement of quality; no manipulation check is reported.
- [reader note] Marginal means in a forced two-profile choice are centred at one half and symmetric, so the female advantage equals the negative of the male advantage. The text mixes 'percentage point advantage' and marginal-mean deviations; it is unclear whether 3.1 and 4.3 refer to the full male-female difference or the deviation from 50 percent. Clarify to avoid a factor-of-two ambiguity (Leeper, Hobolt and Tilley 2020 on marginal means).
- [reader note] Moderation analyses split at the median and run across three conditions and three moderators with no multiplicity correction; they are labelled exploratory, but the discussion draws theoretical implications from them. Continuous moderator interaction with cluster-robust inference would be more efficient.
- [reader note] The Experiment 2 claim that expectation tasks differ by gender-role attitude in the municipal condition is a subgroup difference in marginal means; Leeper et al. (2020) note that subgroup marginal-mean differences depend on the baseline category, so descriptive differences in means need not match AMCE interaction conclusions.
- [reader note] The explanation of earlier mixed findings by 'support' vs 'prefer' wording rests on four prior studies, a confounded comparison (different samples, years, designs). It is not a test; it is only consistent with the gap.
