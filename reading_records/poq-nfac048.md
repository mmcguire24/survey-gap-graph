---
paper_id: poq-nfac048
doi: 10.1093/poq/nfac048
title: Survey Attention and Self-Reported Political Behavior
authors: ["R. Michael Alvarez", "Yimeng Li"]
journal: POQ
date: 2022-Winter
source_url: https://preprints.apsanet.org/engage/api-gateway/apsa/assets/orp/resource/item/61a901af704d057d023da5cf/original/survey-attention-and-self-reported-political-behavior.pdf
source_version: arXiv-style preprint (APSA Preprints, submitted version dated December 2, 2021); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-6 are plots; only captions and axis ranges are in the text, so point estimates and intervals are not readable except where quoted in the prose", "Supplementary Materials (questionnaire wording, Tables SM1 and SM2, administrative data details) not in the text file"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do respondents who fail attention checks in an online survey report factual political behavior less accurately than those who pass, and is dropping them a good way to improve estimates?

## Setup and estimand
Self-reported turnout and mode of voting (by mail or not) in six elections are compared with voter file records. Quantities: share misreporting by attention-check pass/fail, validated turnout and validated by-mail share by pass/fail, and the bias, standard error and RMSE of estimates from all respondents versus passers only. Hypothesis 1: inattentive respondents are less accurate. Hypothesis 2: inattentive respondents add systematic bias, so dropping them can bias estimates if attention is correlated with the outcome.

## Data
Orange County (California) Registrar of Voters registration and vote history file, about 1.6 million records in the 2018 general election, over 530,000 with an email address; restricted administrative data. Online survey, invitations by email 8-13 November 2018, English only, median duration 13 minutes. 531,777 invitations, 6,952 complete responses, 6,816 linked to a unique voter by email address, the rest by age or age and gender. Survey data and linkage not stated to be public.

## Methods
Self-completion web survey with randomized attention checks: an instructed response item (IRI) and an instructional manipulation check (IMC) at about 25 percent and 50 percent of the questionnaire (order randomized), plus a third check at about 75 percent used for robustness. Respondents who fail continue. Misreport rates, validated turnout and validated by-mail rates are compared across pass and fail groups with 90 and 95 percent confidence intervals (plots). Bias, standard error and RMSE of full-sample versus passers-only estimates are computed against the voter file.

## Assumptions (as stated or clearly required)
- Voter file turnout and mode of voting are error-free ground truth
- Linkage of respondents to records is correct
- Pass or fail on a check measures respondent attention
- Dropping inattentive respondents gives a subsample whose bias depends on correlation of attention with the outcome
- Satisficing theory explains misreporting

## Evaluation design
Observational comparison of respondents who pass and fail randomized IRI and IMC checks, validated against administrative records; descriptive bias, standard error and RMSE for three samples (all, pass IRI, pass IMC) over six elections. Check type and position are randomized, but attention itself is not.

## Key results (with numbers)
- Failure rates: IRI at check 1 or 2 is 15 percent fail, 82 percent pass, 4 percent skip; IMC at check 1 or 2 is 45 percent fail, 52 percent pass, 3 percent skip. Additional IRI 9% fail, additional IMC 28% fail.
- Misreported turnout in the 2018 Primary: 18.4% and 17.4% for those failing the IRI and IMC, versus 12.9% and 10.6% for those passing.
- Mode of voting misreport differences between fail and pass average around 1.8% (IRI) and 1.0% (IMC) over the past two election cycles.
- Validated turnout is lower among failers; gap ranges from 1.6% (2018 General) to 8.0% (2018 Primary) for IRI and 1.0% (2012 General) to 4.5% (2016 Primary) for IMC.
- Validated mode of voting is not different between passers and failers.
- Dropping failers does not reduce turnout bias and generally gives the largest RMSE; for by-mail share it reduces bias (except 2012 General) and RMSE, at the cost of larger standard errors.
- Passage of later checks is higher than earlier ones (Table 1).

## Stated limitations
- Only factual questions that can be validated (registration, turnout, mode of voting) are studied
- Effect of successive checks on attention is left for future work
- Direction of bias from dropping inattentives is not clear in general
- Best practice for modeling attention heterogeneity needs more research

## Stated future work
- Other factual questions validated with other external ground truth
- Develop best practices for measuring attention and modeling heterogeneity induced by attention

## Claims and support
Failers misreport turnout more than passers | application | Figure 1
Failers misreport mode of voting more than passers | application | Figure 2
Attention is positively correlated with validated turnout | application | Figure 3
Attention is uncorrelated with validated mode of voting | application | Figure 4
Dropping inattentives does not reduce bias of turnout estimates and RMSE is smallest with all respondents | application | Figure 5
Dropping inattentives reduces bias and RMSE for by-mail share | application | Figure 6
IMC screens more aggressively than IRI | application | Table 1
Inattentive respondents produce systematic rather than random error | argument | Sections 2 and 4
Bias-variance tradeoff depends on correlation between attention and outcome | argument | Sections 2 and 4, no formal derivation
Results have general implications for large-scale surveys | argument | Section 5

## Reader notes
[reader note] The bias-variance conclusion is verbal; a simple mixture algebra (bias of passers-only mean = share of failers times difference in true means plus misreport contribution) would give an explicit condition and is not given.
[reader note] Standard errors treat respondents as simple random draws; no weights or design adjustment are reported, though the frame is registered voters with an email address and the response is 6,952 of 531,777 invitations, so coverage and nonresponse are large and the comparison is for respondents only.
[reader note] Bias is measured against the voter file for respondents' own records or against the file population is not stated in the text; if relative to the full file, nonresponse bias and misreporting bias are mixed in Figures 5 and 6.
[reader note] Six elections and two checks make many comparisons with no multiplicity adjustment; statements such as 'significant in most cases' rest on unadjusted intervals. The elections are also strongly dependent within person.
[reader note] Attention checks are an imperfect classifier of inattention (an IMC failing 45% of respondents is probably catching non-attentive and non-compliant types); misclassification attenuates the failers-passers gap and is untreated. Berinsky et al. style concerns about IMC-triggered differential effort apply.
[reader note] Check order and type are randomized, but passage is not, so the pass-fail comparison is observational; confounding by education, race and age (Table SM1) is acknowledged but misreport contrasts are not adjusted for it.
[reader note] Over-reporting of turnout is noted but not separated from forgetting; mode misreport is only defined for validated voters, which depends on the correctly self-reported turnout.
[reader note] The recommendation to model attention rather than drop respondents is not tested here; propensity or regression adjustment on attention would be the natural comparison.
