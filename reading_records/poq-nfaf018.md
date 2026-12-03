---
paper_id: poq-nfaf018
doi: 10.1093/poq/nfaf018
title: Advertising Online Surveys on Social Media: How Your Advertisements Affect Your Study
authors: ["Anja Neundorf", "Aykut \u00d6zt\u00fcrk"]
journal: POQ
date: 2025-Summer
source_url: https://europepmc.org/article/PMC/12369937
source_version: publisher version via PMC (hybrid open access)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary material (all advertisements, per-advertisement composition, regression tables, section 8 cross-national results)", "figures 1 and 2 not in text"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How does the content of a paid social media advertisement (neutral, thematic, incentive based, mixed) change cost per completed survey, sample composition relative to national benchmarks, and response quality?

## Setup and estimand
Controlled comparison (not randomized) of 23 Meta advertisements in three studies. Outcomes: cost per recruit, share of groups in the sample versus population benchmark, and four response-quality indicators. Contrasts are between advertisement categories and between variants of incentive-based advertisements.

## Data
Respondents recruited through Facebook and Instagram advertisements in Turkey (Studies 1 and 3) and Spain (Study 2), May 2021 to June 2022, more than 30,000 respondents. Benchmarks: CSES Wave 5 (Turkey) and ESS Round 9 (Spain), weighted. Replication data are public on Dataverse; supplementary advertisement-level tables were not in the text file.

## Methods
- Same targeting, optimization, duration and daily budget across advertisements within a study
- Costs computed on the first 250 recruits per advertisement, including incentive cost
- Sample composition tabulated by strategy against benchmarks, descriptively
- Response quality: logit models (attention check, open-ended response, recontact) and OLS on square root of word count, with demographic and political controls and study fixed effects, neutral as baseline
- Preregistered on OSF

## Assumptions (as stated or clearly required)
- Advertisements are comparable because settings are identical, although users were not randomly assigned
- Respondent self-reports of demographics are accurate
- Benchmark surveys represent the national population
- First 250 recruits are representative of an advertisement's cost over time

## Evaluation design
Three field studies: Study 1 (Turkey) with 12 advertisements, Study 2 (Spain) with 4, Study 3 (Turkey) with 7. Cost is compared descriptively within studies; no tests of cost or composition differences; regression tests only for response quality.

## Key results (with numbers)
- Thematic advertisements cheapest: Study 1 average $0.71 versus $1.53 neutral and $1.01 incentive based; Study 3 thematic $0.10, neutral $0.39, incentive average $0.52; Spain thematic $0.16, neutral $0.76, incentive $1.92
- Incentive cost range in Study 1 from $0.62 to $1.72 (iPad); in Study 3 the advertisement without brand cost $0.85 versus $0.43 for baseline lottery
- Interested in politics: population 14 percent in Turkey; thematic 49 percent (Study 1) and 54 percent (Study 3); incentive based 14 percent (Study 1) and 19 percent (Study 3)
- Female share Study 1: population 51, incentive based 51, neutral 40, thematic 26
- Attention check passed by 78 percent of incentive-based recruits versus 69 percent of others (p = 0.007 with controls)
- Incentive-based respondents were more likely to answer the open-ended question (p = 0.013) and to complete the follow-up (p = 0.000) but wrote shorter answers (p = 0.000)
- Mean open-ended response nine words, median six words; 88 percent answered
- Sample sizes for models: 11,081, 12,208 and 8,924

## Stated limitations
- Other content combinations and incentive types (airtime, cash) not tested
- No statistical tests except for data quality
- Mixed advertisements tested in only one way (incentive in image, politics in text)
- Temporal validity of platform findings
- Foreign university named as source may limit external validity

## Stated future work
- Pool data from multiple researchers' campaigns for statistical analysis of advertisement performance
- Test effects of international source cues
- Monitor platform policy changes

## Claims and support
- Thematic advertisements are cheapest but overrepresent men, older, graduates, politically interested | application | tables 3 and 4
- Incentive-based advertisements give samples closest to benchmarks | application | table 4
- Incentive-based advertisements give higher response quality | application | figure 2 (3 of 4 metrics by the authors' count)
- Chance of winning does not matter at equal expected gain | application | Studies 2 and 3, no test
- Brand mention drives incentive advertisement success | application | Study 3 single advertisement
- Image matters more than text | argument | mixed versus incentive comparison in Study 1

## Reader notes
- [reader note] No randomization of users to advertisements: Meta's delivery algorithm selects who sees each advertisement, so composition differences reflect platform optimization plus content, and advertisements running concurrently compete for the same audience (interference).
- [reader note] Cost and composition comparisons come with no standard errors or tests; with 250 recruits per advertisement and one advertisement per cell in Spain and Study 3, the cost differences cannot be separated from advertisement-level noise.
- [reader note] Inconsistencies: text gives expected return as $0.84 (Study 1), $0.82 (Study 2) and $0.76 (Study 3) for the same GBP 0.60, while the stated rates imply different figures; Study 2 text gives prizes in Euros (10 and 175) but table 5 gives GBP 8.40 and 150; Study 3 text says GBP 8 but table 5 says GBP 8.40; the statement that most incentive advertisements cost less than neutral does not hold in Spain.
- [reader note] The conclusion section dates campaigns June 2021 to June 2023, whereas the design dates are May 2021 to June 2022.
- [reader note] Response-quality models report p values at 0.95 and 0.99 levels across four outcomes and several contrasts with no multiplicity control; conditioning on demographics that are themselves affected by advertisement content is a post-treatment control.
- [reader note] Responses of 'do not know' as attention-check pass can reflect real uncertainty; attention is measured only among completers, so selection into completion differs by arm.
- [reader note] Benchmark comparison is of unweighted sample shares, and the benchmark surveys have their own error; calibration or MRP on top of any advertisement type is the usual remedy and is not compared.
- [reader note] Power calculation (250 per advertisement detects a 15 percent gap) is stated for composition only, and no design-effect or clustering by advertisement is considered.
