---
paper_id: ssr-ssresearch-2026-103444
doi: 10.1016/j.ssresearch.2026.103444
title: Neither settling nor conforming: expectations and reactions to low quality jobs of migrant-origin workers in the Netherlands
authors: ["Leandro Iv\u00e1n Canzio", "Valentina Di Stasio"]
journal: Social Science Research
date: 2026-11
source_url: https://osf.io/hjr9t/download
source_version: submitted version (SocArXiv/OSF preprint, dated August 2026, CC BY-NC-ND); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-3 are images; only the numbers quoted in the text were seen", "Appendix (Tables A.1-A.3, H.1-H.3, Figures C, D, E.1-E.3, G, Sections F and G) not in the text file", "Exact wording of the satisfaction items and the wage mismatch construction (in Appendix) not seen"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Do migrant-origin workers (first and second generation) in the Netherlands hold lower job quality expectations, react less with dissatisfaction when expectations are unmet, and translate dissatisfaction less often into turnover intentions and actual job changes than native-origin workers? If so, supply-side adaptation would explain part of their concentration in low-quality jobs.

## Setup and estimand
Three hypotheses. H1: lower wage and working-hours expectations among migrant-origin workers. H2: weaker dissatisfaction when expectations are unmet (mismatch x migrant status interaction). H3a/b: weaker link from dissatisfaction to turnover intentions (active job search) and to a job change in the next 12 months. The estimands are group differences (random-effects) and group differences in slopes (interaction coefficients, RE and FE). Associations only; no causal claim is made for migrant status.

## Data
LISS panel (Netherlands), 17 annual waves of the Work and Schooling module, 2008-2024, fielded April-May. Access: restricted (available after request to the data holder), with a replication package on OSF. Employees with a single job. Analytical sample from 11,094 observations and 3,744 individuals (wage variables, of which 7.32% first-generation and 7.21% second-generation migrants) to 40,601 observations and 9,671 individuals (job dissatisfaction variables, 8.74% first-generation and 9.43% second-generation migrants). Wage expectation is the log of the expected full-time net yearly wage for a similar person; hours expectation is the log of desired weekly hours; satisfaction items are 0-10 single items, reverse-coded and standardized; job change is observed between t and t+1.

## Methods
Random-effects (equation 1 for H1; equation 2 for H2-H3) and individual fixed-effects (equation 3) regressions, linear probability models for binary outcomes, standard errors clustered by individual. Controls: age, age squared, survey year, plus education and gender in RE only. Each covariate is interacted with the independent variable and with migrant status. Robustness: permanent workers only with occupation and recent unemployment added; four-way Western/non-Western split; job search intensity among active searchers.

## Assumptions (as stated or clearly required)
- Employed-only sample: selectivity is judged by comparing migrant-native outcome gaps in the sample, no formal correction
- Parsimonious covariates chosen to avoid mediators and colliders
- Single-item satisfaction and expectation measures are comparable across migrant groups
- Linear probability model adequate for binary outcomes
- Wage question captures expectations rather than other aspects of a similar person
- Job change in the next year reflects realized turnover intentions

## Evaluation design
Observational panel regression; hypotheses accepted or rejected by whether coefficient estimates are significant; robustness by respecification and subsample. No simulation and no multiplicity adjustment.

