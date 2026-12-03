---
paper_id: poq-nfag049
doi: 10.1093/poq/nfag049
title: Lingua Franca of Ideology? Common and Country-Specific Measures of Symbolic and Operational Ideology in Asian and Western Countries
authors: ["Ikuma Ogura", "Hirofumi Miwa", "Tetsuro Kobayashi", "Yuko Kasuya"]
journal: POQ
date: 2026
source_url: https://europepmc.org/article/PMC/13553003
source_version: publisher version (open access via PMC)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figure 1 and Figure 2 (images; only captions and text description read, so no numeric values for accuracy, F1, pseudo R2 or extremity coefficients)", "Supplementary Material (questionnaires, quota details, formulas, regression table S.11, robustness analyses)", "Tables 3, 4, 5 were flattened by the extraction; column assignment (e.g. UK/US cells) was reconstructed from the text", "Replication data on Dataverse not opened"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do common cross-national ideology items (left-right self-placement and a CSES spending battery) measure symbolic and operational ideology as well as items tailored to each country, in Asian and Western countries?

## Setup and estimand
Four respondent-level ideology scores per country: common symbolic (11-point left-right), country-specific symbolic (11-point scale with expert-chosen labels), common operational (graded response model score from eight spending items) and country-specific operational (GRM score from five paired-statement issue items). Estimands are within-country test-retest correlations, correlations between symbolic and operational scores, shares of don't-know and midpoint answers, out-of-sample vote-choice prediction quality, and regression coefficients of ideological extremity on support for democratic procedures.

## Data
Own two-wave online panel surveys in 2024 around national elections in Taiwan, Indonesia, South Korea, India, UK, Japan, US. Opt-in nonprobability samples with quotas on gender, age, region (US also race/ethnicity) from Rakuten (five countries) and PureSpectrum (UK, US). Pre-election N per country between 3,742 and 4,000 (Taiwan 3,992, Indonesia 3,742, Korea 4,000, India 4,000, UK 3,998, Japan 3,995, US 3,877); post-election N Taiwan 3,342, Indonesia 1,963, Korea 2,683, India 1,950, UK 1,249, Japan 2,776, US 1,221. No weights. Expert surveys (invited eight to fourteen scholars, three to eight responded per country; average of 5.4 experts) used to build country-specific items. Replication data and R scripts public on POQ Dataverse; supplementary material online.

## Methods
Expert survey to pick labels and up to five salient issues; graded response model for operational scores (higher means more right); Pearson correlations between waves with tests comparing common vs specific correlations; descriptive shares of DK and midpoint; repeated random subsampling (100 repetitions) validation with multinomial logit predicting five-category vote choice (top two or three parties/candidates, others, abstention) from one ideology measure plus demographics and country fixed effects, scored by accuracy, mean F1, McFadden pseudo R2; linear regressions of CFA-based support for democratic procedures on absolute extremity, with standardized variables and covariates, pre-election data only.

## Assumptions (as stated or clearly required)
- Country-specific scales are comparable in the sense that standardizing them is enough for cross-country use
- Expert-identified labels and issues reflect elite-level ideological conflict in each country
- Test-retest correlation, DK/midpoint shares and vote prediction are valid indicators of measurement validity
- Sample unrepresentativeness is stated to matter little because measures are compared under identical conditions
- GRM treats each issue battery as measuring one dimension
- Attention check and quota-based opt-in panels give usable respondents

## Evaluation design
Five within-country comparisons of common vs specific measures (stability, symbolic-operational association, comprehension proxies, vote prediction, extremity and democratic procedures). Data analysis was not preregistered, although data collection was preregistered.

## Key results (with numbers)
- Test-retest correlations (Table 3): symbolic common 0.60, 0.72, 0.62, 0.68, 0.77, 0.81, 0.83 for Taiwan, Indonesia, Korea, India, Japan, UK, US; symbolic specific 0.73, 0.77, 0.61, 0.71, 0.72, 0.86 (UK not available); operational common 0.53, 0.60, 0.46, 0.44, 0.68, 0.41, 0.58; operational specific 0.81, 0.83, 0.41, 0.45, 0.80, 0.83, 0.81. Exceptions where common is higher: symbolic Japan and operational Korea.
- Symbolic-operational correlation (Table 4): with common indicators negative in Taiwan (-0.01), Indonesia (-0.13) and India (-0.22); with country-specific indicators 0.52 (Taiwan), 0.59 (Indonesia), 0.36 (Korea), 0.27 (India), 0.41 (Japan), 0.53 (US).
- DK share common vs specific (Table 5): Taiwan 0.28 vs 0.09, Indonesia 0.17 vs 0.05, Korea 0.13 vs 0.10, India 0.09 vs 0.04, Japan 0.31 vs 0.29. Midpoint share Indonesia 0.36 vs 0.19, Korea 0.29 vs 0.27, India 0.17 vs 0.11, Japan 0.30 vs 0.24; Taiwan 0.36 vs 0.38.
- Vote-choice prediction: country-specific measures, especially operational, gave higher accuracy, F1 and pseudo R2 than common ones before and after elections (figure only, no numbers in text).
- Extremity: with common indicators operational extremity is negatively and significantly associated with support for democratic procedures in all countries; with country-specific operational measures the association is positive in six of seven countries (Indonesia the exception). Symbolic extremity in Taiwan and Japan positive at p-values 0.051 and 0.055; South Korea negative at p = 0.038.

