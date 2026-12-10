---
paper_id: poq-nfac052
doi: 10.1093/poq/nfac052
title: Estimating the Between-Issue Variation in Party Elite Cue Effects
authors: ["Ben M. Tappin"]
journal: POQ
date: 2022-Winter
source_url: https://www.psyarxiv.org/files/osf/p48zb_v1/3/Tappin_2023_elite_cues_variation.pdf
source_version: submitted version (PsyArXiv/OSF preprint, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-4 (only captions seen; numbers in panels beyond the text not visible)", "Supplementary Material (priors, model tables, diagnostics, order-effect checks, sample characteristics, domain assignments)", "Model equations partly garbled in extraction (reconstructed from the variable descriptions)"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How much of the large between-study spread in party elite cue effects could come from heterogeneity in the policy issues studied, and does that between-issue spread have identifiable correlates?

## Setup and estimand
Estimand is the standard deviation of issue-specific average treatment effects (ATEs) of a party cue on opinion, scaled 0-1 so that effects read as percent of the scale. The implied range (mean plus or minus 2.3 SD of a normal distribution of issue ATEs) is compared with the roughly 40 percent between-study range reported by Bullock (2011). Outcomes are recoded so that higher means agreement with the in-party cue.

## Data
(1) Reanalysis of Barber and Pope (2019): 2017 YouGov experiment, 1,300 US adults, 10 policy questions, 13,000 observations, four arms (Liberal Trump N=200, Conservative Trump N=200, Republicans in Congress N=400, control N=500); public replication data. (2) Original experiment, August 2020, 1,730 US adults from Lucid (quota sampling), 34 policy issues with Trump and Obama cues taken from isidewith.com, each respondent shown about six target issues with independent per-issue randomisation, 1-7 Likert rescaled to 0-1; 1,240 non-pure-independent respondents and 7,460 observations; 384 passed an attention check (2,297 observations). Replication data public on OSF. Also a sample of 50 published cue papers coded for number of issues (supplement).

## Methods
Bayesian multilevel linear model (brms) with respondent random intercepts, issue random intercepts and issue random slopes on cue, correlated intercept and slope, weakly informative priors. Range computed as mean ATE plus or minus 2.3 posterior SD of ATEs. Robustness subset to attentive respondents. Exploratory second model with policy-domain varying ATEs (10 domains from isidewith.com). Analysis unweighted; pure independents dropped.

## Assumptions (as stated or clearly required)
- Issue ATEs are normally distributed across a population of issues
- The 34 issues (or 10 issues) represent the universe of cue-relevant issues
- Recoding by respondent party makes the expected cue effect directionally the same for all respondents and issues
- Respondent-level random intercepts account for repeated measures
- Lucid quota sample treatment effects generalise to the US population
- Random assignment per issue with no carryover across questions (checked by question order, supplement)
- Bullock's 40 percent range is a fair benchmark for between-study variation

## Evaluation design
Estimation on two datasets; comparison of the implied range with Bullock's 40 percent; robustness to attention filtering and to question order (supplement); descriptive correlation of issue intercept and slope; exploratory domain model. No simulation of the range estimator.

## Key results (with numbers)
- Reanalysis: SD of ATEs across issues 0.01 (Liberal Trump), 0.06 (Conservative Trump), 0.03 (Republicans in Congress); ranges 0.06, 0.26, 0.14, i.e. 6 percent, 26 percent, 14 percent of the scale
- Mean ATE for Liberal Trump cue 0.09; largest issue ATE Climate Change (0.16), smallest Guns Background (0.06)
- Original experiment, full sample: mean ATE 0.08; SD of ATEs 0.03; range 0.16; largest raw ATE issue 15 (Federal Reserve audit) 0.21; smallest issue 3 (body cameras), a negative raw ATE
- Attentive respondents (384 of 1,240, about 31 percent): SD rises to 0.06, range 0.27, about two-thirds of 40 percent
- Correlation between issue intercept and slope: -0.70, 95 percent HPDI [-0.95, -0.28] (all) and -0.77 [-0.99, -0.35] (attentive)
- Domain model: foreign policy ATE 10-11 percent of scale; crime and social policy 4-7 percent
- Summary: between-issue range between one-third (16 percent) and two-thirds (27 percent) of the between-study range; four of five reported estimates lie between 14 percent and 27 percent
- In the literature sample of 50 papers, median number of issues is 2 and citation-weighted mean 2.65

## Stated limitations
- Estimated ranges vary from 6 percent to 27 percent across analyses; wide uncertainty intervals
- Results do not prove that most between-study variation is due to issues
- Domain rank order is subjective and based on few issues per domain; post-hoc exploration
- Lucid sample is not fully representative; attention declined in 2020
- Cannot causally separate pretreatment, salience and issue character

## Stated future work
- Study whether some respondent types (e.g. the politically knowledgeable) are more discerning across issues
- Test and refine theories of between-issue variation with larger issue samples
- Build on domain-level estimates

## Claims and support
- Between-issue range of cue effects is substantively large, 16 to 27 percent of scale in the new experiment | application | Figures 2-3
- That range equals one-third to two-thirds of the between-study range, so issue heterogeneity could explain a large share of between-study variation | argument | Introduction, Conclusion
- Raw issue-level ATE ranges overstate the true range because of sampling noise, motivating multilevel estimation | argument | Analytic Strategy
- Cue effects are weaker on issues with higher baseline in-party agreement | application | intercept-slope correlation
- Foreign policy issues show stronger cue effects than crime and social policy | application | Figure 4 (exploratory)
- Question order does not drive results | application | supplement only (not seen)

## Reader notes
- [reader note] The comparison of issue-level range with Bullock's range is not like with like: Bullock's range is of observed study estimates (including sampling error, different scales, cues, samples), while the paper's range is a 98 percent interval of a latent normal distribution of true ATEs. A normal 2.3 SD interval is not the expected sample range of 50 draws, which grows with the number of studies.
- [reader note] The abstract and text say between one-third and two-thirds, and one passage says a 'large minority' while another says a 'majority' of between-study variation could be explained. Comparing ranges (linear in SD) says nothing about variance shares; squared ratios would be far smaller. The wording is inconsistent.
- [reader note] Reported range appears inconsistent with the rounded SD: 0.03 times 4.6 is about 0.14, not 0.16 (rounding of SD likely); the Liberal Trump SD of 0.01 gives about 0.05, reported 0.06. Likely rounding but the unrounded SD is not printed in the text.
- [reader note] The attentive subsample (31 percent) doubles the SD from 0.03 to 0.06 while the mean ATE is similar and sample falls by about two thirds; with HPDIs this wide the difference may be noise, and attention is correlated with covariates, so the filtered sample is a selected population. Simple dilution by inattentive respondents with zero effect would shrink the mean too, so the pattern is not explained by dilution alone.
- [reader note] With only J=10 issues in the reanalysis the posterior SD is strongly prior-dependent (Gelman 2006: half-Cauchy or half-t priors on group SDs); sensitivity to the prior is not shown in the main text. SD of 0.01 for one arm versus 0.06 for another from the same issues suggests that heterogeneity depends on cue type or is poorly identified.
- [reader note] The 34 issues were selected from one website where Trump and Obama disagree, so the sample of issues is not a random draw from a defined population of issues; the SD describes variation in this convenience set and the normal-population interpretation is an untested assumption.
- [reader note] The outcome is a 1-7 Likert scale treated as interval (rescaled to 0-1) and the model is Gaussian; effect in percent of scale depends on this cardinal assumption, and a 'Not sure' midpoint is mixed with substantive opinion. The treatment in the new experiment shows both Trump and Obama positions, whereas Barber-Pope arms show one cue, so the two sets of ranges are not directly comparable.
- [reader note] Exploratory analyses (intercept-slope correlation, domain ATEs) are not adjusted for multiplicity; the negative intercept-slope correlation may be partly mechanical (ceiling effects on the 0-1 scale where baseline agreement is high, and regression to the mean in shared noise), not necessarily pretreatment.
- [reader note] Respondents are shown about six issues, so cue exposures within respondent are correlated; the model includes respondent intercepts but not respondent-specific slopes, so heterogeneity across respondents in cue susceptibility may load onto issue SD or the residual.
