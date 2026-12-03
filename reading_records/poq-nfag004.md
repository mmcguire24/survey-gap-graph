---
paper_id: poq-nfag004
doi: 10.1093/poq/nfag004
title: Levels of Office and Voter Accountability for Democratic Norm Violations
authors: ["Tadeas Cely", "Marc S. Jacob", "Sean J. Westwood"]
journal: POQ
date: 2026-Summer
source_url: https://osf.io/qt3wp/download
source_version: author submitted version on PsyArXiv/OSF (forthcoming in POQ), public domain; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-3 and supplementary figures 3-6 are images and were not seen; only their captions and the tabular versions in the supplement were read", "preregistrations (power analyses) and survey toplines are external and were not read", "supplement cross-references to figure numbers (Figure 4, Figure 5) do not match the main-text figure numbering"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Are partisan voters less willing to defect from a norm-violating co-partisan in favour of a norm-complying out-partisan when the race is local or state rather than federal?

## Setup and estimand
Paired candidate-choice (conjoint-style) vignettes with a Democrat and a Republican. The outcome is choosing the out-party candidate (defection). The contrast of interest is defection from a norm-violating co-partisan across office levels (city council, state legislature, US House). Pure independents are dropped; leaners are kept. Models are linear probability (OLS) with respondent-clustered robust errors.

## Data
Study 1: America's Pulse survey (YouGov online panel), fielded February 19 to March 3, 2024, 2,000 respondents before exclusions, 1,699 partisans, seven paired-candidate tasks each, 11893 observations. Study 2: fielded April 29 to May 13, 2024, 3,000 respondents, 2,511 partisans (83.7% of sample), 7267 observations. Benchmarks: published conjoint results and CES 2022 and 2024 self-reported defection. Opt-in panel; microdata access not stated, preregistrations on OSF.

## Methods
Study 1: within-subject factorial design; each respondent sees two pairs per office level (one with one violation, one with two randomly chosen violations) and one compliant-compliant pair. Study 2: office level randomized between subjects; newspaper-article vignette with policy tradeoff (co-partisan agrees with respondent on a policy, opponent does not); each respondent sees two violation scenarios and one compliant scenario; a threat-to-democracy prime is attached to each vignette. Analysis by OLS with interactions, a Wald test for order effects, and causal random forests (5000 trees) for heterogeneity.

## Assumptions (as stated or clearly required)
- Local, state and federal races are comparable contexts in a hypothetical vignette (off-cycle timing ignored)
- Respondents attend to and understand the stated office level
- No order or carryover effects in the seven-task within-subject Study 1
- Random assignment of office level, violations and names
- Stated choices in hypothetical races reveal accountability standards, though not real-vote forecasts
- Linear probability model adequate for a binary choice

## Evaluation design
Two preregistered survey experiments, with Study 2 intended to replicate Study 1 under a design that emphasizes office level (between-subject, article format, policy tradeoff). Robustness: order and carryover test, priming test, heterogeneity by partisanship strength, affective polarization, norm support and party, random forest, and benchmarking against earlier experiments and CES.

## Key results (with numbers)
- Study 1 defection from a co-partisan with one violation was 52% (CI 95 = 49.8%-53.5%); with two violations 63% (CI 95 = 60.5%-64.5%).
- Study 1 by norm: free speech 43%, electoral integrity 58%, judicial integrity 55%.
- Study 1 by office: local 53% (CI 95 = 50.8%-55.5%) vs national 51.2% (CI 95 = 48.8%-53.6%); no significant differences.
- Study 1 baseline defection from a norm-complying co-partisan about 13%.
- Study 2 overall defection 25.3% (CI 95 = 23.9%-26.7%); from compliant co-partisans 9.6% (CI 95 = 8.4%-10.7%).
- Study 2 by norm: electoral integrity 32.3%, electoral fairness 27.6%, judicial integrity 27.6%, free speech 20.4%, division of powers 18.8%.
- Study 2 by office: federal 25.3% (CI 95 = 22.9%-27.7%), state 24.9% (CI 95 = 22.5%-27.2%), local 25.7% (CI 95 = 23.2% to 28.2%).
- Study 2 manipulation check: 66.3% correct overall; national 63.7%, state 63.2%, local 72.4%.
- Priming effect in Study 2 about -0.01 (p = 0.255); interaction with violation 0.02 (p = 0.287).
- Study 1 order test: chi2 = 0.34, p = 0.56.
- Republicans defect less than Democrats: Study 1 one violation -0.07 and two violations -0.09; Study 2 violation x Republican -0.07 (p < 0.001), concentrated in electoral integrity (-0.16) and electoral fairness (-0.14).
- Random forest local-federal: 402 observations (5.9%) with a significant effect; state-federal: 248 (3.6%).
- CES self-reported defection 0.0470 to 0.0670.

