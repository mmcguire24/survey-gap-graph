---
paper_id: jrsssa-qnae091
doi: 10.1093/jrsssa/qnae091
title: Administrative border effects in COVID-19 related mortality
authors: ["Paolo Berta", "Massimiliano Bratti", "Carlo V. Fiorio", "Enrico Pisoni", "Stefano Verzillo"]
journal: JRSS Series A
date: 2025-10
source_url: https://air.unimi.it/bitstream/2434/1099728/2/Berta_et_al_2024_JRSSA.pdf
source_version: submitted version (institutional repository, other open-access licence); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (event-study, placebo, mediation plots) are only axis debris in the text; their point estimates were not seen", "Appendices A-C (health system background, controls, robustness commentary) only partly legible; Tables C1 and D4 details limited", "online Appendix tables not seen", "the text file carries the journal-format header although the repository file is labelled as submitted version"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Did Lombardy's regional administration (health system plus first-wave pandemic management) cause higher excess mortality in 2020 than neighbouring regions, once virus spread and local characteristics are held comparable by looking only at municipalities near the regional border?

## Setup and estimand
Municipality-level age-specific all-cause mortality rates, first semester. Treatment is being on the Lombardy side of the regional border; running variable is geodesic distance to the border (positive in Lombardy). Estimand is the difference between the post-2019 and pre-2020 border discontinuities in mortality (difference-in-discontinuities, DiD-GRDD), estimated separately for four comparison regions (Piedmont, Emilia Romagna, Veneto, Trentino Alto Adige, only the province of Trento) and four age groups (0-50, 51-70, 71-80, 81+).

## Data
ISTAT daily death counts by age and sex for 7,901 Italian municipalities, residence based, 2011-2023, built by integrating the national population register, municipal registers and the tax register; first semester of 2017-2019 (pre) and 2020 (post) used. Control variables from public sources (Appendix B), 2011 Census commuting flows, GSMA mobile mobility index for 2020 only, Lombardy-tariff hospital reimbursement 2016 from Berta et al. (2022). Public / aggregate (municipality level). Cause of death is not available at municipality level.

## Methods
Parametric local linear DiD-GRDD (equation 5): outcome on post, Lombardy, their interaction, linear distance terms interacted with Lombardy and post, controls; bandwidths 10, 15, 20, 25 km; standard errors clustered by municipality, with Conley spatial HAC as a check. Event-study version (equation 6, 2019 omitted) for parallel trends; spatial placebo with a fake border moved inside Lombardy; balance test on a mortality linear predictor (Carrell et al. 2018); models without controls and with municipality fixed effects; gravity models of commuting flows with predicted flows added (bootstrapped intervals); GRDD on a mobility index; a simplified model with interactions of nursing-home and hospital-bed variables as an exploratory mediation analysis.

## Assumptions (as stated or clearly required)
- Assumption 1: potential outcomes are continuous in distance at the border, before and after 2019
- Assumption 2: the effect of the regional administration would have stayed constant over time without COVID-19 (parallel trend in the discontinuity)
- No manipulation of the running variable: no sorting or cross-border care seeking in the first wave
- Virus spread is similar on both sides of the border
- Excess all-cause mortality measures COVID-19 deaths adequately; administrative death records are free of material measurement error
- Local linear specification adequate at 10-25 km; municipalities are the units with only one running variable (distance)

## Evaluation design
Application to ISTAT data with four regional pairs, four bandwidths, four age groups, compared with plain DiD on all municipalities; falsification by event study and fake border; covariate balance, specification and mobility robustness; descriptive mediation by adding interactions.

## Key results (with numbers)
- First-semester 81+ mortality in 2020 was 45.4%, 3.8%, 5.5%, 15.6% and 15.2% higher than the 2017-2019 average in Lombardy, Veneto, Piedmont, Emilia Romagna and Trentino Alto Adige respectively; unconditional DiD contrasts over all municipalities are 2.47, 2.34, 1.74 and 1.84 (Table 1), shrinking to 1.62, 0.58, 1.52 and 0.83 in the 25 km sample
- Text reports Lombardy premia for 81+ of 1.13-1.48 pp (Piedmont), 1.46-1.86 pp (Veneto) and 1.07-1.74 pp (Emilia Romagna), nil for Trentino Alto Adige, summarised as between 1 and 1.9 pp; plain DiD gives 1.84-2.99
- Table D1 (81+) DiD-GRDD: Piedmont 1.488** (se 0.739) at 10 km and 1.018* (0.582) at 25 km; Veneto 1.290** (0.536) at 10 km and 1.128** (0.532) at 25 km; Emilia Romagna 1.630** (0.650) at 10 km and 1.437*** (0.550) at 25 km; Trentino Alto Adige -1.576 (1.593) at 10 km
- For 71-80, DiD-GRDD is mostly insignificant (e.g. Emilia Romagna 0.438* at 10 km, 0.190 at 25 km), while plain DiD is 0.461*** to 0.972***
- Municipalities in the DiD-GRDD samples (81+, 10 to 25 km): Piedmont 347 to 705, Veneto 109 to 236, Emilia Romagna 211 to 437, Trentino Alto Adige 78 to 194
- Table D2 (25 km): Piedmont 81+ coefficient 0.684 with clustered SE 0.507 and Conley SE 0.577; Veneto 1.355 with 0.527 and 0.538; Emilia Romagna 1.179 with 0.613 and 0.567
- Fake-border placebo shows no significant differences; 2017 and 2018 event-study coefficients are near zero for all but Trentino Alto Adige, where 2019 looks peculiar
- Mobility GRDD coefficients are 0.000 to 0.001 (index units); nursing-home interactions reduce the Emilia Romagna 81+ premium by about 1 pp but estimates are not statistically different from baseline

