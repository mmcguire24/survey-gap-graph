---
paper_id: obes-obes-70038
doi: 10.1111/obes.70038
title: Preschool Duration, Family Background and Long-Term Outcomes: Evidence From the Expansion of Ecole Maternelle in France
authors: ["Francesco Andreoli", "Arnaud Lefranc", "Vincenzo Prete"]
journal: Oxford Bulletin of Economics and Statistics
date: 2026-10
source_url: https://iris.univr.it/bitstream/11562/1201267/1/Oxf%20Bull%20Econ%20Stat%20-%202026%20-%20Andreoli%20-%20Preschool%20Duration%20%20Family%20Background%20and%20Long%E2%80%90Term%20Outcomes%20%20Evidence%20From%20the.pdf
source_version: institutional repository copy listed as submitted version (CC BY-NC-ND); the text read carries the journal's open-access layout; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (Figures 1 and 2 and appendix figures) not visible, only captions", "appendix tables A1 to A15 (including Tables A9, A10, A11 to A15) and the appendix DiD robustness check are not in the text file", "Zenodo replication code and data not inspected"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does a longer stay in the French pre-primary school (ecole maternelle), induced by the 1960s expansion of preschool facilities, change adult educational attainment, employment and earnings, and do the effects differ by father's socio-economic status (SES)?

