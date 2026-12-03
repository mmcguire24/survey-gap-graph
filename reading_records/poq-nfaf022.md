---
paper_id: poq-nfaf022
doi: 10.1093/poq/nfaf022
title: How Different Mixed-Mode Data Collection Approaches Impact Response Rates and Provision of Biomeasure Samples
authors: ["Tarek Al Baghal", "Jonathan Burton", "Thomas F. Crossley", "Michaela Benzeval", "Meena Kumari"]
journal: POQ
date: 2025-Summer
source_url: https://europepmc.org/article/PMC/12369939
source_version: publisher version (open access, PubMed Central copy)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material sections A to C (questionnaire, cell sizes by feedback and incentive, covariate summaries) not in the text file", "Tables 2 to 6 were flattened by extraction; cell alignment was reconstructed by reading order", "No figures present in the text"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do three randomly allocated designs for a biosocial survey (nurse-led, interviewer-first, web-first) differ in survey response, and in the return of dried blood spot (DBS) and hair samples?

## Setup and estimand
Households in the Understanding Society Innovation Panel wave 12 were randomly and equally allocated to one of three designs. Estimands are intention-to-treat differences in AAPOR RR2 response and in sample return (sample plus signed consent form) by allocated design. A second, non-experimental analysis conditions on the realised response mode among respondents.

## Data
Understanding Society Innovation Panel wave 12 (IP12), Great Britain adults aged 16 and over, stratified clustered probability sample of 120 postcode sectors (60 clusters used for degrees of freedom). Fieldwork July 11 to November 24, 2019. Issued sample n = 4,251 adults; respondents n = 2,162. Replication data on OSF and UK Data Service (public or registered access); cost figures are proprietary and only relative costs are shown.

## Methods
Randomised allocation of households to designs, with a crossed random feedback offer and varying incentive structures. Survey-weighted logistic regression (PROC SURVEYLOGISTIC) accounting for stratification and clustering, no nonresponse weights, listwise deletion, Wald F tests with post-hoc pairwise contrasts. Separate logistic models of response per design on available frame covariates, and logistic models of sample return on realised mode plus survey and respondent covariates. Relative cost comparison with the nurse design as baseline.

## Assumptions (as stated or clearly required)
- Households were randomly assigned and the allocation was implemented as planned (intention-to-treat)
- Covariates available for all issued cases (age, sex, urban, region) are enough to compare nonresponse bias across designs
- For the mode-of-response analysis, controls for survey and respondent characteristics are enough to isolate a mode effect (not tested; mode of response is not randomised)
- All noncompleted kits are treated alike, although inability (for example short hair) is not observed outside the nurse design

## Evaluation design
Three-arm randomised experiment with ITT comparison of response and of sample return. Observational analysis among responders by realised mode. Descriptive relative cost table.

## Key results (with numbers)
- Response by allocated design: nurse 49.7%, interviewer-first 48.2%, web-first 54.6%; omnibus F(2,59) = 3.18, p = 0.049
- Web-first beat interviewer-first (p = 0.019) and nurse (p = 0.016); nurse vs interviewer-first p = 0.099
- ITT DBS return: nurse 35.6 percent, interviewer-first 20.9 percent, web-first 16.3 percent; F(2, 59) = 51.83, p < 0.0001
- ITT hair return: nurse 29.0 percent, interviewer-first 16.6 percent, web-first 13.8 percent; F(2,59) = 37.15, p < 0.0001
- Interviewer-first vs web-first return: DBS p = 0.006, hair p = 0.052
- Return by realised mode (DBS, hair): nurse 74.3 percent and 60.4 percent; interviewer 39.8 percent and 31.8 percent; web 31.2 percent and 26.6 percent
- Adjusted logistic coefficients vs nurse for DBS: interviewer -1.525, web -1.901; for hair: interviewer -1.341, web -1.500. Text reports nurses 4.59 times more likely than interviewers and 6.71 times more likely than web for DBS, and 3.72 and 4.46 times for hair
- Feedback offer raised return of both samples (DBS p = 0.018, hair p < 0.001); incentive amount and time in sample were not significant
- Relative cost per interview, nurse = 100%: interviewer-first 71.3%, web-first 44.9%; cost per sample: interviewer-first 109.5%, web-first 92.7%

