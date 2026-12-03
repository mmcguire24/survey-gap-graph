---
paper_id: poq-nfag012
doi: 10.1093/poq/nfag012
title: Perceived Economic Contributions Increase Positivity Toward Undocumented Immigrants
authors: ["Marco M. Avina"]
journal: POQ
date: 2026-Fall
source_url: https://osf.io/ud9k4/download
source_version: OSF preprint, submitted version dated 2026-02-27, CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 to 3 and Figure 5 (plots of estimates) not in text; only captions read", "Supplementary Material (regression tables, heterogeneity, order-effect checks, coefficient equality tests, Independents) not in the text file", "Table 3 and Tables 1-2 extracted with run-together words; numbers read as printed", "Replication data not opened"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Does information about the economic contributions of undocumented immigrants, given either as corrective facts or as individual narratives, raise positive views of them and support for reform, and does this survive explicit illegal status and control for cultural assimilation?

## Setup and estimand
Three pre-registered survey experiments. Study 1: three-arm randomized design (control, facts, narratives) with three 0-1 outcomes (perceived impact on society, path to citizenship, legal immigration levels); estimand is the average treatment effect of each arm vs control, overall and by party. Study 2: forced-choice conjoint on hypothetical immigrants, estimand is the average marginal component effect on being chosen as most beneficial to the US. Study 3: 2x2x2 vignette with a between-respondent individual vs group narrative factor and within-respondent economic and cultural factors; outcome is whether the immigrants should be allowed to remain.

## Data
Studies 1-2: Prolific online sample, 29-30 August 2022, 1,999 respondents after exclusions, quota targets plus post-stratification weights; nonprobability. Study 3: HarrisX omnibus survey, 18-20 April 2023, 2,008 respondents, weighted to national post-strata; panel-based nonprobability. Also a 2023 HarrisX open-ended question to 2,000 Americans, hand-coded. Replication data stated to be public on Harvard Dataverse (public).

## Methods
Randomized assignment; OLS-type regressions of 0-1 outcomes on arm indicators with HC2 robust standard errors (Study 1); conjoint AMCEs with respondent-clustered CR2 standard errors (Studies 2-3); coefficient equality tests between arms and between parties; an additive index of the three outcomes; subgroup analyses by party, ideology, education, income, race; predicted probabilities for stylised profiles.

## Assumptions (as stated or clearly required)
- Random assignment implemented as planned
- Weights and quotas make the opt-in samples comparable to the national population (not tested)
- Survey answers on sensitive topic are sincere, no demand effects (argued via citation and conjoint)
- No carryover from Study 1 into Study 2 (checked by subgroup analysis in the SM)
- Within-respondent vignettes in Study 3 do not interact across tasks
- Ordinal and binary outcomes treated as 0-1 scores with linear effects

## Evaluation design
Pre-registered (AsPredicted) between-subject experiments, conjoint with five attributes and 20,000 profiles from 2,000 respondents, and a within-respondent factorial vignette giving 8,000 respondent-vignette observations. Descriptive checks of fact knowledge and narrative reception.

## Key results (with numbers)
- Study 1 overall: facts raise positive evaluations by 6.5 p.p., path-to-citizenship support by 6 p.p., legal immigration preference by 0.04 units; narratives 13 p.p., 10.4 p.p., 0.06 units.
- Narratives exceed facts on perceived contributions (t = 2.236, p = 0.025), path to citizenship (t = 1.543, p = 0.123), legal immigration (t = 0.732, p = 0.464).
- Summed index: narratives 0.098 vs facts 0.056, equality test t = 1.929, p = 0.054.
- Control group: 85% of Democrats and 24% of Republicans see contribution; 90% and 42% back a path to citizenship.
- Facts: Table 1 average of 3.04 correct out of 5 (Democrats 3.21, Republicans 2.74); approximately 10% all correct, 3% none.
- Narratives rated positively by 85% overall, 95% Democrats, 72% Republicans (Table 2).
- Study 2: illegal alien penalty vs naturalized citizen is 19 p.p. (29 p.p. Republicans, 11 p.p. Democrats); working 40 hours vs unemployed 20 p.p.; 60 hours 26 p.p.; $7,500 vs $500 taxes 19 p.p.; $25,000 taxes 39 p.p. (36 p.p. for Republicans).
- Table 3: Iraqi illegal alien with high contributions chosen with probability 0.74 (0.83 Democrats, 0.64 Republicans); low contributions 0.00; Irish naturalized citizen 0.19 to 0.99.
- Study 3: economic contributions 12 p.p. and cultural assimilation 14 p.p.; Republicans respond more to economic treatment (t = 2.130, p = 0.033) but not cultural (t = 0.481, p = 0.630); individual narrative null overall, positive among Republicans (t = 2.245, p = 0.025).
- Republicans reach 60% support for staying only when high economic, high cultural and individual narrative combine; floor 25%.

