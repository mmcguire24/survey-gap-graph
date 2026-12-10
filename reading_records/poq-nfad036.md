---
paper_id: poq-nfad036
doi: 10.1093/poq/nfad036
title: Personality and Survey Satisficing
authors: ["Patrick Sturgis", "Ian Brunton-Smith"]
journal: POQ
date: 2023-Fall
source_url: https://researchonline.lse.ac.uk/id/eprint/118342/3/Sturgis_Brunton_Smith_Personality_and_survery_satisficing_published.pdf
source_version: submitted version in institutional repository (CC BY); the text file carries a published-version header, published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 and 2 (marginal effect plots) not visible; only the text description was read", "Supplementary Material tables S1-S8 not in the text file", "Some minus signs in tables are garbled by extraction; read as negative per the text", "Table 3 has no Don't know row for UKHLS and no Agreeableness entry for BESOP Don't knows (as printed)"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do the Conscientiousness and Agreeableness dimensions of the Big Five, and a direct multi-test measure of cognitive ability, predict satisficing response styles (midpoint, Don't Know, straightlining) in a probability face-to-face panel and in an opt-in online panel, and are the personality effects plausibly causal?

## Setup and estimand
Hypotheses H1 (higher Conscientiousness, less satisficing), H2 (higher Agreeableness, less satisficing), H3 (higher cognitive ability, less satisficing). Outcome: indicator of being in the top decile of each continuous satisficing count or score. Estimand: conditional association (log odds ratio, and marginal change in probability) between trait score and the top-decile indicator, adjusting for political interest, qualification, age and sex.

## Data
UKHLS wave 3 (probability, multistage stratified, face-to-face with CASI parts; Jan 2011 to Jul 2013): 49,692 interviews, net response rate 32 percent from the wave 1 issued sample; analysis sample 36,817 after dropping 8,571 without self-completion, 3,830 proxies and 474 item nonrespondents. BESOP wave 1 (YouGov opt-in online panel, quotas plus calibration weights; 20 Feb to 9 Mar 2014): 30,563 respondents, 25,007 analysed because the Big Five came from an earlier YouGov survey. Satisficing indicators from 46 UKHLS items (33 CASI, 13 CAPI) and 21 BESOP items. Access: public (UKHLS via archive; replication data stated at OSF).

## Methods
Logistic regression of top-decile indicators with and without covariates; survey design (strata, PSU, household clustering) and weights in UKHLS, calibration weights in BESOP; Taylor linearization in Stata 15.1. Cognitive ability is the first factor of four tests; BESOP uses education as proxy. Robustness: top 5 and 15 percent cut-offs and linear models on continuous scores. Causal sensitivity: Cinelli-Hazlett omitted variable bias analysis (R sensemakr, linear probability model), benchmarking an unobserved confounder against cognitive ability (UKHLS) or political attentiveness (BESOP) at 1, 2 and 3 times.

## Assumptions (as stated or clearly required)
- No unobserved confounding of personality and satisficing beyond the benchmarked strength
- Top decile of each score is a valid marker of satisficing (A proxy)
- Short 3-item and 2-item Big Five scales measure the traits; measurement error only attenuates
- Weights correct for nonresponse and attrition in UKHLS and calibration is adequate in BESOP
- Logit form correct for the top-decile indicator
- Midpoint, Don't Know and straightlining counts are comparable across the selected battery items

## Evaluation design
Observational regression on two surveys; replication across modes and sampling regimes; alternative cut-offs and linear models; sensitivity to omitted confounders. No simulation and no multiplicity adjustment.

## Key results (with numbers)
- All coefficients below are negative (minus signs omitted here because of extraction garbling) unless stated otherwise
- UKHLS Table 1, midpoints, with covariates: Agreeableness 0.193 (SE 0.021), Conscientiousness 0.166 (SE 0.020), cognitive ability 0.304 (SE 0.044)
- UKHLS Table 1, straightlining, with covariates: Agreeableness 0.095 (SE 0.019), Conscientiousness 0.036 (SE 0.018, Sig 0.045), cognitive ability 0.085 (SE 0.042, Sig 0.042)
- UKHLS Don't knows, with covariates: Agreeableness 0.028 (SE 0.027, Sig 0.300), Conscientiousness 0.040 (SE 0.025, Sig 0.106); without covariates Conscientiousness 0.104 (SE 0.024)
- Predicted probability of top-decile midpoint responding nearly doubles from 0.06 to 0.12 between the 5th and 95th percentile of both traits
- Straightlining probability: Conscientiousness 0.09 to 0.10; Agreeableness 0.09 to 0.12
- BESOP Table 2, with covariates: straightlining Agreeableness 0.039 (SE 0.018), Conscientiousness 0.065 (SE 0.017); midpoints Agreeableness 0.042 (SE 0.019), Conscientiousness 0.073 (SE 0.017); Don't knows Agreeableness 0.001 (SE 0.020), Conscientiousness 0.050 (SE 0.018)
- Sensitivity (Table 3, linear probability): UKHLS straightlining Conscientiousness original 0.0033 (SE 0.002, Sig 0.026) and 0.0031 (Sig 0.037) with a 1x cognitive ability confounder; BESOP Don't knows Conscientiousness 0.0031 falls to 0.0020 (Sig 0.033) with 1x political attentiveness
- Authors state most effects remain significant with confounders three times the benchmark (reported in supplementary tables S7 and S8)