## Stated limitations
- Mode of response is not experimental, so the return analysis by realised mode is not causal
- Findings from a longitudinal panel may not carry over to cross-sectional surveys
- Nurse-with-follow-up and web-first-with-visit variants were not tested
- Ability to give a sample (for example hair length) is not observed in interviewer and web modes
- Few covariates available for the full issued sample

## Stated future work
- Larger incentives conditional on sample return and more reminders to kit recipients
- Qualitative work on why people decline to provide samples
- Other design variants such as nurse with interviewer or web follow-up

## Claims and support
- Web-first yields the highest survey response | simulation | ITT experiment, Table 2 (omnibus p = 0.049, pairwise p-values unadjusted)
- Nurse and interviewer-first response rates do not differ detectably | application | post-hoc contrast p = 0.099, Table 2
- Nurse design gives the highest return of DBS and hair samples, web-first the lowest | application | ITT experiment, Table 4
- Nonresponse bias is similar across designs | argument | similar signs and significance of covariates in Table 3, no formal test of design-by-covariate interaction
- Mode of response remains strongly related to sample return after controls | application | Table 5 (observational)
- There is a trade-off between survey response and biomeasure return | argument | contrast of Tables 2 and 4
- Interviewer-first offers a balance of cost and conversion to samples | argument | Table 6

## Reader notes
- [reader note] Allocation counts (1,224, 1,143 and 1,328 adults, summing to 3,695) are given for a base sample of 3,693 eligible adults, while response rates and ITT analyses use n = 4,251 issued adults; Table 3 sample sizes sum to 4,222. The denominators are never reconciled. Dividing Table 2 respondent counts by the stated allocation counts does not reproduce the reported rates (for example 709/1,328 is about 53.4 percent, not 49.7 percent), so the reported RR2 must use a different base.
- [reader note] Table 4 'Observed N' appears to be the number of returned samples, not the denominator; the ITT nurse DBS count (508) differs from the nurse-mode count (503), which is plausible but not explained.
- [reader note] The headline response result is marginal: omnibus p = 0.049 with three unadjusted post-hoc contrasts. Holm adjustment of the stated p-values (0.016, 0.019, 0.099) would keep the two web-first contrasts below 0.05 (adjusted about 0.048 and 0.038, my computation), but the margin is thin and the design-based F with 59 denominator degrees of freedom from 60 clusters is fragile. No power statement is given for the 'no difference' nurse vs interviewer-first finding, which is read as evidence of equality (a failure to reject is not equivalence; see TOST, Schuirmann 1987).
- [reader note] Odds ratios in the text do not exactly match exponentiated Table 5 coefficients: exp(1.901) is about 6.69 (text 6.71), exp(1.341) about 3.82 (text 3.72), exp(1.500) about 4.48 (text 4.46). Derived by the reader; small, but a reporting inconsistency. Table 5 also has a p-value printed as 0.0, a standard error of 0.0317 for Wales in Table 3 (likely 0.317) and p printed as 0837.
- [reader note] The nurse arm bundles several features (clinician, sample taken at the visit, no web bonus incentive, longer visit), so the experiment identifies the effect of a whole package and not of nurse-ness; the extra web bonus incentive was not offered to nurse cases, a design difference that is not randomised.
- [reader note] ITT sample return conflates response with return conditional on response. The conditional comparison by realised mode is subject to post-randomisation selection; design-based bounds (Lee 2009 trimming, principal stratification) could bound the effect of design on return among always-responders, but are not used.
- [reader note] Text on Table 6 says interviewer-first has 'a higher cost efficiency in converting survey responses to DBS samples', yet its cost per sample (109.5%) exceeds the nurse baseline and web-first (92.7%); the verbal conclusion contradicts the table. No uncertainty is given for the cost ratios, and DBS return and cost use different bases.
- [reader note] Self-collected samples have unobserved ability to provide a sample (hair length: 78.4 percent of women vs 38.6 percent of men had at least three centimetres, nurse design only), so lower return in kit designs mixes inability and unwillingness. No nonresponse weights are used, and the Table 3 comparison of covariate coefficients across separate models is not a test that bias is similar.
- [reader note] The Table 5 model uses n = 2,105 although there are 2,162 respondents less 11 telephone cases; the missing data handling (listwise) is not discussed for health condition and education covariates.
