---
paper_id: jrsssa-qnae086
doi: 10.1093/jrsssa/qnae086
title: Optimal risk-assessment scheduling for primary prevention of cardiovascular disease
authors: ["Francesca Gasperoni", "Christopher H. Jackson", "Angela Wood", "Michael J. Sweeting", "Paul J. Newcombe", "David Stevens", "Jessica Barrett"]
journal: JRSS A
date: 2025-07
source_url: https://europepmc.org/article/PMC/12256122
source_version: publisher published version via PMC (hybrid open access)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["online supplementary material (Sections 1-5, sensitivity tables, validation results) not in text", "Figures 1-4 not visible; only captions", "equations extracted symbol by symbol, reconstructed by reading", "Tables 1 and 2 of the supplement, cited for the count of people not crossing the threshold, not seen"]
read_date: 2026-12-03
record_version: 1
---

## Research question
When should an individual without prior cardiovascular disease (CVD) be re-assessed for CVD risk, given age and current and predicted risk factors, if the aim is to balance CVD-free life years against the costs of visits and statins?

## Setup and estimand
At each landmark age (40, 45, ..., 80) the landmark cohort is people alive, CVD-free and statin-free. For each person a net benefit (NB) is computed for each fixed visit interval f (every 1 to 10 years) over a 10-year horizon: NB = QALY x willingness to pay minus cost. Statins are assumed to start at the first scheduled visit after the person's predicted 5-year CVD risk exceeds 5%. The estimand is the person- and age-specific optimal interval, the argmax of NB over the F schedules. People already above 5% at the landmark are excluded.

## Data
Clinical Practice Research Datalink (UK primary care electronic health records, said to cover about 6.9% of the UK population) linked to Hospital Episode Statistics and ONS mortality. 2,610,264 patients and 39,189,729 measurements (BMI, HDL cholesterol, systolic blood pressure, smoking, total cholesterol); after exclusions 1,971,002 individuals (914,951 men, 1,056,051 women) from 406 GP practices. Practices split at random: 263 practices with 1,337,380 individuals for derivation and 135 practices with 633,622 for validation. Access: restricted (licensed CPRD data).

## Methods
- Net benefit function: QALY(tau) = EFLY without statins + u_s x EFLY with statins; cost = statin cost x years on statins + visit cost x expected number of visits.
- Expected visits are k* until statin start, or 1 + 10/interval if the threshold is never crossed.
- Stage 1: multivariate linear mixed model (random intercept and slope, correlated across risk factors) of smoking, SBP, total cholesterol, HDL and BMI against age; BLUPs from past data only.
- Stage 2: Cox model at each landmark with known time-fixed and medication/disease factors plus BLUPs; survival without statins from the baseline hazard; survival with statins via hazard ratio theta applied after initiation.
- Extension: BLUPs at each future time s in {La, La+1, ..., La+10} in a landmark sub-cohort of those still alive and CVD-free, a Cox model at each s with 5-year censoring, 5-year risk by equation (10), crossing time by linear interpolation between yearly risks.
- Validation with dynamic concordance index and dynamic Brier score on the validation practices; men and women analysed separately.

## Assumptions (as stated or clearly required)
- Statin initiation happens exactly at the first visit after predicted 5-year risk exceeds 5%, with full compliance
- Statin hazard ratio theta fixed at 0.8 from a trial meta-analysis, applied to all people
- Linear trends in longitudinal risk factors; multivariate normality including smoking
- Deaths are censored, no competing risk modelled
- Proportional hazards within each landmark and prediction time
- Visit schedule fixed in advance and maintained over 10 years; no visits after statin start
- Missing risk factor values are handled by the mixed model (implicitly ignorable given observed data)
- Cost per QALY threshold of NICE applies to the restricted 10-year outcome

## Evaluation design
Application to CPRD with derivation/validation split by practice; NB evaluated for 10 schedules at each landmark; one-at-a-time sensitivity analysis over lambda, u_s, c_s, c_v (reported only in the supplement). No simulation with known truth, no comparison against observed outcomes of schedules.

