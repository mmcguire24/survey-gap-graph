---
paper_id: rest-rest-a-01523
doi: 10.1162/rest_a_01523
title: Reservation Wages and the Wage Flexibility Puzzle
authors: ["Felix Koenig", "Alan Manning", "Barbara Petrongolo"]
journal: Review of Economics and Statistics
date: 2026-11
source_url: https://ora.ox.ac.uk/objects/uuid:f4860bbc-3371-4b03-b0eb-f46ae9d38dfd/files/r02870z03z
source_version: publisher-typeset Just Accepted manuscript (dated August 2024) from the Oxford institutional repository; final published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Tables 1-3, Table A1-A3 and Figure 1 and Figure D1 are not in the text file; coefficients are known only from prose", "Appendices A-E (proofs of Propositions 1-3, calibration of the replacement ratio, simulation, identification of past-wage elasticity) are not included", "Equations extracted with some garbling (Proposition 3 formulas read with care)", "Standard-error clustering and weighting choices are not stated in the main text"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Are wages and reservation wages equally cyclical over the business cycle, and can job search models that fix the wage flexibility puzzle also explain the observed cyclicality of reservation wages?

## Setup and estimand
Estimands are elasticities of log wages and log reservation wages with respect to the unemployment rate (wage-curve and reservation-wage-curve regressions with individual and region fixed effects, national unemployment, quadratic trend). Model side: a Calvo-style search model with Nash bargaining where the worker's utility depends on a reference point mixing the lagged wage and the steady-state wage; model elasticities are linear projections of log variables on log unemployment, derived in closed form.

## Data
- BHPS (UK), 1991-2009, longitudinal; unemployed respondents report lowest weekly take-home pay they would accept and expected hours, from which an hourly net reservation wage is built; access not stated in the text
- SOEP (West Germany), 1984-2010; monthly reservation wage asked since 1987, no expected hours, so the monthly amount is the dependent variable with a full-time/part-time search control; access not stated in the text
- UK Quarterly Labour Force Survey (1991-2009) for unemployment and separation rates; OECD Social Policy Database for benefits; ONS and Bundesbank monthly unemployment series for persistence

## Methods
- Panel regressions of log wage and log reservation wage on log unemployment with individual and region fixed effects, controls and quadratic trend; variants with lagged unemployment, regional unemployment, new-job interaction and job fixed effects
- Continuous-time search model with reference-dependent utility, staggered renegotiation (rate phi), probability alpha of negotiating versus paying an old wage, Nash bargaining
- Closed-form elasticities (Proposition 3) for the no-reference-dependence case; ten-equation system for the general case, evaluated numerically at calibrated parameters; comparison with simulated productivity-shock model
- Instrumented estimate of the elasticity of reservation wages to the past wage (Appendix E)

## Assumptions (as stated or clearly required)
- Reported reservation wages carry meaningful information about search (supported by sign of correlation with search duration and re-employment wages)
- Linear projection of log variables on log unemployment captures cyclicality; the closed form is agnostic about the source of shocks
- Homogeneous workers and jobs in steady state; constant hiring cost mu; constant sensitivity chi(t) treated as exogenous
- Persistence parameters for wages and reservation wages are taken from simulated data, not estimated
- National unemployment is the cyclical indicator in the baseline

## Evaluation design
Empirical elasticities are estimated in BHPS and SOEP and compared across wage and reservation wage equations. The model is judged by whether predicted elasticities fall within a tolerance band around the UK point estimates over a grid of alpha, alpha_rho and alpha_l, and by agreement of closed forms with simulations. Unemployment volatility and the elasticity of unemployment to productivity are used as out-of-target checks.