## Stated limitations
- Only seven countries
- Cannot say what the common measures capture in each country
- Unclear why common measures perform better in some countries than others
- Nonprobability samples; quota targets relaxed in some countries; India survey in English only
- No response rates can be computed

## Stated future work
- Replicate in other Western and non-Western countries and find appropriate labels and issues
- Study how voters understand left-right labels and what common issue batteries reflect
- Explain cross-country variation in how well common measures work

## Claims and support
Country-specific measures more stable over time than common | application | Table 3
Country-specific symbolic and operational ideology more strongly associated than common ones | application | Table 4
Respondents understand country-specific labels better than left-right | application | Table 5 (DK and midpoint shares)
Country-specific measures predict vote choice better | application | Figure 1, 100 random subsamples
Extremity relates differently to democratic procedures depending on measure | application | Figure 2, Supplementary table S.11
Sample unrepresentativeness is of little consequence for the comparison | argument | footnote 2
Country-specific measures preserve comparability through standardizing | argument | Previous literature section

## Reader notes
[reader note] No variance is reported for the Table 5 shares and no test for DK or midpoint differences; midpoint and DK differences of 0.29 vs 0.27 (Korea) or 0.30 vs 0.24 are described as support without any test, and DK is only a proxy for comprehension (it also reflects willingness to answer, label salience, translation).
[reader note] The comparison is confounded by instrument features: common operational uses eight spending items on a five-point scale, specific operational uses five paired-statement items tied to current elections and parties. Issues chosen for salience in the election naturally predict vote choice and correlate with party-linked labels; this is partly criterion contamination, not evidence of better construct measurement. Item count also affects GRM reliability and test-retest.
[reader note] Test-retest differences are compared as correlations across waves with different attrition (e.g. post-election N 1,221 in US versus 3,992 pre in Taiwan; attrition selection can differ by country). Dependent correlations from the same respondents need a test such as Steiger or a bootstrap; the paper says only that p-values come from tests of common vs specific stability. Multiplicity across about 26 comparisons is not controlled.
[reader note] The extremity analysis uses absolute value of a GRM score; the score origin is arbitrary (identifying constraint of mean zero within the sample), so absolute distance is not a comparable extremity across common and specific batteries. Extremity is also mechanically tied to response style and to the answer scale length (11-point vs five-point items), so sign reversals may reflect acquiescence or sophistication, as the authors concede.
[reader note] Inconsistent text: the extremity paragraph says common operational extremity is negative across all countries, then says symbolic extremity is negative in Indonesia, Korea, India and the US, and a later sentence mixes operational and symbolic; the reader cannot verify which of the 28 coefficients is meant without table S.11. Reporting of p = 0.051 and 0.055 as '10 percent level' effects after a nonpreregistered analysis is weak.
[reader note] Test-retest correlation measures reliability, not validity; higher stability for specific measures could be due to higher salience or more variance (reliability depends on true-score variance) and is not a test of measurement invariance. Cross-country comparability of the specific scales is asserted, not tested (the abstract title asks about a lingua franca, but no invariance model such as multigroup IRT or alignment is fit; see Davidov et al. on invariance in ESS).
[reader note] Vote prediction pools seven countries with country fixed effects, so country-specific response categories (party lists) mean the vote-choice outcome is on a different scale per country; the pooled multinomial model imposes common ideology slopes across countries, which handicaps any single common measure and the comparison is not apples to apples. The reported mean +/- 1 SD over 100 subsamples reflects split variability not sampling uncertainty, so no inference on differences is available.
[reader note] Nonprobability samples with deviations from age quotas and no weights; the claim that selection matters little for comparing measures is an unverified assumption of constant measurement properties across selected and unselected groups. Item nonresponse is dropped listwise in regressions, but DK is itself the outcome in Table 5, so complete-case analysis conditions on the comprehension variable under study.
[reader note] The UK has no specific symbolic scale (experts said left-right), so UK is a natural benchmark where common should equal specific; the UK common symbolic test-retest 0.81 and US 0.83 are above Asian values, consistent with the authors' conjecture but also with different panel vendors (PureSpectrum vs Rakuten), which is confounded with Western vs Asian.
