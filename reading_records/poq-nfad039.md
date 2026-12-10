---
paper_id: poq-nfad039
doi: 10.1093/poq/nfad039
title: Public Support for Democracy in the United States Has Declined Generationally
authors: ["Christopher Claassen", "Pedro C. Magalhaes"]
journal: POQ
date: 2023-Fall
source_url: https://europepmc.org/article/PMC/10662659
source_version: publisher version (open access via PubMed Central)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-4 (only captions in text)", "supplementary material (HAPC models, figure S1, S4, convergence diagnostics)", "equations of the IRT model not in the text"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Is the lower support for democracy among younger Americans a life-cycle (age) effect or a generational (cohort) decline, and what do period effects add?

## Setup and estimand
Estimand: smooth cohort (birth-year) effect, age-group effects and survey-year period effects on support for democracy in the US adult population, separated in an age-period-cohort (APC) framework. Linear APC components are not separately identifiable; cohort is a cubic spline, age is four groups, period is survey-year dummies.

## Data
World Values Survey (WVS), US waves 1995, 1999, 2006, 2011, 2017, five items on political systems, pooled respondents 8,819; AmericasBarometer (AB), US, seven surveys 2006 to 2019, one 7-point item on democracy being better than any other form of government, pooled respondents 9,609. Public data, survey weights supplied by the projects used. Figure 1 also draws on Claassen's published dynamic Bayesian estimates for 141 countries.

## Methods
WVS five items combined into a scale with a graded response (IRT) model, then modelled as continuous with linear GAMs; AB item modelled as ordinal with ordered-logit GAMs. Bayesian MCMC in brms/Stan, weakly informative priors, three chains of 2,000 iterations with 1,000 warmup, R-hat below 1.02. Models run with and without controls (party identity, degree, female, white, South, standardized income). Listwise deletion. Hierarchical APC models as robustness check in supplement.

## Assumptions (as stated or clearly required)
- Cohort smooth plus age-group and period dummies identify nonlinear components; the linear part is resolved by the parametrisation, not by data
- Survey weights correct for nonresponse and coverage
- Items measure the same construct across waves and across the two projects
- Missing values are ignorable (listwise deletion)
- Scale scores from the IRT model can be treated as observed outcomes
- Ordinal AB response treated through ordered-logit with proportional odds

## Evaluation design
Descriptive model fits on two separate datasets, checking whether the cohort pattern replicates across them and across with/without-controls specifications; extreme cohorts flagged for lack of common support.

## Key results (with numbers)
- Item trend: 75 percent rejected a strong leader in 1995, 62 percent in 2017; 94 percent agreed democracy is better than any other form in 2006, 71 percent in 2019
- AB: respondents of the Silent Generation more than 80 percent likely to support democracy, those born in the 1970s and 1980s less than 70 percent
- WVS: for those born since the 1980s support is more than half a standard deviation below the Second World War peak
- Age groups show no significant differences once cohort and period are included (e.g. AB model 1 age 30-44 estimate -0.13, SE 0.09; age 60+ estimate -0.11, SE 0.19; WVS model 1 age 60+ 0.02, SE 0.11)
- Period: first wave higher, otherwise little variation (AB model 1 year 2008 -1.03, SE 0.10; WVS model 1 year 1999 -0.30, SE 0.04)
- Conclusion: each cohort born after the 1940s is less supportive than the previous one; millennials not special

## Stated limitations
- Estimates for extreme cohorts rest on lack of common support (no young respondents in earliest cohorts, no old in latest)
- First-wave period effect may be a methods effect
- Linear APC components not separately identifiable

## Stated future work
None stated explicitly.

## Claims and support
Support for democracy has declined generationally in the US | application | figure 2, tables 2 and 3
No life-cycle effect of age | application | figure 3, tables 2 and 3
Decline began with cohorts born after the 1940s, not with millennials | application | figure 2
Period effects are small so decline reflects cohort replacement | application | figure 4
Decline is not easily reversible and prognosis is further decline | argument | conclusions

## Reader notes
[reader note] The central claim of no life-cycle effect and pure cohort replacement rests on the APC identification device (spline for cohort, dummies for age and period). Fosse and Winship (2019) show that the linear trend split among age, period and cohort is determined by the parametrisation; with age as only four coarse groups and period as dummies, the reported null age effect is conditional on that constraint, not data-driven.
[reader note] Age effects with SEs of 0.19 (AB model 1, age 60+) and 0.11 (WVS model 1, age 60+) mean a null is not evidence of absence; an equivalence test or power analysis would be needed to claim no life-cycle effect.
[reader note] Text says little temporal variation, but all later AB year dummies are strongly negative relative to the reference year (for example 2014 at -1.43, SE 0.11), so the first wave differs sharply from every later one; whether the early drop is a method artefact or real is not resolved, and the reading of cohort versus period trend depends on it.
[reader note] Tables 2 and 3 both carry the note saying the results are for the World Values Survey GAM, although table 2 is the AmericasBarometer model: a reporting slip. Model 2 spline variance in table 2 is 0.52 with SE 0.36 versus 0.64 with SE 0.05 in model 1, an unexplained jump in posterior uncertainty.
[reader note] Table 2 N is 9,584 and table 3 N is 8,797 (model 1) against pooled respondents of 9,609 and 8,819; the small gaps are not explained in the text, and the control models drop to 8,902 and 7,474 via listwise deletion, a sizeable loss for WVS that could change composition.
[reader note] The WVS outcome is an IRT scale score treated as observed; uncertainty in the scale is not propagated, so the SEs are probably too small. Ordinal items treated as interval invite the Bond-Lang (2019) critique of ordinal comparisons.
[reader note] Weighting is by supplied weights but no design-based variance (clusters, strata) is used; the Bayesian SEs assume independence of respondents within primary sampling units.
[reader note] Two data sources use different items, scales and years, and the text reports no formal test of whether cohort curves agree; 'replication' is by visual comparison. No multiplicity control or formal comparison of cohort contrasts is given.