## Key results (with numbers)
- UK wage elasticity to unemployment is -0.169; UK reservation wage elasticity is -0.146 (current unemployment) and -0.112 (lagged unemployment); the difference between the two has a p-value of 0.55
- Germany: wage and reservation wage elasticities are close to zero with current unemployment and fall to -0.065 and -0.082 respectively with lagged unemployment; not significantly different
- Introduction reports about -0.17 (UK wages) and about -0.15 (UK reservation wages)
- Wages in new jobs are about 50% more cyclical than in continuing jobs in the UK, but the gap shrinks and is imprecise with job fixed effects (jobs observed on average 2.6 waves)
- Without reference dependence, reservation wages are predicted to be more cyclical than newly-negotiated wages for all parameter values
- Calibration: u = 0.067, s = 0.010, lambda = 0.139 (UK); u = 0.078, s = 0.012, lambda = 0.142 (Germany); worker bargaining power 0.05; monthly interest rate 0.003; phi = 0.083; eta = 0.69 (UK) and 0.75 (Germany); xi_u = 0.0036, xi_w = 0.0074, xi_rho = -0.0253
- Targets counted as matched if predicted wage elasticity is within 0.04 of -0.169 and reservation wage elasticity within 0.04 of -0.146; parameter combinations matching both give gamma between 0.04 and 0.38
- Closed-form versus simulated elasticities correlate at 0.999 (canonical) and 0.993 (reference dependence)
- Unemployment-to-productivity volatility ratio: 6.7 canonical, 8.8 with reference dependence, 12.8 in HP-filtered UK data; elasticity of unemployment to productivity is -6.3 canonical, -8.1 with reference dependence, -7.8 in the data
- Instrumented elasticity of reservation wage to past wage is about 0.15, giving gamma = 0.12

## Stated limitations
- Reservation wage data are likely noisy
- With job fixed effects there is limited power to identify within-job cyclicality
- German estimates are imprecise and only borderline significant
- Persistence of wages and reservation wages cannot be estimated from long series and is taken from simulations
- Identification of reference dependence faces unobservables, wealth effects and mechanical links through benefits indexed to past wages
- Match to unemployment volatility is imperfect

## Stated future work
Not stated beyond the conclusion; additional sources of wage rigidity are said to become less relevant once reference dependence is included.

## Claims and support
- Wages and reservation wages are similarly and moderately cyclical in the UK and Germany | application | Section 2, Tables 1-2 (not seen)
- Canonical and rigid-wage models predict reservation wages more cyclical than wages | proof | Proposition 3, equation 15 (proof in appendix, not seen)
- Reference dependence is necessary to match both elasticities | simulation | Figure 1 grid (not seen)
- Reference dependence closes part of the unemployment volatility gap | simulation | Section 5.2
- Closed forms replicate simulated models | simulation | Appendix D.7, Figure D1
- Implied reference-dependence parameter is empirically plausible | application | Appendix E instrumented elasticity 0.15

## Reader notes
- [reader note] Equality of wage and reservation wage cyclicality is supported by a non-rejection (p-value 0.55) between estimates from different samples (employed versus unemployed respondents); non-rejection is not evidence of equality without a power or equivalence argument, and the covariance between the two estimates is not discussed.
- [reader note] The regressor is national unemployment, so identifying variation is roughly 19 (UK) or 27 (Germany) annual time points; if standard errors cluster at individual level they ignore common time shocks (Moulton 1990; Bertrand, Duflo and Mullainathan 2004). The text does not say how errors are clustered.
- [reader note] Reservation wages exist only for unemployed respondents and the unemployed pool changes composition with the cycle; individual fixed effects need repeated unemployment spells. Selection and item nonresponse are not addressed beyond the sign checks in Appendix B.
- [reader note] The UK reservation wage is a ratio of two reported quantities (weekly take-home pay over expected hours) while the German one is monthly with no hours; the two series are not measured alike, so cross-country comparison mixes economics with instrument design.
- [reader note] The matching criterion (within 0.04) is described as almost the standard error, so the matched set is roughly a one-standard-error region of each estimate, not a joint confidence set; the claim that reference dependence is necessary should be checked against a joint region that accounts for correlation of the two estimates.
- [reader note] Persistence parameters xi_w and xi_rho come from simulating the very model being tested, so match to targets is partly circular; sensitivity to those values is not reported in the text.
- [reader note] Text inconsistency: the introduction gives a German reservation wage elasticity as smaller and borderline significant, while Section 2.2 says the elasticity to current unemployment is positive but very imprecise; the borderline result seems to refer to lagged unemployment. Also text refers to 'Appendix ??' for Proposition 1.
- [reader note] Survey relevance: the method is a labour-economics calibration; the transferable parts are the measurement and selection issues of attitudinal items (stated reservation wages) in panel surveys, handled in the questions below.