## Stated limitations
- Only all-cause mortality, no cause of death; excess mortality is a proxy for COVID-19 deaths
- Cannot separate legacy of past regional health policy from pandemic management
- No hospital-level or nursing-home-level data for all five regions, so the mediation analysis is exploratory and imprecise
- Cannot test sorting across the border by health-system quality beyond indirect evidence on 2016 hospital expenditure
- Trentino Alto Adige is a special-statute region; its results are to be taken with caution (2019 anomaly, possible parallel trend violation)
- Only first semester analysed because the four-colour regime from November 2020 complicates comparisons

## Stated future work
- Hospital-level and nursing-home-level data to study mechanisms
- Longer periods once comparable restrictions allow

## Claims and support
Lombardy had 1 to 1.9 pp higher first-wave excess mortality for ages 81+ than Piedmont, Veneto and Emilia Romagna | application | Section 4, Table D1, Figure 4
No differential excess mortality in younger ages, and only for Emilia Romagna in 71-80 | application | Section 4, Figures 5, D3, D4
Plain DiD overstates the premium because of heavily hit Lombard municipalities | application | Section 4, Figures 1 and D2
Parallel trends and continuity hold except for Trentino Alto Adige | simulation / application (event study, fake border) | Section 5, Figures 6 and 7
Results not driven by commuting, controls or municipality fixed effects | application | Section 5.3, Appendix C
Differential mobility reduction is not the cause | application | Section 6, Table D4
Nursing-home management is a possible mediator, but only against Emilia Romagna | application (exploratory) | Section 6, Figure 8
DiD-GRDD identifies a causal effect of the regional administration | argument | Section 2, Assumptions 1 and 2

## Reader notes
[reader note] The ranges quoted in the text for the 81+ premia (Piedmont 1.13-1.48, Veneto 1.46-1.86, Emilia Romagna 1.07-1.74) do not match Table D1 (Piedmont 1.018 to 1.695, Veneto 1.121 to 1.515, Emilia Romagna 1.437 to 1.849); the text's summary range of 1.07-1.86 pp for DiD-GRDD also differs. A reporting inconsistency; Figure 4 may show a different specification.
[reader note] Text states the 71-80 DiD-GRDD for Emilia Romagna is significant at 10% with a range of 0.5-0.6 pp, yet Table D1 shows 0.438* only at 10 km and 0.190 at 25 km. Text also gives plain DiD for 71-80 as 0.46-0.96 whereas the table shows up to 0.972.
[reader note] Table D2 (25 km, 81+) gives Veneto 1.355 and Emilia Romagna 1.179, whereas Table D1 at 25 km gives 1.128 and 1.437; the Piedmont 0.684 versus 1.018 also differs. The note says these are baseline estimates, so the two tables are inconsistent or use different specifications. Table D2 is also described as 'remarkably similar' although Piedmont and Trentino SE ratios change by about 14% to 26%.
[reader note] Inference: clustering on municipality only addresses serial correlation; with 3 pre years and a single post year, and treatment varying at the region level (one treated cluster, one control cluster per pair), the effective number of treated clusters is one. Conley HAC and municipal clustering do not fix this; inference as in Conley and Taber (2011) or randomization/placebo inference over alternative borders would be needed. The fake-border placebo is a step in that direction but is reported only graphically, without a distribution of placebo effects.
[reader note] Multiplicity: 4 regions x 4 bandwidths x 4 age groups, read through p-values near 5% and 10% in the 81+ group; no multiplicity control. Bandwidth is fixed on a grid, not chosen by an MSE-optimal rule (Calonico, Cattaneo, Titiunik 2014), and one running variable (distance) ignores two-dimensional geography (Keele and Titiunik 2015).
[reader note] Mortality rates are municipality-level ratios, and small municipalities have very noisy rates for the 81+ group; the regression appears unweighted by population. Weighting and a count (Poisson) model would change both estimand and variance.
[reader note] The design needs the post-period difference in discontinuities to be the effect of the administration only; but pre-COVID health-system quality, nursing-home exposure, and the red-zone and hospital policies are all bundled, so the causal label (Equation 4 text) is stronger than the mediation evidence supports. The mediation analysis (interaction with endogenous mediators, no sequential ignorability argument) is not a mediation analysis in the Imai-Keele-Yamamoto sense and is explicitly exploratory.
[reader note] Equation 4 is written as pre minus post, which gives the opposite sign of the reported premium; the text interprets alpha3 as the post minus pre contrast.
[reader note] The DiD-GRDD sample comparison in Table 1 shows 25 km Lombardy pre and post means differ by region pair (e.g. 5.89 versus 6.05 pre), which is expected, but the large shrinkage of DiD from the full sample to the border sample suggests Lombardy's contrast is driven by the interior hotspots, consistent with a spillover or virus-spread confound that border proximity only partially removes: virus spread across the border is not necessarily continuous, since the Bergamo-Brescia outbreak is itself a few tens of km from the Veneto and Emilia borders.
[reader note] Known result: Gelman and Imbens (2019) argue for low-order polynomials, which the authors follow; local linear with a triangular kernel and robust bias-corrected CIs would be the standard comparison. Difference-in-discontinuities needs the discontinuity to be time-invariant, which Grembi et al. (2016) state as the key assumption; the event study checks only three pre-years.
