---
paper_id: poq-nfae044
doi: 10.1093/poq/nfae044
title: Partisanship and Older Americans' Engagement with Dubious Political News
authors: ["Benjamin A. Lyons", "Jacob Montgomery", "Jason Reifler"]
journal: POQ
date: 2024-Fall
source_url: https://osf.io/etb89/download
source_version: submitted version (author preprint on OSF, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (Figures 1, 3, 4, D.1 and headline screenshots B.1-B.6) are not in the text file; only axis labels and notes were seen", "check marks for control variables and headline fixed effects in some tables are garbled by extraction; column-to-specification alignment in Table 4 inferred from layout", "replication materials on OSF and YouGov documentation (raking details) were not available"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Why do older Americans engage more with dubious news domains in web-tracking data even though survey experiments show they discern false from true headlines no worse than younger people? The authors weigh a digital-literacy account against an account based on calcified partisanship and congeniality bias, and a measurement account in which hyperpartisan (not fact-checked false) content explains the gap.

## Setup and estimand
Association between age group (18-29 reference; 30-44, 45-59, 60+) and (i) visits to dubious and mainstream news domains, (ii) perceived accuracy of false, mainstream and hyperpartisan headlines and discernment scores (mean mainstream accuracy minus mean false, or minus hyperpartisan, accuracy), (iii) strong party identification and affective polarization, (iv) age by headline-congeniality interaction, and (v) age by randomized media-literacy-tips interaction. Estimands are OLS coefficients, not causal effects of age. Age-period-cohort effects are not separated.

## Data
Three two-wave YouGov opt-in panels fielded around the 2018 US midterms, secondary analysis of studies built for other purposes: June 25-July 3 2018 (wave 1 N = 1,718; wave 2 N = 1,499), October 19-26 (N = 3,378; wave 2 N = 2,948) and November 20-December 27 (N = 4,907; wave 2 N = 4,283). Pooled N = 9,944 in the abstract. Headline ratings on a 1-4 accuracy scale; 16 headlines per respondent in wave 2 (4 mainstream pro-Democrat, 4 mainstream pro-Republican, 2+2 false, 2+2 hyperpartisan), 24 unique headlines in two sets of 12. Passive web-tracking (browser plug-ins, proxies, VPNs, RealityMine/YouGov Pulse) for a subset: n = 4484 (50%) overall (76% June/July, 63% Oct/Nov, 22% Nov/Dec). Dubious domains: 673 domains from Allcott, Gentzkow and Yu 2019 after exclusions; mainstream list of 17 outlets. YouGov weights (raking on gender, race, age, education, region). Access: replication data stated to be on OSF (public); underlying tracking data come from a commercial vendor.

## Methods
OLS with age-group dummies, controls for Democrat, Republican, college, political knowledge, political interest, gender, nonwhite; survey weights (except the RQ3 experiment); pooled across surveys. Headline-level models use headline fixed effects, a congeniality indicator and standard errors clustered by respondent. Linear age specifications and logit for binary visits in the supplement. Randomized assignment (probability .5) to Facebook 'Tips to Spot False News' in wave 1 of the November/December survey, with age-by-treatment interactions. Descriptive means with 95% intervals in figures.

## Assumptions (as stated or clearly required)
- YouGov matching and weighting makes the opt-in sample approximate the US population on demographics and politics
- Tracked subset is comparable to all respondents (no adjustment for opt-in to tracking)
- Linear conditional mean with additive controls (age groups, party, interest, knowledge)
- Respondent-level clustering captures dependence across headline ratings; headlines treated as fixed
- Domain lists classify dubious versus mainstream sites correctly
- Random assignment of the tips in the November/December survey
- Age differences are interpreted as life-course differences; cohort and period effects not separated
- Failure to reject interaction nulls is read as evidence against a literacy-deficit account

## Evaluation design
Descriptive replication of the two seemingly conflicting findings in one sample (RQ1 trace exposure, RQ2 discernment), a randomized test of heterogeneity of a literacy intervention by age (RQ3), correlational tests of partisanship, affective polarization and congeniality bias by age (RQ4), and reanalysis of discernment with hyperpartisan headlines (RQ5). Robustness through linear-age models, an untreated control group for the programming-error contamination, topical misperception batteries and proportion-of-visits outcomes. No multiplicity adjustment, no pre-registration beyond one test (footnote 3).

## Key results (with numbers)
- Dubious visits (binary), Age 60+ vs 18-29: 0.0495 (0.0127); count 0.5475 (0.2316); mainstream count 14.3606 (5.4845); N 4365 in Table 2.
- Discernment (mainstream minus false), Age 60+: -0.0030 (0.0332), i.e. no difference; false-headline accuracy for 60+ -0.1604 (0.0291) and mainstream -0.1598 (0.0231).
- Literacy tips: pooled effect on discernment 0.1274 (0.0271); Age 60+ x tips on discernment 0.0064 (0.0790); only Age 45-59 x tips on false accuracy -0.1531 (0.0711), p = .031, not replicated for 60+.
- Affective polarization, Age 60+: 11.3722 (1.8061) points; strong party ID 0.0593 (0.0183).
- Congeniality interaction, Age 60+ x Congenial: false 0.1512, mainstream 0.2799 (wave 1); pooled 0.2737 (0.0316) wave 1 and 0.2785 (0.0317) wave 2.
- Hyperpartisan accuracy, Age 60+: 0.0107 (0.0284) wave 1 and 0.1069 (0.0277) wave 2; mainstream minus hyperpartisan discernment -0.1685 (0.0314) and -0.1660 (0.0278).
- Hyperpartisan congeniality, Age 60+ x Congenial: 0.3833 (0.0510) and 0.3844 (0.0452).
- Share visiting any dubious site: 10% June/July, 7% Oct/Nov, 6% Nov/Dec; 90-94% visited zero.

## Stated limitations
- Exploratory secondary analysis; only one test pre-registered
- Non-probability samples
- Cannot test other contributors such as interpersonal trust or social ties
- US only
- Web-tracking captures visits, not social-feed exposure or offline exposure
- Congeniality bias is only an indirect proxy for out-group derogation motives
- Age, period and cohort effects not distinguished
- Failing to reject is not direct evidence of no heterogeneity
- No digital literacy measure in the surveys

## Stated future work
- Comparative research across countries and polarization contexts
- Include hyperpartisan news in discernment designs routinely
- Test de-polarization and trust-in-mainstream interventions for older adults
- Examine cohort habits of those now over 60

## Claims and support
Older Americans visit more dubious and more mainstream sites | application | Table 2, Figure 1
Older Americans discern false from mainstream headlines no worse | application | Table 3
Literacy tips do not work differentially by age, so a literacy deficit is not the primary driver | application (randomized, null interaction) | Table 4, Tables D.8-D.9
Older Americans show stronger affective polarization and congeniality bias | application | Figure 3, Tables 5, D.10, D.12
Older Americans rate hyperpartisan headlines as more accurate and discern mainstream from hyperpartisan worse | application | Tables 6, 7, D.17
Hyperpartisan content on domain lists partly explains the survey versus trace gap | argument | Discussion, Table D.1
Calcified partisanship is a key factor in older Americans' engagement with dubious news | argument | Discussion; no test links partisanship to visits

## Reader notes
[reader note] The title and abstract say 'nationally representative'; the limitations paragraph says all samples are non-probability (YouGov opt-in with matching and raking). Representativeness of the tracked subset (22% in the Nov/Dec survey) is never examined and weights are not adjusted for opt-in to tracking.
[reader note] Footnote 10: a programming error exposed all respondents in two of the three surveys to the literacy tips, so pooled Tables 3, 5, 6 and 7 mix treated and untreated respondents. The tips shift false-news accuracy (Table 4), which is the outcome of interest; Table D.6 uses only the control group but has far fewer observations (N 2450 for discernment).
[reader note] The central causal story (partisanship explains engagement) is never tested against the trace outcome: trace data and congeniality bias are not linked at the respondent level in any model, and trace outcomes are only 6-10% non-zero. The argument rests on parallel age patterns across separate outcomes.
[reader note] The literacy test uses a null age-by-treatment interaction with a standard error around 0.08 on discernment, against a pooled effect of 0.1274; the design cannot rule out a moderate heterogeneity. An equivalence or minimum detectable effect analysis is absent (see Lakens TOST).
[reader note] Dozens of coefficients across Tables 2-7 and D.2-D.17 are starred at three levels without any correction; the single p = .031 interaction is discussed ad hoc. Footnote 3 calls one test pre-registered while the Discussion calls the study exploratory.
[reader note] Table 1 says older Americans find hyperpartisan headlines 'More accurate', but Table 6 shows no difference in wave 1 (0.0107, 0.0284) and an effect only in wave 2, where all 16 headlines were rated and prior exposure effects (Lyons 2023) can operate. Table 7 age main effects are negative.
[reader note] Only four hyperpartisan headlines (two per party, from named outlets such as Infowars and Daily Kos) are used, and headline fixed effects with respondent clustering treat headlines as fixed; inference to hyperpartisan content in general ignores headline sampling variance (Judd, Westfall and Kenny 2012 crossed random effects).
[reader note] Dubious-site visits are a rare binary outcome analysed with a linear probability model; Table D.4 logit agrees in sign. The count outcome has maximum 438 and R2 of 0.01, so OLS standard errors are sensitive to outliers.
[reader note] Reported sample sizes are not fully consistent: the abstract gives 9,944 respondents, but wave 1 sizes in the Data section sum to a larger number; web-tracking n is 4484 in the text versus 4365 in Table 2, with no explanation of listwise deletion. Table 4 has N 9813 and 9797 for the same false-news outcome.
[reader note] Age is conditioned on political interest and knowledge, which are themselves outcomes of age in the authors' account (Table D.11); the authors raise post-treatment bias for digital literacy but not for these controls. The coefficient on age is therefore a controlled direct association, not a total one.
[reader note] With all surveys in 2018, age is perfectly confounded with birth cohort (Hobbs-style APC non-identification); the paper acknowledges this but nonetheless interprets age patterns as life-course effects.