## Stated limitations
- Acquiescence not analysed as a satisficing indicator; Agreeableness may relate to it with the opposite sign
- Cognitive ability measure is demanding and may itself be depressed by satisficing, inflating its association
- Short Big Five scales bring measurement error and attenuation
- Both samples probably underrepresent weakly motivated people
- Personality effects may be partly mediated by political interest and education
- Top decile cut-off is somewhat arbitrary

## Stated future work
- Study Extraversion, Openness and Neuroticism exploratorily
- Study which cognitive ability dimensions matter for which response style
- Study Agreeableness and acquiescence
- Test whether effects are stronger in interviewer mode
- Use first-wave personality measures to tailor later-wave interventions

## Claims and support
- Higher Conscientiousness and Agreeableness lower the chance of top-decile straightlining and midpoint responding in both samples | application | Tables 1 and 2
- Direct cognitive ability is a strong predictor of all three satisficing indicators and education is not an adequate proxy | application | Table 1
- Don't Know responding is a weaker or unreliable satisficing indicator | argument | Discussion, Tables 1 and 2
- Personality effects are likely causal | simulation-free sensitivity analysis | Table 3
- Results hold for top 5 and 15 percent cut-offs and linear models | application | Supplementary S3-S6, Tables A1 and A2
- Personality effects are underestimated | argument | Discussion
- Agreeableness matters more in face-to-face than self-completion | argument | comparison of Figures 1 and 2, no formal test

## Reader notes
- [reader note] Personality, cognitive ability and satisficing are all measured in the same interview by self-report items; response style (midpointing, straightlining) can contaminate the Big Five items themselves (common method variance). Benchmarking confounders against cognitive ability or political attentiveness does not cover a latent response-style trait, so the causal reading is not supported by Table 3.
- [reader note] The Cinelli-Hazlett analysis answers a conditional question (how strong a confounder must be to remove significance), and benchmarks against observed covariates that are themselves downstream of or correlated with the traits. Reporting robustness values and the partial R2 of the benchmark would be more informative than only 1x results; Table 3 mostly reports 1x, with 2x and 3x deferred to the supplement.
- [reader note] Table 3 uses a linear probability model while the main results use logit, and the Table 3 original coefficients (for example -0.009 for UKHLS Agreeableness straightlining) cannot be matched to any logit in Table 1; the Table 3 N for BESOP is 25,073 whereas the text states 25,007 and Table 2 shows 24,980 for straightlining and 25,073 for the others.
- [reader note] Appendix Table A1 linear models do not give a 'broadly similar' pattern for straightlining: UKHLS Conscientiousness has a positive coefficient (0.005, 0.002) and cognitive ability a positive significant coefficient (0.029), opposite to H1 and H3. The text in the Methods section understates this sign reversal.
- [reader note] Twelve or more tests of the three hypotheses across two samples and three outcomes are reported without multiplicity control; several headline coefficients are marginal (UKHLS straightlining Conscientiousness p 0.045, cognitive ability p 0.042). The abstract's statement of large effects sits against a straightlining probability change of 0.09 to 0.10 for Conscientiousness.
- [reader note] Dichotomising at the top decile discards information, creates ties at the threshold for count outcomes, and the threshold depends on the item battery (46 versus 21 items; batteries mix topics such as health and politics, and GHQ has no midpoint). Midpoint counts are mechanically dependent on how many items have midpoints, so cross-sample comparisons of magnitude are not like for like.
- [reader note] Selection: the 32 percent net response rate and the BESOP requirement of an earlier YouGov survey mean the personality-satisficing association is estimated among cooperative respondents; this is selection on a variable (motivation) correlated with both traits and the outcome, so attenuation is plausible but unquantified. The authors' claim of underestimation is argued, not shown.
- [reader note] Short-scale measurement error biases the coefficient on the error-prone trait toward zero but can bias coefficients on correlated covariates in either direction; with 2-item BESOP scales and 3-item UKHLS scales, reliability is low and could be estimated (alpha or omega) and used for regression calibration or simulation-extrapolation.
- [reader note] The claim of a mode difference (face-to-face versus self-completion) compares coefficients across two different surveys, populations, item sets and weighting schemes, so mode is confounded with survey; only the CAPI versus CASI split within UKHLS (Supplementary S1 and S2) bears on mode.
