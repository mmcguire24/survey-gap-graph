---
paper_id: srm-v20i3-effectiveness-of-using-quick-res
doi: 10.18148/srm/2026.v20i3.8522
title: Effectiveness of Using Quick Response (QR) Codes in Survey Invitation Letters: Experiment Conducted in Generations and Gender Survey in the UK
authors: ["Olga Maslovskaya", "Grace Chang", "Shane Howe", "Eva Aizpurua", "Brienna Perelli-Harris"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8522/7982
source_version: published version (Survey Research Methods, CC BY 4.0)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Fig. 1 (letter image) and Fig. 2 (cumulative response plot) not available as text", "No test statistics or p-values printed except asterisks in Table 1"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does adding a QR code next to the survey URL in invitation and reminder letters raise response, shift completion toward smartphones, change who responds, or change data quality in a long online-only probability survey?

## Setup and estimand
- Randomized letter condition at the household level: URL-only versus QR-with-URL, applied to the invitation and both reminder letters.
- Estimands are intention-to-treat contrasts (effect of receiving a letter with a QR code), not effects of using the code, because access route was not recorded.
- Outcomes: AAPOR RR3, break-off, device used, respondent demographics, and data quality indicators (length, item nonresponse, straightlining, extreme responses, consent to future waves).

## Data
UK Generations and Gender Survey wave 1, online only, adults aged 18-59, addresses drawn from the Postcode Address File (stratified random probability sample), one person per household chosen by most recent birthday. Fieldwork September 2022 to February 2023, QR experiment in the second of two stages. 41,450 letters sent, 3740 productive respondents; analytic sample 3258 after dropping missing values. Access: registered users via UK Data Archive and GGP Colectica repository (restricted to registered users); the paper's Table 1 gives aggregate counts.

## Methods
- AAPOR RR3 and break-off rates by arm.
- Chi-square tests on respondent distributions (device, demographics, consent, time of response, incentive, straightlining).
- Mood's median test for completion time.
- Unweighted analysis of fully productive responses; cumulative response over time shown graphically.

## Assumptions (as stated or clearly required)
- Households randomly assigned to the two letter versions (comparable arms).
- The two experiments (incentive stage 1, QR stage 2) are independent.
- Straightlining and extreme-response rates are valid proxies for data quality.
- Respondent-level chi-square tests are treated as valid tests of the letter effect (stratification, selection of one person per household and weights ignored).
- No tracking of QR versus URL access, so effects are interpreted as effects of including the code.

## Evaluation design
Two-arm randomized experiment with about half of 41,450 letters per arm; four pre-stated hypotheses (H1 higher response, H2 more smartphone use, H3 more young, minority and low-education respondents, H4 lower data quality) tested by chi-square and median tests at conventional significance levels, with no multiplicity adjustment.

## Key results (with numbers)
- AAPOR RR3 of 14% overall; 14% in QR-with-URL versus 13% in URL-only, reported as significant. Break-off 9% in both arms.
- Smartphone use: 59% in the QR arm versus 46% in the URL-only arm (text). Table 1 counts: smartphone 699 (45) URL-only and 984 (58) QR; desktop 813 (52) and 658 (39); tablet 56 (4) and 48 (3).
- Respondents: 1568 URL-only and 1690 QR-with-URL in the analytic sample.
- Only demographic difference: has children, 58% versus 61% (p < 0.05); no differences for sex, age, education, ethnicity, birth country or partner status.
- Median completion time 39 min overall; by device desktop 42 vs 44, smartphone 38 vs 39, tablet 45 vs 46 (URL-only vs QR); no significant difference by condition.
- Extreme responses below 2%; straightlining Block 1 (9 items) 9 vs 19 respondents, Block 2 (4 items) 391 vs 399; item nonresponse don't know 3% and refused 1% in both arms.
- Consent to future waves: yes 85% URL-only versus 82% QR-with-URL, p < 0.05, called surprising.

## Stated limitations
- Could not distinguish respondents who used the QR code from those who typed the URL.
- GGS covers ages 18 to 59 only, so results may not transfer to general population surveys.
- Lower consent to future waves in the QR arm is unexplained.

## Stated future work
- Record access route (separate landing pages or unique parameters in the QR code) and whether access came via invitation or reminder.
- Test in a general population survey.
- Investigate the consent-to-future-waves difference (digital literacy, privacy, device).

## Claims and support
- QR code raises response rate (14% vs 13%) | application | Section 4.1, RR3 comparison; no test statistic or interval printed
- QR code increases smartphone completion (59% vs 46%) | application | Table 1, chi-square
- QR code does not change demographic composition except has-children | application | Table 1
- No data quality difference between arms | application | Table 1, Mood's median test, chi-square
- QR arm less willing to consent to future waves | application | Table 1, p < 0.05; mechanism speculative (argument)
- QR codes are viable for tasks needing smartphones | argument | Discussion

## Reader notes
- [reader note] Text and Table 1 disagree on the smartphone shares: text gives 59% and 46%, the table 58 and 45; table percentages for device, education and others sum to 101 in places (rounding).
- [reader note] Productive sample is 3740 yet Table 1 uses 3258 after dropping missing values; the missing-data rule and its balance across arms are not shown. Dropping 482 cases (my computation) after randomization could break arm comparability if missingness differs.
- [reader note] Chi-square tests compare the distribution among respondents, which tests composition, not the effect on response propensity of subgroups. The arms differ in total respondents, so the proper estimand for H3 is the arm difference in subgroup response rates, needing frame information on nonrespondents.
- [reader note] Tests ignore the stratified design, the one-person-per-household selection and any weights; RR3 uses an estimated eligibility share whose variance is not propagated, so the 14% vs 13% significance claim has no stated test or interval. By my computation the productive rate is about 9% of letters, so RR3 includes an eligibility adjustment not described.
- [reader note] About a dozen outcomes are tested at 0.05 without adjustment; two are significant (children, consent). The consent finding in particular is exposed to multiplicity and to selection: if QR adds marginal respondents, comparing composition of observed respondents is not a randomized comparison.
- [reader note] Desktop completions fell (813 to 658) while smartphone rose (699 to 984) per Table 1, so the arm effect mixes device switching among would-be respondents with new respondents; this is an instrumental-variable or principal-stratification problem (Angrist, Imbens & Rubin 1996; Frangakis & Rubin 2002) that the paper does not exploit.
- [reader note] Absence of significant differences in data quality is read as equivalence; with few straightliners in Block 1 (9 vs 19) the test has little information, and dilution by the small fraction of marginal respondents is expected even if quality among them differs.
