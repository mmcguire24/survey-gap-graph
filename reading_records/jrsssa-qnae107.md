---
paper_id: jrsssa-qnae107
doi: 10.1093/jrsssa/qnae107
title: Studying Chinese immigrants' spatial distribution in the Raleigh–Durham area by linking survey and commercial data using romanized names
authors: ["Eric A. Bai", "Botao Ju", "Madeleine Beckner", "Jerome P. Reiter", "M. Giovanna Merli", "Ted Mouw"]
journal: JRSS A
date: 2025-01
source_url: https://arxiv.org/pdf/2310.13907
source_version: arXiv preprint v1 (submitted version, October 2023, titled 'Research Note: Bayesian Record Linkage with Application to Chinese Immigrants in Raleigh-Durham (ChIRDU) Study'); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-8 (density maps, histograms, decision tree) are images and not in the text; only captions and surrounding prose seen", "published JRSS A version not read; text is the arXiv v1 including supplement"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can survey respondents from a small link-traced immigrant sample be linked to a commercial residential database by name, zip code and age, despite different Chinese name romanizations, so that their residential locations can be mapped with linkage uncertainty propagated?

## Setup and estimand
Two files: ChIRDU (survey, 509 respondents, names standardized to pinyin) and InfoUSA (commercial, filtered to Chinese-ethnicity-coded households). Bipartite linkage: each survey record has at most one InfoUSA record. Target quantities: the linkage structure Z, the number of survey respondents with a link, and the spatial density of residences of linked respondents (overall and by duration of residence).

## Data
ChIRDU Study: 509 foreign-born adults (mainland China, Taiwan, Hong Kong) living in Raleigh-Durham, collected March 2018 to January 2019 by Network Sampling with Memory (link tracing, 7 seeds, 502 recruited by referral); restricted access (identifiable, IRB protocol). InfoUSA (Data Axle) 2018 commercial file, proprietary; after filtering by zip code and Chinese ethnicity code, 18,934 individuals. Linking fields: first name, last name, zip code, age.

## Methods
Sadinle (2017) Bayesian bipartite record linkage (Fellegi-Sunter mixture with conditional independence across fields, Dirichlet priors with all parameters 1, beta prior on matchings with both parameters 1), fitted by Gibbs sampling in the R package BRL. Novel four-level name comparison: exact pinyin match; exact match to the Wade-Giles conversion; Jaro-Winkler above 0.9; otherwise. Zip code binary; age binary within five-year bins. Posterior mode of Z used as point estimate; kernel density plots of linked residences. Supplement adds group-wise link rates and a concentration ratio (sum of the c largest posterior match probabilities).

## Assumptions (as stated or clearly required)
- Each person appears at most once in each file (bipartite)
- Comparison fields are conditionally independent given match status (Fellegi-Sunter)
- Pairs are treated as independent in the likelihood, with the one-to-one constraint entering through the prior
- Wade-Giles equivalents plus Jaro-Winkler cover the romanization variation in InfoUSA
- InfoUSA ethnicity code correctly retains Chinese immigrants
- Flat priors are adequate
- ChIRDU is representative of the local Chinese foreign-born population (asserted from an earlier ACS comparison)

## Evaluation design
No ground-truth links. Quality judged by: posterior interval for the number of links, comparison with exact matching on all four fields, trace plots, similarity of density plots across nine MCMC draws, comparison of linked-respondent density with density of all eligible InfoUSA residences, link rates by duration, education, age and sex, number of distinct posterior matches per respondent, and concentration ratios.

