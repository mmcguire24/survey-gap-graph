---
paper_id: srm-v20i3-when-statistical-truth-serum-is
doi: 10.18148/srm/2026.v20i3.8547
title: When Statistical Truth Serum is not Enough – Lessons from a Failed List Experiment to Measure Corruption in Ukraine
authors: ["Christoph Sajons", "Bettina M\u00fcller", "Maksym Samoiliuk"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8547/7991
source_version: publisher version (Survey Research Methods, CC BY)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 3-6 are only partly legible as extracted numbers (bar labels without clear mapping to categories)", "online supplementary material (tables B.1-B.6, review coding data, questionnaires) not read", "Table 1 layout is garbled in places (row labels merged with coefficients)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a list experiment measure bribery in the application process of a grant program for small Ukrainian firms, and if it fails its validity checks, why, and is failure more likely for behaviour with legal consequences?

## Setup and estimand
Respondents were randomly given a short list of four non-sensitive items or the same list plus the item 'I needed to pay money to influence the success of my application', and reported how many items applied. The estimand is the share for whom the sensitive item applies, estimated by the difference in mean counts between long and short list. Identification needs random assignment, no design effects and no liars. A follow-up survey nine months later asked the four non-sensitive items directly, four legal-cost items and two direct bribery questions. A small literature review codes published list experiments by whether the behaviour is legally consequential.

## Data
Wave 1: push-to-web survey (with phone follow-up and CATI) of firms that applied to the EU4B micro grant program in 2022 or 2023, December 2023 to March 2024; 2484 companies contacted, 1495 completed the questionnaire (60%), 1457 answered the list experiment, 716 long list and 741 short list. Grant recipients 821, unsuccessful applicants 636 (2022 cohort: recipients only). Wave 2: October 2024, 903 of the 1457 (62%) participated again. Review: 44 articles from Web of Science, 2014-2024. Access: data and reproduction package on OSF (public).

## Methods
Difference in means and OLS of the count on treatment (Table 1), balance tests over 50 comparisons, Tsai (2019) test for design effects/liars (Stata kict deff), subgroup analysis by grant receipt, comparison of the control-group count with a direct-question score built from the same items, direct bribery questions randomised across respondents, targeted systematic review with simple proportions and a two-sided t-test.

## Assumptions (as stated or clearly required)
- Random assignment of list version
- No design effects: answers to non-sensitive items do not depend on whether the sensitive item is present
- No liars: treated respondents answer the sensitive item honestly
- Follow-up respondents (panelists) represent all first-wave respondents
- Direct non-sensitive items in wave 2 reproduce what respondents would have counted in wave 1 (stable over nine months)
- Review sample of titles is not selected on outcome or topic

## Evaluation design
Pre-registered analysis (AsPredicted 155861) with the main specification in Table 1 column 2; everything after the experiment failed (subgroups, follow-up survey, review) is explicitly exploratory. No pilot and no double-list design.

## Key results (with numbers)
- Balance: only two significant differences at the 10% level across 50 comparisons.
- Share answering 0: 21% long vs 17% short; share answering 4 or 5 in long list 7% vs 10% answering 4 in short list.
- Tsai test rejects no design effects/no liars with p-value of 0.025 (average 0.024 over 20 runs).
- Treatment coefficient -0.093 (p-value = 0.131), -0.082 (p-value = 0.191), -0.076 (p-value = 0.222); read literally about -8% prevalence.
- Grant recipients: b = -0.169, p = 0.033, Tsai p = 0.023; unsuccessful applicants b = -0.002, p = 0.984, Tsai p = 0.129.
- Seven treated respondents stated a count of 5.
- Follow-up: mean Score 1.76 vs Count 1.66 (p-value of 0.097); regression of Count on Score b = 0.192, p = 0.005; grantee interaction b = 0.026, p = 0.853.
- 35% paid for at least one legal cost; 45% of non-recipients vs 30% of grantees.
- Direct questions: only 1% admitted offering or being asked; non-recipients 4% offered, 3% asked; recipients none offered, 2 out of 288 asked.
- Review: 13 of 44 articles (30%) report a problem; 43% for consequential behaviour vs 27% for non-consequential; t-test p-value 0.445; 7 of 44 (16%) study illegal behaviour.

## Stated limitations
- No pilot and no double-list design
- The experiment cannot say whether corruption occurred or why recipients answered as they did (cannot identify individual respondents driving the result)
- Follow-up and subgroup analyses are not pre-registered and are exploratory
- Memory may fade over nine months
- Review is not comprehensive: titles only, one database, published papers only, small sample
- Only seven consequential-behaviour articles

## Stated future work
- Test the boundary hypothesis on a larger, more complete set of list experiments including unpublished ones
- Pre-register all list experiments publicly
- Target antecedents or negative consequences instead of the illegal act, or use reverse formulations

## Claims and support
- The list experiment fails the design-effect check and gives a negative prevalence | simulation/application (Tsai test, OLS) | Sec. 4.1, Table 1
- Failure is driven by grant recipients | application (subgroup regressions, Tsai test) | Sec. 4.2, Table 1 cols 4-5
- Respondents understood the list task | application (Score vs Count) | Sec. 5.1
- Respondents did not read the sensitive item as a legal cost | argument (legal-cost shares much higher than the estimate) | Sec. 5.2
- Direct questions would not have been more credible | application (1% admissions) | Sec. 5.3
- Recipients intentionally misreported | argument (elimination of other explanations) | Sec. 5
- List experiments work worse for behaviour with legal consequences | application, weak (43% vs 27%, not significant) | Sec. 6

## Reader notes
- [reader note] The recipient/non-recipient contrast is not a randomised contrast: grant receipt is post-treatment-of-the-program and correlates with firm characteristics, and the subgroup test was run after the failure. A significant recipient estimate (p = 0.033) next to an insignificant one (p = 0.984) is not itself evidence of a difference between the groups; a test of the interaction is not reported.
- [reader note] 'Failure' is read as liars, but a negative difference can also come from design effects (respondents with a long list count more conservatively or the sensitive item displaces another item) or non-strategic error; the follow-up cannot separate these, and Tsai's test is a joint test. Under the one-sided shift model in which each treated holder either adds 1, adds 0 or subtracts 1, the difference in means equals prevalence times (share adding 1 minus share subtracting 1), so a negative difference implies prevalence at least as large as its absolute value (derived by the reader; cf. Blair, Chou and Imai 2019 on sensitivity to liars and design effects).
- [reader note] The follow-up survey keeps only 62% of wave 1 respondents, with retention 70% vs 52% by grant status; the claim that panelists resemble dropouts rests on covariate balance and no reweighting is used. Understanding checks (Score vs Count) are conditional on retention and on nine-month memory.
- [reader note] The Score vs Count comparison is at the aggregate and weak individual level (b = 0.192 correlation coefficient is far from 1); this supports 'understood' only loosely. Direct items were reworded for two items and recoded dropping the neutral midpoint, which can shift Score relative to Count.
- [reader note] The review's comparison uses a t-test on binary indicators with 7 consequential papers (3 of 7 vs the rest); an exact test would be the standard choice but would not change the non-significance. Selection by title keywords and published-only papers biases the share of reported problems; coding is by one team and no inter-coder reliability is given.
- [reader note] Text vs table: the follow-up mean of Count is stated as 1.66 while the control constant in Table 1 col 1 is 1.648 (reflects the full-sample baseline, consistent); the 2 out of 288 recipients who were asked to pay a bribe appears alongside group sizes of 289 and 280 in Figure 4 for the same wave, so denominators differ across questions without explanation. The text says 'about the same size' groups: 716 vs 741.
- [reader note] Direct bribery questions were put to each respondent in one of two wordings, but no direct question with the list-experiment wording was asked, so the roughly 10-point gap to the list estimate mixes wording and method.
- [reader note] The method is itself a survey method; transfer questions are within survey practice (attrition-weighted validation, design of double lists).
