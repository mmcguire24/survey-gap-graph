---
paper_id: ssr-ssresearch-2026-103402
doi: 10.1016/j.ssresearch.2026.103402
title: Impact of subsidized childcare on maternal employment: A comparative study on native and migrant women in Germany
authors: ["Aslihan Yurdakul", "Ibrahim Engin Kilic"]
journal: Social Science Research
date: 2026-09
source_url: https://repository.uantwerpen.be/docman/irua/54603fmotoM3e
source_version: submitted version from institutional repository (University of Antwerp); published version (Social Science Research 139, 103402, CC BY) may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-4 (marginal effects by age and year) not visible in the text file", "Minus signs are lost in the extracted text and Table 2, so signs of coefficients and of the unconditional estimates are inferred from the prose", "Full coefficient tables, placebo (fake policy year) results and the unconditional DD/TD tables are not shown in the paper (available on demand)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does Germany's 2013 Childcare Funding Act, which gives every child from age 1 a partly subsidized childcare place, raise maternal employment, and is the response smaller for first- and second-generation migrant mothers than for natives (H1: smallest for first generation; H2: second generation between first generation and natives)?

## Setup and estimand
Triple-differences (Gruber 1994) design. Treatment group: mothers of children aged 0-2 in 2013-2019, with the child's age window moving from pre-eligibility (under 12 months) to eligible (12-23 and 24-35 months). First control: mothers of children aged 0-2 in 2010-2012. Second control: mothers of children aged 3-5 (no overlap with mothers who also have a 0-2 child), used to net out period shocks. Estimand: effect of eligibility on the probability that the mother is employed, by child age 1 or 2, separately for natives, first-generation and second-generation migrants.

## Data
German Socio-economic Panel (SOEP), annual longitudinal survey, 2010-2019, with monthly employment and child birth dates; migrant samples and oversamples exist. Analytical sample of 11,537 observation-years of 2824 persons aged 18-52 (table N is 20,529 in the regressions); excludes those in education or retired. Natives 6707, first generation 3528, second generation 1302 observations. Public via SOEP application (restricted use licence); the paper's code and full tables are only 'on demand'.

## Methods
Linear probability model and logit, both with random effects and robust errors, with the post-policy period split into child age 12-23 months (Age=1) and 24-35 months (Age=2). Controls: education, German language skills, previous part-time, full-time and unemployment years, mother's employment at age 15, household income net of own labour income, partner, occupation (EGP), age and age squared, health, state and year effects. The year starts at the child's birth; a mother counts as employed in a period if she is employed at least once in it. Placebo check with fake policy dates 2011, 2012, 2014.

## Assumptions (as stated or clearly required)
- Parallel trends in the triple difference: any trend difference between mothers of 0-2 and of 3-5 is the same before and after 2013
- Mothers of 3-5 year olds are not affected by the reform and the 2010-2012 mothers are a valid comparison for 2013-2019 (no change in composition)
- Outcome 'employed at least once in the age window' is comparable across windows and groups
- Random-effects model correctly specified; random effects uncorrelated with covariates
- Unweighted analysis represents the target group effects (SOEP oversampling of migrants ignored)
- Migration group classification and self-reported covariates are error-free

## Evaluation design
Unconditional DD and TD estimates, regression TD estimates (Table 2, pooled, by group, and interacted 'All' models), yearly effects by age (Figs. 2-4), pooled-migrant robustness model, and placebo policy years; no formal test of parallel trends, no event study.

## Key results (with numbers)
- Unconditional DD estimate 0.087 (stated as a decrease in employment probability); after differencing out the first control group the TD estimate is 0.047, still negative; native TD slightly above zero, 0.018; first and second generation negative, 0.056 and 0.018.
- Linear probability, natives: Age=1 0.060 (0.031), Age=2 0.125*** (0.035); in the 'All' model native effect Age=1 0.064* (0.031), Age=2 0.122*** (0.035), i.e. 12.2 percentage points in the second year.
- Pooled linear model not significant: Age=1 0.040 (0.026), Age=2 0.047 (0.028); pooled logit Age=2 0.264*** (0.078).
- First generation LPM: Age=1 0.032 (0.056), Age=2 0.048 (0.055) (sign of Age=2 negative by extraction); second generation Age=1 0.028 (0.093), Age=2 0.013 (0.100).
- Logit marginal effects natives: Age=1 0.100 (0.095), Age=2 0.341*** (0.100); first generation 0.014 (0.099) and 0.012 (0.102); second generation 0.023 (0.145) and 0.083 (0.149).
- Differences from natives, 'All' LPM: 1st gen Age=1 0.028 (0.065), 1st gen Age=2 0.154* (0.064), 2nd gen Age=1 0.059 (0.099), 2nd gen Age=2 0.163 (0.106). 'All' logit: 0.155 (0.226), 0.377 (0.230), 0.211 (0.298), 0.206 (0.307).
- Pseudo-R2 about 0.115 for logit; R2 0.497 pooled LPM. Shares of observations: about 42% treatment, 13% first control, 45% second control.
- Authors conclude: significant effect for natives at child age 2 (12 and 34 percentage points in LPM and logit), none significant for migrants, H1 supported, H2 partly disproved.
- Employment rate among native mothers with secondary or tertiary education 89.62%, versus 76.87% and 79.88% for first and second generation.