## Key results (with numbers)
- H1 rejected: no significant wage-expectation difference for either group; first-generation workers expect to work more hours (β = 0.047, about 4.7% more hours); no hours difference for second generation.
- H2 rejected: RE job dissatisfaction when wages are below expectations is stronger for first-generation (β = 0.093) and second-generation (β = 0.103); no significant interaction for wage dissatisfaction.
- Hours mismatch and job dissatisfaction: first generation FE β = 0.114, p-value = 0.077, RE β = 0.097, p-value = 0.070; second generation FE β = -0.125, RE β = -0.086.
- Hours mismatch and hours dissatisfaction: first generation RE β = 0.088, p-value = 0.074; FE not significant.
- H3a rejected: second-generation turnover intentions slightly more reactive to job dissatisfaction (RE β = 0.015, p-value = 0.06 5); dissatisfaction with type of work, second generation RE β = 0.016, p-value = 0.056.
- H3b partly accepted: first generation less likely to change jobs after job dissatisfaction (FE β = -0.039; RE β = -0.032), after wage dissatisfaction (FE β = -0.020; RE β = -0.014) and after dissatisfaction with type of work (FE β = -0.023; RE β = -0.022); no difference for second generation.
- Both groups apply for more jobs than natives; first generation uses more search methods.
- Wage gap: only first-generation migrants earn significantly less in the sample.

## Stated limitations
- Wage expectation question asks about a similar person, may not reflect migrant background
- Hours measure is closer to aspiration than expectation
- Only wage and hours facets in the main analysis
- Employed-only sample under-represents low-paid second-generation migrants
- Dutch institutional context limits generalization
- Reference-group explanation is speculative
- Power reduced in the four-way split

## Stated future work
- Better measures of expectations
- Job security and job content facets
- Other institutional contexts
- Direct tests of reference groups and of workplace interaction

## Claims and support
Migrant-origin workers do not hold lower wage or hours expectations | application | Figure 1, Table H.1
Migrant-origin workers are not less dissatisfied when expectations are unmet | application | Figure 2, Table H.2
Similar turnover intentions given dissatisfaction | application | Figure 3, Table H.3
First-generation migrants less likely to change jobs despite similar intentions | application | Figure 3, FE and RE
Results are not driven by selection into employment | argument | indirect comparison of gaps in the sample
Under-representation of low-paid second generation is unlikely to alter conclusions | argument | first-generation comparison
Migrant disadvantage is better explained by demand-side constraints | argument | discussion, indirect evidence on job search intensity
Shared reference groups at work explain similarity | none | stated as speculative

## Reader notes
[reader note] Several conclusions rest on non-significance (no difference in expectations, similar intentions). Absence of significance is not evidence of equivalence; the paper reports no equivalence tests or minimum detectable effects, so with 3,744 individuals and about 7% in each migrant group power is unclear (Lakens 2017, TOST).
[reader note] Marginal p-values (0.077, 0.070, 0.074, 0.056) are described as differences, while the text then rejects hypotheses; many interaction tests across outcomes, groups and RE/FE models are run with no multiplicity control, and the same effects are read inconsistently as support or as noise.
[reader note] The paper treats second-generation hours-mismatch results (FE β = -0.125, RE β = -0.086) as limited support for H2 and calls them paradoxical without reporting their p-values in the text.
[reader note] The introduction says migrants are more likely to express turnover intentions when dissatisfied, while the results reject H3a on the basis of similar intentions; the text also refers to turnover intentions in the 'right column' for the wage panel although intentions are in the left column. Reporting inconsistencies of this kind should be checked against Table H.3.
[reader note] LISS is a probability-based online panel with attrition and nonresponse; no weights, attrition analysis or design-based variance are mentioned, and the job-change outcome is coded missing for those inactive at t+1, a further selection step.
[reader note] Linear probability models with individual fixed effects and interactions for a rare event such as job change can give fitted values outside [0,1] and heterogeneous-effect bias; no logit or conditional logit comparison is shown.
[reader note] Employment selection is argued away by observing that migrants in the sample have worse outcomes; this does not bound the bias. Lee (2009) bounds or a sensitivity analysis would be the standard tool.
[reader note] FE estimates of the mismatch x migrant status interaction rely on within-person change in mismatch; the migrant main effect is absorbed, so FE and RE answer different questions, and agreement between them is not tested (Hausman-type check).
[reader note] Single-item satisfaction scales are compared across groups as cardinal and standardized; measurement invariance and differential item functioning across migrant status are untested (A.cardinal_scale, A.invariance).