## Key results (with numbers)
- 364 (71%) of 509 respondents have a Wade-Giles first or last name differing from pinyin
- About 9.6 million name pairs compared; around 10,000 matched on pinyin first name, 140,000 on pinyin last name, only 441 on both
- Approximately 16,000 pairs matched exactly on the Wade-Giles transformed name, approximately 113,000 pairs had Jaro-Winkler above 0.9, approximately 8 million below 0.9
- MCMC: 10,000 iterations, first 1,000 discarded, H = 9000 draws
- Posterior mode: 196 individuals with a link, 95% posterior interval (182, 219); 313 without a link, interval (290, 327); described as roughly 39% match rate
- Exact match on all four fields gives only 64 matches; abstract of conclusion calls this a three-fold increase
- Linked residences cluster in Chapel Hill and Morrisville/Cary
- Duration under five years: 63% married with children, on average 7.5 years younger; duration five years or more: 81% married with children
- Supplement: average link probability 0.30 for 0-10 years of duration (64% of ChIRDU) versus 0.57 for 10-20 years; 0.17 for high school or less versus 0.47 for postgraduate; 0.13 for age 70+; 0.43 male, 0.37 female
- Only 93 (~18%) respondents have 10 or fewer distinct matches across draws; 191 (~38%) have 20 or fewer

## Stated limitations
- Substantial linkage uncertainty (many distinct matches per respondent)
- Lower link rates for short-duration residents, low education and extreme ages, attributed to poorer name quality
- ChIRDU excludes international students who may appear in InfoUSA
- InfoUSA ethnicity imputation may drop some Chinese immigrants
- Address-level maps cannot be shown for confidentiality
- Some ChIRDU participants may simply not be in InfoUSA

## Stated future work
- Apply the four-level comparison vector to other transliteration settings and commercial files
- Propagate linkage uncertainty to downstream analyses by computing estimates on each posterior draw and combining with multiple imputation rules (Rubin)

## Claims and support
Four-level name comparison vector yields many more links than exact matching on all four fields (196 versus 64) | application | Linkage Analysis section
Posterior link count 196 with interval (182, 219) | application | MCMC output
Linked respondents cluster in Chapel Hill and Morrisville/Cary, shorter-duration respondents nearer city centres | application | density plots, Figures 2-4
Linked ChIRDU spatial distribution is similar enough to InfoUSA to support neighbourhood analysis | argument | visual comparison, Figure 5
Matching quality is lower for some demographic groups | application | supplement Tables 2-5
Approach generalizes to other name transliterations | argument | concluding remarks
Jaro-Winkler alone is inadequate for Chinese romanized names | argument | one artificial example (Zhen/Zheng, 0.96)

## Reader notes
[reader note] No ground truth is used: no clerical review sample, no estimate of false-match rate, so the claim that the Wade-Giles level improves matching rests on a larger count of links, not on more correct links. More links can also mean more false links. [reader note] Fellegi-Sunter conditional independence across fields is doubtful here: first and last name share the same romanization regime, and zip code and age are correlated with name quality; dependence inflates match weights. [reader note] Link rates vary strongly by duration, education and age (Tables 2-5), so the linked subset is selected, yet duration-specific density comparisons (Figures 3-4) and the comparison against InfoUSA density in Figure 5 do not model or weight for this selection. [reader note] The sample is link-tracing (Network Sampling with Memory) with no known inclusion probabilities, but is called population representative; density estimates ignore the design. [reader note] Text-table inconsistencies: roughly 39% match rate in the main text versus 40% overall in the supplement; the main text says the spatial set is indexed j up to nA where nB is meant; Table 1 labels the last-name comparison column as gamma 1; supplement sums run l from 0 although levels start at 1. The 'three-fold' claim: 196/64 is about 3.1 (derived by the reader). [reader note] Link probabilities in the supplement tables are averages of posterior probabilities, while the text defines p_g as an indicator share, so the two measures are mixed. [reader note] The posterior mode of Z is used for density plots even though most respondents have many distinct matches; draw-wise densities or Rubin combining rules would be the coherent route and are only suggested. Nine draws shown are not a formal uncertainty measure for density. [reader note] Sadinle (2017) shows the mode of Z need not minimize a sensible loss; with Bayes estimates under the 1-0-2 loss one can leave pairs unlinked. [reader note] Sensitivity to the Jaro-Winkler cutoff, bin width and flat priors is not examined, nor is blocking by zip code (only zip codes reported by respondents are retained, which truncates the candidate set).