## Stated limitations
- Study 1 treatments are bundles (facts or narrative with economic, cultural and person-positivity elements)
- Mechanisms (empathy, emotion) not tested
- Cross-sectional, no effect duration
- Information effects do not spill to the conjoint task

## Stated future work
- Test psychological mechanisms directly
- Longitudinal designs and repeated exposure
- Learn which interventions lead to updating or resistance and among whom

## Claims and support
Facts and narratives raise positivity toward undocumented immigrants overall | simulation / application: randomized experiment, regression estimates | Study 1
Narratives more effective than facts | application, borderline tests (p = 0.025, 0.123, 0.464, index p = 0.054) | Study 1
Economic premiums outweigh the illegal status penalty | application: conjoint AMCEs | Study 2
Economic and cultural narratives work net of each other; individual narratives help only Republicans | application | Study 3
Findings are not compatible with motivated reasoning accounts | argument | Discussion
Social desirability and demand effects are not a concern | citation and conjoint argument | Study 2 text
Information effects do not spill into later tasks | application, in SM | Study 2

## Reader notes
[reader note] Appendix A reports 28 non-consenting of 2,507 invited and calls it a 0.1% refusal rate; 28 of 2,507 is about 1.1% (derived by the reader). Also the text says narrative positive shares ranged between 81 and 90% while Table 2 lists 82% to 91% overall.
[reader note] Table 1 per-statement shares for the full sample sum to 2.98 expected correct, against 3.04 reported; Democrats' sum is 3.17 vs 3.21 (derived). Probably weighting, but the text does not say so.
[reader note] Study 1 has three outcomes, three party subsets, two treatments, plus an index and equality tests, with no multiplicity control (Holm, Benjamini-Hochberg). The key facts-vs-narratives claim rests on one p = 0.025 and an index p = 0.054 read as 'fairly statistically precise'; the other two outcomes are not significant.
[reader note] 'Facts have null effects among Democrats' interpreted as a ceiling effect, and 'no conditioning by education, income, race' are inferences from non-significance; no equivalence tests or power calculations (cf. TOST, Lakens 2017). Differences between subgroups need interaction tests, which are given in places only.
[reader note] Respondents who quit (64) and those removed as bots or cheaters (129) are dropped after consent; if exits are post-treatment and differ by arm, effects are selected. Lee (2009) bounds would address this.
[reader note] The 'legal immigration levels' outcome is a five-point ordinal item rescaled to 0-1; mean differences presuppose interval scaling (Bond and Lang 2019; Schroder and Yitzhaki 2017 on sign reversals).
[reader note] Predicted probabilities of 0.00 and 1.00 in Table 3 and the claim that 'no respondent' sees such a profile beneficial suggest linear-probability extrapolation outside [0,1]; a logit-based AMCE or observed cell shares would be needed for that wording.
[reader note] Prolific and HarrisX are opt-in samples; post-stratification weights fix only observed margins and treatment effects are SATE-like for the panel, and partisan heterogeneity is not necessarily transportable (Egami and Hartman 2023). No design-based sampling variance is available.
[reader note] Study 3 shows each respondent four vignettes in a fixed task; carryover and anchoring across vignettes are not tested in the text, and the vignette outcome is a single binary item.
[reader note] The conclusion that results are 'not compatible' with motivated reasoning goes beyond immediate attitude shifts measured seconds after treatment; durable change is not observed and the author concedes this.
