---
paper_id: obes-obes-70138
doi: 10.1111/obes.70138
title: The Effect of a Miscarriage Compared to a Completed Pregnancy on Mental Health Care Use, Labour Market and Family Outcomes
authors: ["Pieter Bakx", "Pilar Garc\u00eda-G\u00f3mez", "Sara Rellstab"]
journal: Oxford Bulletin of Economics and Statistics
date: 2026-10-27 (online)
source_url: https://pure.eur.nl/ws/files/270344270/Oxf_Bull_Econ_Stat_-_2026_-_Bakx_-_The_Effect_of_a_Miscarriage_Compared_to_a_Completed_Pregnancy_on_Mental_Health_Care_Use_.pdf
source_version: publisher version of record (open access, CC BY-NC-ND), EUR repository copy
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (only axis labels and captions extracted, so plotted estimates are not seen)", "appendix tables A1-A12 and figures A1-A3 are not in the text file", "equations extracted legibly but spacing is garbled"]
read_date: 2026-12-11
record_version: 1
---

## Research question
What is the effect of a miscarriage on women's and partners' mental health care use, on women's paid work and on whether the couple lives together, both before-after and relative to women whose pregnancy is completed?

## Setup and estimand
Event-study effects beta_k by year relative to the event (k from -2 to 2, reference k=-1) of a miscarriage, estimated first within the miscarriage group and the completed-pregnancy group separately, then as a direct contrast of the two groups. Event time zero is the year of hospital treatment of the miscarriage, and for completed pregnancies the calendar year of the two-month pregnancy mark.

## Data
Linked Dutch administrative microdata from Statistics Netherlands (CBS): hospital records of miscarriages 2011-2016, birth records, mental health care expenditure and dispensed psychotropic drugs (ATC N05A, N05B, N05C, N06A), tax-register paid work, household links. Yearly panel 2009-2018. Women aged 20 to 45, childless with no recorded prior miscarriage. N is 13,347 women with a miscarriage and 385,077 with a completed pregnancy. Restricted access (non-public microdata).

## Methods
Two-way fixed-effect event study with individual fixed effects and 2-year age-group dummies (Eq. 1); estimated by cohort and aggregated with cohort-size weights as in Sun and Abraham, bootstrap standard errors with 50 replications, clustered at individual level. Completed-pregnancy comparison group chosen by coarsened exact matching (age, calendar year, fertility treatment, employment at t-1, income quintiles). Direct comparison adds calendar-year effects and sets event time to zero for the comparison group (Eq. 2). Descriptive splits by time to first child and by age 40+.

## Assumptions (as stated or clearly required)
- - Cohort-specific parallel trends absent treatment and no anticipation
- - Miscarriages are quasi-random conditional on age and risk factors; individual fixed effects remove time-invariant confounders
- - Hospital-treated miscarriages are a usable sample and the event year is correctly assigned despite unobserved gestational week
- - Women with a completed pregnancy, matched by CEM, give a valid counterfactual after conditioning on observed covariates
- - Care use measures mental health burden; partner defined by household composition at event time

## Evaluation design
Applied analysis of administrative data. Pre-trend coefficients inspected graphically and by cohort (appendix); balance checked by standardised differences below 0.1; subgroup analyses by timing of first child and women aged 40+; comparison with Jacob et al. and Kalsi and Liu.

## Key results (with numbers)
- Against completed pregnancies, in the year of the miscarriage women are 1.7 percentage points more likely to use any mental health care, 1.1 percentage points more likely to use therapy (16%) and 0.7 percentage points more likely to use psychotropic drugs (10%).
- The therapy effect does not persist longer than a year; partners show no change in mental health care use.
- Within the miscarriage group, any paid work falls by 4.5 percentage points in the 2 years after, versus 6.5 percentage points for women with a completed pregnancy.
- Relative to completed pregnancies a couple is 2 percentage points less likely to live together after a miscarriage.
- Paid work relative to completed pregnancies is higher after the event, but 2 years before the event it was significantly higher than in the reference year (negative pre-trend); cohorts 2011, 2013, 2015 show pre-trends, 2014 and 2016 do not.
- 55% of the completed-pregnancy group give birth in event year one; 97% of women have not had a child by event time zero.

## Stated limitations
- - Selection of subsequent fertility is endogenous (post-treatment conditioning)
- - Mental health is not observed directly, only care use
- - Women aged 40+ subgroup is small (917 women), low power
- - Pre-trends in paid work and living together for some cohorts and subgroups
- - Gestational week not observed; some prior miscarriages unobserved

## Stated future work
- - Large-scale survey data to capture the full mental health burden
- - Evaluation of paid miscarriage leave

## Claims and support
- A miscarriage temporarily raises women's therapy use relative to completed pregnancy | application | Section 5.2.1, Figure 5
- Partners' mental health care use is unaffected | application | Figure 6
- Paid work rises relative to completed pregnancy because the comparison group declines faster | application | Section 5.2.2, Figure 7, cohort tables
- Couples are less likely to live together after a miscarriage | application | Figure 7, Section 6.1
- Effects are strongest among women still childless two years later | application (descriptive, endogenous split) | Section 6.1
- Miscarriage is an invalid instrument for delayed childbirth because it affects mental health and couple stability | argument | Discussion
- Quasi-randomness of miscarriage given age | citation | Section 4.1

## Reader notes
- [reader note] Event time zero is defined differently in the two groups (hospital treatment year versus calendar year of the two-month mark computed as 7 months before birth), so the comparison group is defined by a future outcome (live birth) and an assumed timing; annual aggregation limits but does not remove misalignment.
- [reader note] Only miscarriages treated at hospital are observed (the paper says about 35% of miscarriages per year are covered), so the treated sample may be selected on severity or on care-seeking, which is correlated with the outcome (mental health care use).
- [reader note] Pre-trend in paid work at event time -2 is significant in the direct comparison and in three of five cohorts; the paper cites Freyaldenhoven et al. extrapolation in a footnote only, no honest-DiD sensitivity (Rambachan and Roth 2023) is shown. Only two pre-periods are available, so pre-trend tests have low power.
- [reader note] Bootstrap with 50 replications is thin for standard errors and confidence bands at 99%; CEM weights appear to be treated as fixed in the bootstrap (not stated).
- [reader note] Text says couples live together more after the event in the separate analysis and less in the direct comparison; consistent, but the sign in Section 5.1.2 is flagged as possibly driven by pre-trends.
- [reader note] The abstract says the reduction in living together is a result, while Section 5.1.2 notes the pre-trend; the 2 percentage point figure rests on cohorts without pre-trends only in the direct comparison.
- [reader note] Method transfer: the Sun-Abraham plus matching event study could be carried to household panel surveys (attrition, weights), where the paper's iid, no-weight, full-observation setup fails.
