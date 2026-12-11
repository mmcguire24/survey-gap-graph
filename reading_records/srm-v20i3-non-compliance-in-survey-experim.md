---
paper_id: srm-v20i3-non-compliance-in-survey-experim
doi: 10.18148/srm/2026.v20i3.8511
title: Non-Compliance in Survey Experiments with Placebo Treatments
authors: ["Nan Zhang", "Delia Baldassarri"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8511/7978
source_version: publisher version (open access, CC BY)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-3 are plots whose values are not in the text (pass rates read only as approximate percentages in the prose)", "Appendix on the original research question and full experiment not in the text file", "OSF replication materials not seen"]
read_date: 2026-12-11
record_version: 1
---

## Research question
What goes wrong in placebo-controlled survey experiments when respondents differ in whether they attend to the stimulus, and the pattern of attention differs between the treatment and placebo arms? What design feature allows a complier effect to be recovered?

## Setup and estimand
Respondents are randomly assigned to one of several videos (treatments and placebos). Compliance is passing a factual manipulation check. Target is the complier average causal effect (CACE) of actually taking the treatment. Without a pure control, comparing treatment-takers with placebo-takers is valid only if compliance profiles do not depend on arm. With a pure control, assignment can serve as an instrument and the Wald ratio of the intent-to-treat effect to the compliance rate gives a CACE for each arm separately.

## Data
Online opt-in panel (Dynata) of white British adults, 3018 observations, fielded November-December 2022, with quotas for age, gender and education from census margins. Four videos of penalty shootouts (two treatment, two placebo) randomly assigned between subjects; no pure control. Covariates in Table 1. Paradata: navigated away during video, share of video streamed. Access: videos, data and code stated to be on OSF (public).

## Methods
- Manipulation check as compliance measure, validated against two attention paradata measures
- Pass rates compared by arm
- Standardized mean differences of pre-treatment covariates between arms, full sample versus passers, with 0.1 threshold
- Verbal derivation of Wald/IV estimator with pure control (Eqs. 1-3) and of why the placebo-only design cannot identify the isolated effect (Eq. 4)

## Assumptions (as stated or clearly required)
- Compliance profiles (types who take the treatment) are independent of arm for a placebo-only comparison to give a CACE
- Random assignment gives equal complier shares and equal baseline outcomes across assigned arms (with pure control)
- Passing the manipulation check measures taking the treatment
- Implicitly: exclusion restriction and monotonicity for the IV reading (not stated in text)
- Placebo has no active ingredient

## Evaluation design
Single illustrative application (a 'failed' experiment); descriptive comparison of pass rates and balance. No simulation, no formal test, no variance estimates.

## Key results (with numbers)
- Sample of 3018 respondents
- About 60% passed the manipulation check for the 1996 and 2012 videos, versus only about 40% for the 2006 and 2020 videos
- Restricting to passers pushes standardized mean differences above the customary 0.1 threshold in many arm pairs, especially for political preference, national identity and football interest
- Passing the check correlates with not navigating away and with a larger share of the video streamed (Fig. 1)
- Placebo-only designs: Delta (treatment-taker effect) and delta (placebo effect) refer to different complier populations, so Delta minus delta does not isolate alpha; with a pure control Delta and delta are separately estimable

## Stated limitations
- No pure control in own experiment, so no CACE can be estimated
- Reasons for differential compliance unknown (video quality, length, number of players differ)
- Videos not pretested enough; treatment not fully standardized
- Compliers are not representative of the study population; CACEs for treatment and placebo concern different complier groups

## Stated future work
Not framed as future work; advice to include a pure control, pretest stimuli and measure compliance in every arm.

## Claims and support
- Compliance in the placebo-controlled video experiment differed across arms | application | Fig. 2 prose
- Restricting to passers worsens covariate balance | application | Fig. 3
- Passing the manipulation check reflects attention | application | Fig. 1
- Placebo-vs-treatment comparison among compliers is valid only if compliance profiles are independent of arm | argument | Section 2, Eq. 4
- With a pure control the Wald estimator recovers the CACE per arm | argument | Eqs. 1-3 (known result)
- Ignoring non-compliance and using ITT is unbiased but answers a different question | argument | Section 4

## Reader notes
- [reader note] Pass rates differ by video, but no test or interval is given; with about 3018 split over four arms a difference of 60% vs 40% is clearly large, yet the claim of 'differential non-compliance' also conflates attention with the difficulty of the check, which the authors admit differs by number of players. Treatment-arm differences in pass rate may be a measurement artefact of the check, not of compliance.
- [reader note] The manipulation check is itself post-treatment and arm-specific, so the Wald denominator (compliance rate) needs a compliance definition that is also measurable in the pure control arm; the text does not say how one would define compliance for a no-video arm, and exclusion restriction and monotonicity are not stated.
- [reader note] A pure control with 'no video' changes the survey flow and may itself shift the outcome through length or fatigue, a compound-treatment issue the authors do not discuss. The Wald CACE for placebo and treatment concern different complier sets, as footnote 9 says, so delta being near zero does not show the isolated effect is Delta.
- [reader note] SMD balance with 0.1 threshold: with sample sizes shrinking to passers, SMD has larger sampling noise even under perfect randomization, so exceeding 0.1 is not by itself evidence of selection; a permutation reference distribution is needed. Note also that the full-sample SMDs are the correct randomization check.
- [reader note] Multiplicity: 10 covariates times 6 arm pairs, no adjustment or null reference. Instrumenting with assignment under four arms and pairwise contrasts is a multi-arm IV problem (see Angrist and Imbens 1995 on average causal response, Kline and Walters on multiple instruments); a CACE per arm vs pure control is straightforward only when each arm is compared separately to the control.
- [reader note] Alternative to a pure control: partial identification (Lee or Manski-type bounds, or Zhang-Rubin principal stratification bounds) could bound the effect under a bounded difference in compliance profiles; not discussed.
- [reader note] Text states 'about' for pass rates; Fig. 2 values are not available in the text, so no exact comparison is possible.