## Stated limitations
- Hypothetical vignettes may overstate voter awareness and responsiveness; not a forecast of real vote choice
- Off-cycle local elections and electorate differences not captured
- Real local races have lower information and media scrutiny than the experiment
- No elite cues beyond party and policy
- Attentiveness in a complex task may vary

## Stated future work
- None stated explicitly; the discussion suggests that low-information real local contexts may show even less accountability

## Claims and support
Defection rates do not differ across local, state and federal races | simulation-free experiment, application | Study 1 and Study 2 OLS results, Figures 2-3, Tables 11 and 14
Results hold regardless of number or type of violation | application | Study 1 interactions in Table 4 and Figure 2
Results are consistent with nationalization of voting behavior | argument | discussion citing Hopkins 2018, no direct test
Norm violations roughly double defection | argument | benchmark paragraph (9.6% vs 25.3%)
Little effect heterogeneity by office level | application | random forest, supplement Section 10
Priming is too weak to change behavior | application | supplement Table 3
Order and carryover do not bias Study 1 | application | supplement Section 4, Wald test

## Reader notes
[reader note] The central claim is a null (no difference across levels), yet no equivalence test or minimum detectable effect is reported in the text; power is deferred to the preregistrations. Absence of significance is not evidence of equivalence; a TOST or reported CI for the local-federal contrast against a stated smallest effect of interest is needed. Study 2 CIs (about 5 points wide per arm) imply the contrast CI is wide relative to the 'doubling' effect size.
[reader note] Inconsistency: the text says norm violations 'roughly double' defection (9.6% to 25.3%); the ratio is closer to 2.6, not a doubling. In Study 1 the 'highest defection rate' is quoted as 51% in the benchmarking text and in Table 15's discussion, yet the two-violation rate is 63% and the one-violation rate 52%.
[reader note] The abstract speaks of 5,000 respondents, but the analyzed partisan samples are 1,699 and 2,511; the independents (and unequal splits by party) reduce effective sample, and the 5,000 figure is two separate samples.
[reader note] Supplement refers to Figure 4 and Figure 5 tables and to a 'Pass' (manipulation-check) interaction not shown in the main text; the main text has only three figures. In the Pass model, Local x Violation x Pass is 0.10 (p = 0.03), unmentioned in the text, and no multiplicity correction is stated for the many interaction tests in the supplement (e.g., Electoral Integrity x State p = 0.03).
[reader note] The manipulation check differs by arm (local 72.4%, national 63.7%), i.e. differential attention across the randomized factor; conditioning on passing is post-treatment, so the Pass analysis is not identified as a causal subgroup effect. Study 2 asks the check only once at the end, after three vignettes.
[reader note] Study 1 is within-subject with seven tasks; clustering by respondent is stated, but the effective N for the between-level contrast and carryover from repeated exposure (A.no_carryover) rest on a Wald test of a linear position term only. The Table 4 R2 drops when order is added, which is odd for nested models (0.106 to 0.096), suggesting different samples or specification; this should be checked.
[reader note] Conjoint practice (Hainmueller et al.; Bansak et al. 2023) bears on how AMCEs relate to election outcomes; forced two-candidate choice with the opponent always compliant makes defection equal to the average treatment effect only for the compliant opponent condition.
[reader note] Linear probability on a binary outcome with baseline near 10% is acceptable for ATEs but gives no check of heterogeneity on the log-odds scale; a null on the additive scale does not imply a null on the multiplicative scale.
[reader note] Opt-in YouGov panel with matching to the population; weighting is not described in the text, and generalization claims to US voters rest on that.
