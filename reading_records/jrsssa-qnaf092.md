---
paper_id: jrsssa-qnaf092
doi: 10.1093/jrsssa/qnaf092
title: Some statistical aspects of the Covid-19 response (Discussion Paper)
authors: ["Simon N. Wood", "Ernst C. Wit", "Paul M. McKeigue", "Danshu Hu", "Beth Flood", "Lauren Corcoran", "Thea Abou Jawad"]
journal: JRSS Series A
date: 2026-01
source_url: https://arxiv.org/pdf/2409.06473
source_version: arXiv preprint v3 (submitted version, 26 Nov 2025) including the authors' reply to discussants; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (1-18) not seen; only axis text extracted, so plotted curves and credible bands could not be inspected", "supplementary R package, data and lockdown date tables not in the text", "the 50+ discussant contributions are only known through the authors' reply", "some equations (e.g. the ODE system and Fellner-Schall update) are garbled in extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Where did statistical practice or presentation in the UK Covid-19 response mislead the public or policy: risk presentation, life-loss and excess-death measures, use of case counts instead of survey prevalence, omission of individual heterogeneity in epidemic models, and the claim that full lockdowns were needed to reverse infection waves?

## Setup and estimand
- Descriptive and critical review plus several new analyses on public aggregate data.
- Excess deaths: observed weekly deaths minus deaths expected from iterating an age-structured life table (weekly ageing and death) from the population age structure at the start of 2020, with 2017-19 as reference period.
- Fatal incidence: unknown daily new fatal infections f(t) recovered by deconvolving daily Covid deaths with an infection-to-death distribution; E(y_i) = sum over d of exp{f(t_i - d)} pi(d), with a smooth log incidence and negative binomial or Poisson counts; R then derived through a simple SEIR model.
- Heterogeneity: final proportion infected x in an SEIR model with gamma-distributed susceptibility or contact rate, controlled by an immunity coefficient lambda.

## Data
- ONS and PHE weekly UK deaths, population by single year of age (2017 and 2020) and life tables; public aggregate.
- UK government Covid case and death dashboards; ONS infection survey prevalence and incidence reconstructions; REACT-2 incidence digitized from Ward et al. (2021); all public or published aggregates.
- Daily Covid deaths by exact day of death for 10 countries (England, Scotland, Belgium, Denmark, Italy, the Netherlands, Portugal, Spain, Sweden, Switzerland); public aggregate; lockdown dates and sources in the supplement.
- Marmot et al. (2020) life expectancy by area deprivation decile (published figures, partly digitized); Bank of England QE series via ONS.
- Infection-to-death duration model from Pritchard et al. (2020) ISARIC report (24,421 fatal cases) with McAloon et al. (2020) incubation results.

## Methods
- Iterated life-table demography with a GAM (t-distributed errors) for the annual cycle of deaths; check that reference-period deaths are reproduced.
- Deconvolution of deaths to fatal incidence with penalised cubic splines, smoothing parameters by Laplace-approximate REML (generalised Fellner-Schall iteration); forward simulation check of fitted incidence against observed deaths.
- Re-implementation of the Flaxman et al. (2020) renewal model with log R as a cubic spline instead of a step function, and of Knock et al. (2020) with an adaptive spline contact modifier and simpler estimation.
- Analytical derivation of epidemic size under gamma heterogeneity in susceptibility or contact rates (after Novozhilov 2008).
- Difference-in-differences style comparison of life expectancy change by deprivation decile around the 2008 crisis.
- Correlation and scatter comparison of case counts against ONS prevalence and incidence.

## Assumptions (as stated or clearly required)
- Age-specific death rates stay as in the 2017-19 reference period (no mortality improvement) in the baseline excess-death calculation
- Migration contributes negligibly to over-50 population change
- Infection-to-death distribution is correct, stable over time and the same across ages
- Fatal incidence is smooth on the log scale; R conversion requires a simple SEIR structure that fails at low incidence
- Within the infectious stage the distribution of the susceptibility parameter among the infectious is proportional to that among those newly infected
- Economic deprivation changes after 2008 are partly caused by the crisis and response, and the same pathway would operate after the Covid response