## Key results (with numbers)
- Parameters used: lambda = 25,000 pounds/year, u_s = 0.997, c_s = 150 pounds/year, c_v = 18.39 pounds/visit; F = 10 schedules; f = 5 matches NICE.
- Example in Figure 1: expected visits are 6 for a 2-year schedule and 4.33 for a 3-year schedule when the threshold is never crossed.
- At age 40, 93.09% of women and 78.68% of men are low risk; 483 (0.31%) women and 995 (0.76%) men are high risk.
- At age 40, a 10-year schedule is optimal for 154,460 (99.56%) women and 125,787 (96.18%) men.
- Among high-risk people at age 40, 109 women and 8 men still get a 10-year schedule because of flat predicted risk profiles.
- At age 40, 5-year risk not expected to cross 5% for 143,891 of 144,419 low-risk women and 100,271 of 102,895 low-risk men.
- Very high risk at age 40: 360 (0.23%) of 155,497 women and 767 (0.58%) of 131,548 men, excluded.
- The most frequent optimal interval shifts from every 10 years to every year as landmark age increases; high-risk women at 65 and men from 55 mostly get every 1 to 3 years.
- Risk bands for the 5-year risk: low if at most 1.25%, medium-low up to 2.5%, medium-high up to 3.75%, high up to 5%, very high above 5%.
- Sensitivity: results reported as robust; higher lambda favours intermediate frequencies, higher statin price favours less frequent visits (details only in supplement).

## Stated limitations
- Schedules assumed maintained over the 10-year horizon
- Full statin compliance assumed
- Deaths censored, no competing risks
- Linear risk factor trends may not hold up to 10 years ahead
- NB covers only 10 years and omits costs of further interventions and time living with CVD
- NB cannot handle very-high-risk people

## Stated future work
- Modified or time-dependent theta for non-adherence
- More flexible mixed models
- Competing risk or multi-state model
- NB that includes death
- Recommend type of measurement for older, very high risk people
- Landmarking 2.0 extension

## Claims and support
- Lower-risk people can be assessed every 5 years or more rarely | application | Section 4.1, Table 1
- Time-varying risk factors are needed to separate frequent schedules among high-risk people | application | Section 4.1 (no ablation shown in text)
- Two-stage landmarking extended with future BLUPs gives crossing time | argument | Section 3.3; validation in supplement only
- Results are robust to NB parameters | application | Section 4.2, supplement only
- NICE 5-year schedule from 40 may be suboptimal | argument | Section 5, no cost-effectiveness comparison with f = 5 reported in text

## Reader notes
- [reader note] The text says 406 GP practices but the derivation and validation practices (263 and 135) add to 398; the individual counts do add to 1,971,002. A reporting inconsistency.
- [reader note] The optimum is computed from a point prediction of the crossing time; uncertainty in the BLUPs, baseline hazard and coefficients is not propagated, so no interval or probability of choosing the stated schedule is given. Bootstrap over practices would give it.
- [reader note] Statin start is assumed at the crossing of a 5-year risk of 5%, not the NICE rule of 10% 10-year risk, and treatment effect is a single hazard ratio of 0.8 for everyone; both drive the result that intensive schedules win for crossers, since earlier start always shortens time untreated.
- [reader note] For people who never cross, the choice reduces to the minimum expected visits, so the 10-year schedule is optimal by construction; the 99.56% and 96.18% figures partly reflect the model design, not data.
- [reader note] BLUPs for the Cox model use past data only, but the mixed model is fitted with future data too; with informative visit timing in EHR (sicker people measured more), missingness is likely not ignorable, and Schafer (1997) does not cover this.
- [reader note] Landmark Cox models treat BLUPs as fixed covariates, ignoring their estimation error (regression calibration issue, as in Paige et al. 2018 two-stage landmarking); coefficients are attenuated or biased.
- [reader note] Deaths censored while the horizon includes ages up to 80 plus 10 years: censoring at death inflates event-free time, biased upward in older cohorts (Fine-Gray / Aalen-Johansen subdistribution view).
- [reader note] The validation split by practice is sound but validation metrics are only in the supplement, and no calibration of the 5% crossing is shown; the NB decision depends on calibration near 5% rather than discrimination.
- [reader note] No comparison of optimal schedules with realised outcomes; the optimality is model-based only, and sensitivity covers one-at-a-time changes, not theta or the 5% threshold.