## Stated limitations
- Migrant subsamples may be too small, so non-significance may reflect low power
- Only mothers studied, not fathers
- Partner's migration background not examined

## Stated future work
- Larger samples of migrant women
- Effects on fathers' employment
- Role of partners' migration background

## Claims and support
Childcare reform raises native mothers' employment at child age 2 (about 12 percentage points LPM) | application | Table 2, models 1.2 and 1.5
Effect is long-lasting | application | Figs. 2-4 (not seen)
Migrant mothers respond less than natives | application | Table 2, interaction terms mostly insignificant, one 5% result
First generation responds least (H1) | application | point estimates, no direct test
Second generation does not respond more than first (H2 partly disproved) | application | large standard errors, no direct test
Design identifies the policy effect (placebo years insignificant) | simulation | placebo estimates not reported
Universal childcare policies reproduce inequality | argument | interpretation of insignificance

## Reader notes
[reader note] The unconditional DD and TD are negative while the covariate-adjusted effects are positive; the paper explains this by falling employment in the 0-2 group but gives no table, so the headline sign depends on the controls. Controls such as previous employment years, occupation and household income are measured after or around eligibility and may be post-treatment.
[reader note] The central migrant finding is a difference in significance. Natives' coefficient is significant, migrants' is not; this is not a test that the effects differ. The only direct difference test in the table (1st gen & Age=2, 0.154*, LPM) is significant at 5%, yet the text calls the difference insignificant; the logit differences are insignificant. Comparison of first vs second generation (H2) is never tested directly. H1 and H2 are ordered hypotheses (order-restricted inference, Wolak 1989) and should be tested jointly.
[reader note] Text and abstract say the policy 'significantly increases maternal employment', but the pooled LPM is insignificant at both ages (0.040, 0.047) and the text itself says so; only the pooled logit gives significance.
[reader note] Logit 'marginal effects' of 0.341 (Age=2, natives) are almost three times the LPM 0.125 and are described as percentage points (34.2); a random-effects logit coefficient is conditional on the random effect, and the effect of a triple interaction in a nonlinear model is not the interaction coefficient (Ai and Norton 2003, which the authors cite). Which marginal effect is reported is unclear. Models 2.2 and 2.5 give 0.341 and 0.342 but text mixes 11 and 34.2.
[reader note] Sample size is inconsistent: the analytical sample is 11,537 observation-years (2824 persons) but the regressions use N = 20,529, and Table 2 migrant Ns differ between LPM and logit (6075 vs 6067, 2125 vs 2105) without explanation; the second control group (45%) is larger than the treatment group (42%), so the unit of observation (person-age window) is unclear. The footnote saying there are 'enough observations' for the migrant groups conflicts with the conclusion that non-significance may be due to small samples.
[reader note] The placebo test is described but not shown; asserting that insignificant placebo estimates validate the design is weak when the true effects are already imprecise (low power to reject), and with a random-effects model errors are robust but the level of clustering (person, household, state) is not stated. Treatment (13%) and first-control groups are small relative to the second control.
[reader note] SOEP migrant oversamples carry design weights; Table 1 says unweighted averages and the regressions appear unweighted. With effects heterogeneous by origin sample (B, D, M1, M2, M7 differ in cohort and origin), unweighted pooled estimates are not population quantities, and the cluster structure (households, interviewer) is ignored. Attrition, which is higher among migrants in panels, is not discussed.
[reader note] Outcome definition ('employed at least once in the window', including training, mini jobs and internships) mechanically rises with window length and with early re-entry before the first birthday paid leave ends; mothers on maternity leave are coded not employed. Eligibility at 12 months coincides with the end of the Elterngeld period, so the age-1/age-2 timing is confounded with parental-leave institutions; the authors acknowledge this only verbally. Second control (children 3-5) had a kindergarten entitlement since 1996 but also had capacity expansion and may be indirectly affected through siblings. Modern DiD literature (Rambachan and Roth 2023; Callaway and Sant'Anna 2021) would call for an event study and sensitivity analysis; none given. German language skills coded 'high' for natives and second generation by construction, so the covariate has no variation outside first generation.
[reader note] Method has plausible survey relevance (policy evaluation with SOEP weights and panel attrition), so the questions combine the paper's setting with survey weighting and clustering issues.