## Evaluation design
- Self-consistency check of the life-table method: iterating from 2017 reproduces observed 2017-19 deaths.
- Agreement of deconvolution-based incidence with independent sampling-based incidence (REACT-2, ONS).
- Forward simulations of deaths from reconstructed incidence compared with observed deaths in each country.
- Re-fits of published models with relaxed restrictions on R as a robustness comparison.
- Qualitative out-of-sample comparison of model projections with outcomes (Sweden first wave, omicron December 2021).

## Key results (with numbers)
- Iterated life table reproduces 2017-19 deaths to within 50 deaths (0.0026%); excess deaths from the solid red curve are around 95 thousand, against 167,356 (ONS, March 2020 to end of 2022) and 144,446 (PHE England).
- 212,247 deaths with Covid on the certificate by end of 2022, but only some 17 thousand with only Covid recorded.
- Population ageing from 2017 to 2020 alone implies about 30 thousand extra expected deaths per year.
- Reply: allowing 18 days per year life expectancy improvement adds around 28000 excess deaths; starting accumulation at the 2020 minimum gives around 130 thousand.
- Avoidable life loss relative to least deprived decile: 3.2 years for women and 3.95 years for men; difference-in-differences after 2008 gives about 7-9 weeks per capita, or 9-12 million life years.
- ONS long Covid: 5% in confirmed cases versus 3.4% in matched controls, giving a 95% CI of (1.0, 2.2)% for the Covid-associated prevalence; Ballering et al.: 381/1782 cases versus 361/4130 controls, a 12.7% attributable rate with initial cohort 4,231.
- Cases versus ONS prevalence: r2 = 0.89 (England), r2 = 0.74 (Scotland); cases versus ONS incidence r2 = 0.87, with drifting calibration.
- Final epidemic size x = 1 - {1 + (lambda - 1) R0 x}^(-1/(lambda - 1)); lambda = 2.9 estimated for England and Scotland by Gomes et al., about 1.2 for age-only SAGE heterogeneity, 4.1 to 4.7 for US cities.
- Infection-to-death model log(d) ~ N(3.151, 0.469^2).
- Reconstructed fatal incidence peaks before lockdown in most of 10 countries; only for the first Belgian and second Italian lockdowns does the turn-around coincide with lockdown.
- Walker et al. predicted about 35,000 first wave deaths for Sweden under social distancing, versus fewer than 6,000 observed.
- Cost per life year saved over 10 times the NICE threshold of 30K pounds per life year, using 3 million life years saved and 10^12 pounds cost.

## Stated limitations
- Deconvolution is retrospective and requires correct infection-to-death distribution; early studies had small samples.
- R reconstructions assume a simple SEIR model and are not meaningful at low incidence.
- Economic-shock-to-life-loss pathway is uncertain and hard to model credibly.
- Baseline excess deaths ignore mortality improvement (conceded in reply); an error in the Marmot plot data noted by a discussant, said not to change conclusions.
- Only mortality, not morbidity, is considered (conceded in reply).

## Stated future work
- Pre-approved surveillance survey and cohort ready for the next pandemic, with batch-testing protocols
- Better measurement of heterogeneity in contact rates (POLYMOD had 7 participants over 75 and none over 80)
- Independent red-team advisory group; statistical validation of models for prediction

## Claims and support
- Risk to young and healthy from Covid and long Covid was presented in exaggerated form | argument | sections 2 and 2.1, citations of case-control studies
- Long Covid prevalence evidence is weak because of missing controls, nonrepresentative samples and differential participation or dropout | argument | section 2.1, arithmetic examples
- Excess deaths are overstated by conventional methods that ignore population ageing | application | iterated life table, figures 4 and 5
- Period life expectancy drop was misread as cohort life expectancy loss | argument | section 2.3
- Case counts are a poor proxy for prevalence or incidence, with drifting calibration | application | figures 6 and 7
- Ignoring individual variability in susceptibility or contact overstates epidemic size | proof | section 4.1 derivation
- Infections were already falling before full lockdowns in most countries studied | application | deconvolution, figures 10, 11, 13 and 14
- Flaxman and Knock model conclusions arise from restrictive step or piecewise R assumptions | simulation | replications in figure 14
- Economic shock after the Covid response risks life loss comparable to Covid itself | argument | section 2.2, Marmot data, difference-in-differences
- Lockdown timing evidence cannot be an artefact of smoothing | simulation | Wood (2021) checks, reply figures 16 and 17

