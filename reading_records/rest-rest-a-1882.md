---
paper_id: rest-rest-a-1882
doi: 10.1162/rest.a.1882
title: How Credible Are the Findings from Online Experiments?
authors: ["Abel Brodeur", "Nikolai Cook", "Anthony Heyes", "Lamis Kattan"]
journal: Review of Economics and Statistics
date: 2026-10-16 (online)
source_url: https://pure-oai.bham.ac.uk/ws/files/321517405/accepted_version_MTurk_P_Hacking.pdf
source_version: peer reviewed (accepted) version from the University of Birmingham repository; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["all figures (z-curves, p-curves) and tables (Tables 1-3) are not in the text file, only their descriptions", "appendix tables and figures (A1-A35)", "footnote and table numbers for Table 1 and 2 not seen"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How far can a reader trust a randomly picked MTurk experiment published in a top business-school journal, given p-hacking, publication bias and under-powered samples among researchers?

## Setup and estimand
Unit is a main-effect test statistic converted to a z-statistic. Target is the shape of the z-curve and p-curve versus the shape expected without selective reporting (non-increasing p-curve, no discontinuity at 1.96), the relative publication probability of significant versus insignificant results (Andrews-Kasy), and correlations of distortion with field, journal rank, time, sample size, cost and power discussion. Not a causal design.

## Data
Hand-collected: 22,989 test statistics from 1,031 articles in 55 journals rated 4 or 4* in the 2018 ABS Academic Journal Guide, 2010 to 2021, MTurk samples only, main results from text and tables. Article-level covariates: journal, year, authors, power or sample-size rationale, pay per participant, task time. Comparison set: 3,523 tests from 156 offline laboratory-experiment articles in the same journals and years. Author economist flag from two RePEc lists (2,241 names, Jaccard matching at 0.8). Access: collected by authors; public availability not stated in text.

## Methods
Kernel density of z-statistics (Epanechnikov, boundary correction); Elliott, Kudrin and Wuthrich (2022) battery on the p-curve (binomial, Fisher, CS1, CS2B, least concave majorant, Cattaneo-Jansson-Ma discontinuity); probit caliper tests around 1.96 with article-clustered errors; Andrews and Kasy (2019) relative publication probability with Kranz and Putz (2022) specification test; de-rounding by uniform redraw and Kranz-Putz significand cut; article weights; Kolmogorov-Smirnov comparisons of splits by sample size, power discussion and cost.

## Assumptions (as stated or clearly required)
- Test statistics are the correct two-sided z equivalents; coefficient over SE treated as asymptotically standard normal
- Hand-coded set of main-effect tests is the relevant universe
- No-selection p-curve is non-increasing (Elliott et al. Theorem 1); Andrews-Kasy requires effect size independent of SE
- Within-article dependence handled by clustering, weights or one test per article
- Lab comparison set is comparable after matching field composition

## Evaluation design
Visual z-curve comparisons by field, journal rank, period (2010-2015 versus 2016-2021), economist authorship, part- versus all-MTurk, lab versus MTurk, below versus above median sample size, with versus without sample-size rationale, below versus above median cost. Formal tests on each subsample. Robustness to de-rounding, weights and dropping F, Wald, chi-squared tests.

## Key results (with numbers)
- Distribution has a peak just above z=1.96 and a local minimum around 1.75
- Andrews-Kasy: a significant result is 4.60 times more likely to be published (intro prints 4.61)
- Median participants 249; mean 450 (SD 814, range 20 to 15,166); a two-sided mean comparison at 249 is powered at 80% only for effects of at least 0.175 SD
- Only 12 percent provide any sample-size rationale; 39% (Economics & Finance), 23% (Management & Accounting), 13% (Sector & Social Studies), 8% (Marketing)
- Mean participants 1,908 (Economics & Finance), 517 (Management), 382 (Marketing), 390 (Sector & Social Studies)
- Mean pay per participant 1.30 USD; median experiment cost about $260, median participant about $0.80
- Elliott tests: all reject except Fisher in the full sample; with one test per article the binomial test gives p=0.126; across 1,000 random subsets binomial rejects 24%, discontinuity 67%, CS1 22%, CS2B 98%, LCM and Fisher never
- Caliper: Marketing about 15 percentage points more likely to be just significant than Economics & Finance; 4* and post-2015 coefficients small and insignificant; power discussion lowers the probability by about 4 to 7 percentage points
- Lab comparator has a similar valley and peak; MTurk peak density above 0.4

## Stated limitations
- Elliott tests are joint tests of p-hacking and publication bias, cannot be separated
- Andrews-Kasy specification test rejects in the full sample and in every field
- Cannot separate online experimentation from disciplinary norms; field, journal choice are endogenous
- Only MTurk; no external validity to Prolific etc.
- No formal model of researcher behaviour; correlations with sample size and cost are not causal
- Economics result rests on a smaller sample

## Stated future work
- Explain why part-MTurk articles show more distortion than all-MTurk
- Other platforms such as Prolific

## Claims and support
Widespread p-hacking and publication bias in MTurk articles | application | Figure 2, Section 4, Elliott battery and caliper tests
Significant result 4.60 times more likely to be published | application | Appendix Table A6, with failed specification test A7-A8
Marketing worst, Economics & Finance little distortion | application | Figure 3, Table 3, Table A2
No improvement over time and no 4* versus 4 difference | application | Figures 4-5, Table 3
Smaller samples and no power discussion go with more distortion | application | Figures 9-10, Table 3, KS tests
MTurk is no worse than offline lab experiments | application | Figure 7, Appendix Figure A17
Low data cost drives distortion via sequential experimentation | argument | cost-split Figure 11 correlation only; lab comparator cuts against it
Larger samples are the remedy | argument | conclusion, no analysis

## Reader notes
[reader note] The Andrews-Kasy specification test rejects everywhere, yet 4.60 is carried into the abstract-level narrative; no sensitivity of the ratio to the violation is given.
[reader note] Tests are not independent: 22,989 tests come from 1,031 articles, often sharing one sample. The one-per-article rerun gives binomial p=0.126 and rejection in only 24% of 1,000 subsets, so the full-sample rejection partly reflects pseudo-replication. Elliott et al. design the battery for one test per study.
[reader note] Inconsistency: footnote 11 says 58% of articles rely solely on MTurk, while Section 5.1 says around 30 percent do (and Section 2 says 70% include non-MTurk results, consistent with 30%).
[reader note] Inconsistency: the lab comparison set is stated as 3,523 tests, but the field counts 507, 1,584, 920 and 121 sum to 3,132 (derived by reader).
[reader note] Economics & Finance mean sample size is 1,908, yet the text calls the distribution relatively unskewed and centred around 500; mean and centre disagree unless a few very large studies drive the mean.
[reader note] The 4.61 in the introduction versus 4.60 in Section 4.2 are the same estimate printed twice differently.
[reader note] Sample size, field, cost and power discussion are strongly collinear; marginal splits by median (KS tests with p<0.000) are not conditional comparisons and ignore field. The caliper probit does condition, but only for power discussion, not for sample size.
[reader note] Many sub-battery tests across fields and subsamples (Table A2) are counted by rejections with no multiplicity control; the authors acknowledge counting does not measure extent.
[reader note] Converting F, chi-squared and coefficient/SE tests to z with no degrees-of-freedom correction can bias small-sample statistics (t with few df) toward the right; the paper checks robustness only by dropping F, Wald, chi-squared.
[reader note] Method has survey uses: caliper and p-curve tests could audit published survey experiments; MTurk itself is a nonprobability sample (REP.selection.nonprob) but the paper explicitly says nothing about respondent validity.
