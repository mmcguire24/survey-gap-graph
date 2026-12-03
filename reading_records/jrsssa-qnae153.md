---
paper_id: jrsssa-qnae153
doi: 10.1093/jrsssa/qnae153
title: Policy effect evaluation under counterfactual neighbourhood intervention in the presence of spillover
authors: ["Youjin Lee", "Gary Hettinger", "Nandita Mitra"]
journal: JRSS A
date: 2026-01
source_url: https://arxiv.org/pdf/2303.06227
source_version: arXiv preprint v1 (submitted version, 10 Mar 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary material (proofs in S1, continuous-treatment extension S2, misspecification simulations S3, multi-period simulations S4, model estimates S5) not in text file", "Figure 1 is only available as axis labels", "some displaced equation layout in extracted text (estimator formulas read by reconstruction)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
What would the effect of a policy on a treated unit (a city) have been if its neighbouring control units had also been directly treated, when no such treated-neighbour configuration is observed?

## Setup and estimand
Panel of units with two periods, binary group indicator A, covariates X, and an exposure mapping h that marks controls adjacent to a treated unit and treated units fully surrounded by treated units. Potential outcomes depend on (own treatment, neighbourhood exposure). Target: the average offset treatment effect on the treated (AOTT), the effect on the treated with all neighbours treated, equal to the ATT minus an offsetting effect.

## Data
Simulated data (n = 500, 1000, 2000; 1000 replications). Application: IRI store-level supermarket unit sales of taxed beverages in 4-week periods, 26 periods ending 2016 to 2017, with 13 stores in Baltimore, 15 in neighbouring counties of Philadelphia, 26 in Philadelphia; zip-code level census covariates. Access: proprietary retail scanner data (IRI); census covariates public.

## Methods
Difference-in-differences with conditional counterfactual parallel trends, an assumption that the offsetting effect equals minus the conditional spillover effect on neighbouring controls (at the same X), IPW and doubly robust estimators with multinomial propensity scores, efficient influence function, and time-averaged extension to multiple periods.

## Assumptions (as stated or clearly required)
- Exposure mapping known and fixed (controls adjacent to treated units are known)
- Potential outcomes depend only on own treatment and the mapped exposure; consistency
- Positivity of each exposure group given X
- Conditional counterfactual parallel trends of treated and of neighbouring controls with isolated controls
- Counterfactual offsetting effect: offset on treated equals minus spillover on neighbouring controls given X
- i.i.d. units; linear error structure
- Baltimore serves as the non-neighbouring control

## Evaluation design
Monte Carlo with two covariates, multinomial treatment-group model, heterogeneous spillover effects; three scenarios (all correct, outcome model wrong, propensity model wrong), bias, influence-function SE and 95% CI coverage. Application to Philadelphia beverage tax for two beverage sizes.

## Key results (with numbers)
- Simulation truth: ATT -0.708, offsetting effect -0.183, AOTT -0.526
- Table 3, n = 500: bias 0.029, SE 0.456, coverage 0.941 (all correct); bias 0.055, SE 0.781, coverage 0.942 (outcome wrong); bias 0.007, SE 0.244, coverage 0.940 (propensity wrong)
- Table 3, n = 2000: bias -0.001, SE 0.235, coverage 0.951; bias 0.027, SE 0.434, coverage 0.944; bias 0.009, SE 0.121, coverage 0.938
- Toy example: marginalized offsetting effect -0.275 versus ATN 0.372
- Individual-size beverages: ATT -5291 [-6003, -4579], ATN 4693 [2697, 6688], offsetting 2334, AOTT -2957 [-3888, -2026]
- Family-size beverages: ATT -28416 [-31024, -25807], ATN 10886 [8945, 12832], AOTT -20898 [-23830, -17966]
- Authors conclude the tax effect remains significant even if neighbours were also taxed

## Stated limitations
- Units assumed i.i.d.; spatial dependence not modelled
- Outcome model linear in errors; nonlinear DiD may violate parallel trends
- Offsetting-effect assumption may not hold if spillover depends on post-intervention covariates
- Store distance to border unknown (de-identified), zip-code approximations
- Only supermarkets analysed; substitution to other retailers ignored

## Stated future work
- Generalizability and transportability of policy effects to populations with different covariate compositions and neighbourhood treatment patterns
- Synthetic control when several non-neighbouring controls exist
- Pooling interventions across years, tax rates and demographics

## Claims and support
- Doubly robust estimator consistent if either nuisance model is correct | proof | Theorem 3.2 (proof in supplement)
- Estimator attains the semiparametric efficiency bound when both models correct | proof | Theorems 3.3, 3.4
- Bias near zero and near-nominal coverage under misspecification of either model | simulation | Table 3
- Roughly half of spillover would return to Philadelphia for individual-size beverages | application | Table 5
- Tax effect remains significant under treated neighbours | application | Table 5
- Offsetting effect identified from neighbouring-control spillover given X | argument | Assumption 2.5 and toy examples

## Reader notes
[reader note] Assumption 2.5 is untestable: no unit is observed with neighbourhood exposure (1,1), so the key identification rests on a covariate-comparability argument. No sensitivity analysis is offered, and the application defends it only with advertising anecdotes.
[reader note] Table 5 prints the offsetting-effect intervals with endpoints reversed (for example [-1900, -2768]), and the text gives AOTT -2959 for individual size while the table gives -2957. Reporting inconsistency.
[reader note] The sign convention of the offsetting effect is inconsistent: Equation 4 defines it as E(Y(1,0)-Y(1,1)), so it is negative in Table 5 and AOTT = ATT minus offset; the estimators later use delta = -offset and AOTT = ATT + delta.
[reader note] The data-generating text defines Y(0,0) for groups (0,0), (0,1), (1,1) with a group effect list for (1,0), apparently a typo for (1,0).
[reader note] In Table 3 the SE in scenario (c) is about half the SE in scenario (a) at each n, although (a) has both models correct and the paper claims local efficiency there. This suggests (a) is not efficient in finite samples or the models differ in dimension; unexplained. Scenario (b) bias does not clearly shrink with n (0.055, 0.030, 0.027).
[reader note] The influence-function SE treats units as i.i.d. but the application has 26 treated stores in one city, 15 neighbouring and 13 Baltimore stores with a single treated cluster; spatial and common-shock dependence make the reported intervals likely too narrow (cf. Bertrand, Duflo, Mullainathan 2004; Conley and Taber 2011 for few treated clusters). Baltimore as the single comparison city also drives parallel trends.
[reader note] Derived check (mine): the toy-example 0.275 and 0.372 reproduce from Table 1 as the X-weighted averages under the treated and the neighbouring-control distributions respectively.
[reader note] No multiplicity control across two outcomes and four estimands; positivity is argued only qualitatively (Philadelphia has no covariate-matched Baltimore stores shown). Estimators for the multi-period case rely on T pre and T post periods with a parallel-trend assumption across all pairs, which Sant'Anna and Zhao (2020) style tests could probe.