## Reader notes
- [reader note] Excess deaths are given as point values with no interval; the life-table method conditions on ONS population and mortality inputs and the GAM seasonal multiplier, so its uncertainty is not propagated. A discussant's credible interval (Dodd et al.) is described as compatible with the authors' result, which says the data do not separate the methods as sharply as the text claims.
- [reader note] The baseline assumes no mortality improvement; the reply adds about 28000 deaths when improvement is allowed, which is itself a change of nearly a third relative to the 95 thousand headline. The choice of start date also moves the total. Sensitivity to both should be in the main analysis (TEST.sensitivity).
- [reader note] Ageing check in figure 5 multiplies population change by current death rates. This is a first-order decomposition (Oaxaca-Blinder style, composition versus rate) and is sound, but it treats death rates as fixed while the 5-year-average methods are argued to ignore ageing; a direct standardised-rate comparison would be a cleaner test.
- [reader note] Derived by reader: Ballering counts imply 381/1782 about 21.4% against 361/4130 about 8.7%, a difference of about 12.7 points, consistent with the printed 12.7%. The ONS interval (1.0, 2.2)% cannot be reproduced without the matched-control variance; the text does not give it.
- [reader note] Differential participation argument (15% versus 20% response) is correct qualitatively, but no bound is computed. Manski or Lee-type bounds, or a selection-model sensitivity analysis, would turn the claim into a quantitative statement about how much of the case-control gap participation alone can generate.
- [reader note] The r2 between cases and prevalence is invariant to affine rescaling and says nothing about time-varying ascertainment; the paper's point that a high correlation hides drifting calibration is correct, and shows why correlation is the wrong agreement measure (Bland-Altman style or calibration slope by period would be appropriate). No interval or test is reported for the drift.
- [reader note] Deconvolution is ill-posed: smooth incidence and a collapsed-at-lockdown incidence can both fit convolved deaths. The reply concedes this and cites Wood (2025) for a test; the main text does not report any formal test, only forward-simulation checks. Smoothing parameters chosen by REML give no guarantee on peak-time bias at sharp turns; coverage of peak-time intervals should be shown by simulation across doubling times.
- [reader note] Selection of 10 countries was by availability of daily death data by exact date of death, and lockdown dates and R curves are compared by eye; no pooled test of 'peak precedes lockdown' and no multiplicity control over countries and waves. The statement that full lockdowns were 'largely unnecessary' is a causal claim not identified by timing alone; the authors' own caveat that lockdown may have suppressed further infections is more accurate.
- [reader note] The infection-to-death distribution is taken from a hospitalised, wealthy-country sample and applied to all deaths; the reply admits older patients have longer delays, which would bias inferred peaks later. Peak timing inferred from deaths is therefore sensitive to an age-specific delay that the model does not carry, a measurement error in the convolution kernel (errors-in-variables) not covered by the intervals.
- [reader note] The heterogeneity result is a known one (Novozhilov 2008; Gomes et al. 2022; the final-size relation is the standard Kermack-McKendrick equation generalised). The proportionality assumption i(alpha,t) = alpha s(alpha,t) is approximate; the lambda values are estimated from the same aggregate data, so lambda and R0 are only weakly separately identified (acknowledged by discussants Whitehouse et al.).
- [reader note] The cost per life year calculation uses a one-sided upper bound on life years saved and a rough 10^12 pounds cost, with no uncertainty; the NICE threshold is a marginal health-system threshold and its transfer to a pandemic cost-benefit setting is contested in the discussion.
- [reader note] Section 2.2 difference in differences compares the top decile with others across two periods; parallel trends is not tested, and decile composition changes. Senn identified an error in the Marmot plot data, which the authors accept.