## Setup and estimand
County-by-cohort preschool supply (schools per 100 children aged 3 to 5, observed when the cohort turns 3) is the instrument for preschool duration (integer 0 to 3 years). Reduced form (Eq. 1, 1') regresses adult outcomes on supply and supply x high-SES. Structural model (Eq. 2) has duration and duration x high-SES as two endogenous regressors, instrumented by supply and supply x high-SES. Because duration is observed only in the 1993 Education and Training survey (FQP) and outcomes only in the Labour Force Survey (LFS), estimation is by Two-Sample Two-Stage Least Squares (TSTSLS). Targets: the effect of one extra year on low-SES children (beta1) and the gradient for high-SES children (beta2).

## Data
Labour Force Survey (INSEE, about 1/400 sample, waves 2003 to 2018 pooled, ages 35 to 45, cohorts 1964 to 1973): 65,125 individuals (33,329 female), microdata. FQP 1993 Education and Training survey: 2432 individuals (1245 female), 2405 with duration reported retrospectively as an integer 0 to 3. National School Register (all schools, aggregated to 96 counties; 64 counties with reliable supply data in 1967, 58 used). Census 1962/1968/1975 tables, older LFS waves and French Regional Database for county-level demand drivers. Access: survey microdata public or by INSEE access rules; authors state code and data for all tables are on Zenodo (not inspected).

## Methods
Reduced form with county and cohort fixed effects, region-specific cohort trends, survey-year effects and county-level demand controls (lagged 3 years), standard errors clustered at county of birth. First stage on FQP, second stage on LFS using shared linking variables (cohort, county, demographics). Second-stage standard errors adjusted by Murphy and Topel. Inverse Mills ratio added for earnings of women. Ordered logit marginal effects for the distribution of duration. Robustness: broader county sample, dropping the three largest cities, three-tier SES, and a simple difference-in-differences check against TWFE bias (details in appendix).

## Assumptions (as stated or clearly required)
- Conditional mean independence of supply from potential outcomes and duration given controls (quasi-random phase-in)
- Exclusion: supply affects adult outcomes only through preschool duration
- Relevance and monotonicity of the instrument across SES groups
- No spillovers (SUTVA)
- LFS and FQP are representative samples of the same population
- Preschool quality stable over the expansion
- Retrospective duration is recorded without bias correlated with the instrument
- Binary father-occupation SES measures family background correctly in both surveys
- Duration effect is linear per year (not testable with these data, according to the authors)

## Evaluation design
Real-data quasi-experiment. Balancing regressions of supply on county-cohort drivers (580 cells, 58 counties, 10 cohorts); placebo-type regressions of later-stage school supply on preschool supply; comparison of LFS and FQP covariate means; sensitivity to sample, controls, spatial heterogeneity, SES partition and a DiD estimator. No simulation.

## Key results (with numbers)
- First stage: one extra preschool facility per 100 children raises duration by 0.698 years (SE 0.321, Table 6 col. 1); text and abstract report 0.69 with 95% CI [0.069,1.327]. With the SES interaction, 0.722 (SE 0.325); interaction -0.042 (SE 0.053). F-tests 4.732 (col. 1), 2.542 (col. 2, p 0.088), 36.934 (col. 3).
- Reduced form, all individuals (Table 4 panel A): primary or less -0.046 (SE 0.022); Bac or more 0.050 (SE 0.028); Bac+2 0.059 (SE 0.026); employed 0.012 (SE 0.041); monthly wage 0.010 (SE 0.027).
- Reduced form SES gradient (panel B): employed 0.042 (SE 0.007), unemployed -0.019 (SE 0.004), monthly wage 0.017 (SE 0.008), Bac or more 0.024 (SE 0.008), Bac+2 0.041 (SE 0.005).
- TSTSLS (Table 7), low-SES duration effects: all insignificant, e.g. employed -0.029 (SE 0.066), monthly wage -0.004 (SE 0.042).
- TSTSLS gradient for high-SES: employed 0.133 (SE 0.024), unemployed -0.064 (SE 0.015), hourly wage 0.029 (SE 0.016), monthly wage 0.054 (SE 0.025), Bac or more 0.083 (SE 0.031), Bac+2 0.137 (SE 0.027). Net effect for high-SES on monthly wage 0.049 (SE 0.043), CI [-3.5%,13.3%].
- Ordered logit (Table 8) marginal effects of supply on P(Dur=0), P(Dur=1), P(Dur=2), P(Dur=3): -0.135, -0.171, -0.100, 0.407.
- Balancing test of all controls: chi-square 3.75, p 0.0005; female participation coefficient 0.023 (SE 0.007).
- Context: share of children with no preschool fell from 12.6% to 5.9% and share completing three years rose from 27.5% to 44% between cohorts 1961 and 1973.

## Stated limitations
- County is the finest geographic level in the surveys, so the policy variable is imprecise
- FQP sample is small, possibly inflating second-stage standard errors
- Retrospective duration cannot be validated
- Non-linearity in duration cannot be tested; estimates mostly reflect the intensive margin
- Earnings selection of women handled by a Heckman control only in a robustness check
- Indirect effects through changed family environment cannot be separated from the direct effect

## Stated future work
- Qualitative and comparative didactic analysis of why high-SES children benefit more
- Separate direct effects from indirect family-environment responses to preschool

## Claims and support
- Supply expansion raised duration by 0.69 years per unit, similarly across SES and gender | application | Table 6, Table 8
- Average long-term labour market effects are small and not significant; education effects positive | application | Tables 4 and 5
- Duration raises the high-SES versus low-SES gap in education, employment and earnings | application | Table 7
- Phase-in of supply is as good as random given controls | application | Table 1
- Weak-instrument consequences do not apply because the two stages use independent samples | citation | Angrist and Krueger, Angrist, Imbens and Krueger (no derivation)
- IV is immune to measurement error in recalled duration | citation | Griliches and Biener et al. cited in a footnote, conditional on instrument independent of the error
- Results robust to TWFE heterogeneity bias | application | appendix DiD (not seen)
- No peer or general-equilibrium effects | argument | reduced-form pattern, Section 4.1

## Reader notes
[reader note] Table 6: the joint first-stage F for the two instruments in the duration equation is 2.542 (p 0.088); the text says it 'cannot reject joint significance' while conceding weak instruments are possible. The argument that two-sample estimation removes weak-instrument problems is not generally right: with a noisy first stage, TSTSLS estimates are biased toward zero and the second-stage variance must include first-stage sampling error (Inoue and Solon 2010; Pacini and Windmeijer 2016). Murphy-Topel is not the standard fix for this design.
[reader note] Two endogenous regressors (duration and duration x SES) require a conditional first-stage F or Kleibergen-Paap rank statistic (Sanderson and Windmeijer 2016); the reported F of 36.934 for the interaction equation is driven by the mechanical SES interaction and says little about relevance of the main effect.
[reader note] Table 1: the text says none of the drivers is associated with supply except female participation, but the joint test of all controls is 3.75 with p 0.0005, which rejects balance. 'As good as randomly assigned' is stronger than this evidence.
[reader note] Text-versus-table labels: the introduction attributes 5.9 pp [0.8,11.0] and 3.8 pp [-1.3,8.9] to high-school degree or above, but these match the Bac+2 column of Table 4 (0.059 with SE 0.026; 0.038 with SE 0.026); the high-school column is 0.050 and 0.037. Section 4.1 states the correct split.
[reader note] Table 5: the last row labelled as the difference in S + S x SES between males and females reproduces the difference in the interaction coefficients alone (employed 0.024 versus 0.059, giving -0.035), not the difference in the linear combinations (0.032 versus 0.035).
[reader note] Sample counts differ across tables (FQP 2432 versus 2405 with duration; LFS education outcomes 65,118 in Table 3 versus 64,893 in Table 4). Table 3 labels the first outcome 'Labour force participation' while Table 4 uses 'Employed'. The abstract says '+0.69 years per additional school created', but the unit is one school per 100 children of preschool age; the table value is 0.698.
[reader note] Table 3 panel B shows significant LFS-FQP differences not only for maternal employment but also for housing quality, share with tertiary degree and share of private schools; the text mentions only maternal employment. TSTSLS needs both samples to come from the same population (Inoue and Solon 2010), and the independence tests in Table A9 were not available to me.
[reader note] No survey weights, design clustering or rotating-panel overlap are discussed. The LFS is a stratified area sample with rotation (footnote 25 says outcomes are used once per respondent), and FQP is a small retrospective survey. With heterogeneous effects, unweighted regressions estimate a sample-weighted average, not a population one (Solon, Haider and Wooldridge 2015).
[reader note] The instrument shifts attendance and duration together (Table 8: mass moves out of every duration below 3). With a multi-valued treatment and one scalar instrument, 2SLS identifies a weighted average of per-year effects (Angrist and Imbens 1995), so 'effect of one more year' needs linearity, which the authors say they cannot test.
[reader note] Excluding 32 of 96 counties for missing register information and 6 more for missing drivers is selection on data availability; the paper checks sensitivity but external validity to excluded counties is not addressed. Inference with 58 clusters and a county-cohort treatment would benefit from wild cluster bootstrap (Cameron, Gelbach and Miller 2008).
[reader note] Many outcomes (eight, by SES, by gender) are reported with no multiplicity control, but the main conclusion (a significant SES gradient across most outcomes) does not rest on a single test.
[reader note] Transfer value: the method (two-sample IV with a cohort-by-area instrument and an interacted endogenous regressor) is relevant to survey data integration, where a variable is observed only in a small survey and the outcome only in a large one.
