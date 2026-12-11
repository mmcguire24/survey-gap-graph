---
paper_id: obes-obes-70140
doi: 10.1111/obes.70140
title: Kalman Filter Learning, Bounded Rationality and Informational Consistency
authors: ["Szabolcs De\u00e1k", "Paul Levine", "Joseph Pearlman", "Bo Yang"]
journal: Oxford Bulletin of Economics and Statistics
date: 2026-10-21
source_url: https://openaccess.city.ac.uk/id/eprint/38774/
source_version: published version (open access, institutional repository copy, CC BY); formatting of the repository copy may differ from the publisher page
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Online Appendices A-J (model derivations, identification diagnostics in Appendix H, second-moment fit in Appendix I, extended-sample estimates in Appendix J) not in the text file", "Figures 1-5 are not readable in extracted text; only captions seen", "Equations extracted with garbled layout; read from context", "Table 5 read from a flattened text layout"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a New Keynesian model in which rational agents face imperfect information and learn by Kalman filtering fit US data as well as, or better than, a heterogeneous-expectations model with boundedly rational agents, once rational agents, boundedly rational agents and the econometrician all share the same information set?

## Setup and estimand
Linearised NK model with two household types and two firm types. Rational (RE) agents know the model; boundedly rational (BR) agents are anticipated-utility learners that forecast exogenous aggregates with adaptive expectations (a one-step forecast updated with a learning gain, held flat over the horizon), with a partial-credibility extension for the interest rate. Fractions n_h and n_f of rational households and firms are fixed within each model. RE agents get either perfect information (PI) or imperfect information (II), where they see only lagged output, lagged inflation and the current nominal rate and filter the unobserved shocks with a Kalman filter. Targets are structural parameters (price stickiness, learning gains, credibility, rational shares, policy-rule coefficients), model ranking by Bayes factor, and impulse responses.

## Data
US quarterly series from FRED and the Bureau of Labor Statistics: log growth of real GDP, GDP deflator inflation and the federal funds rate, seasonally adjusted, 1984:1 to 2008:2 (Great Moderation). Robustness sample 1984:1 to 2018:4 replaces the funds rate after 2009:1 with the Wu-Xia shadow rate; PCE inflation used as an alternative. Public data.

## Methods
Bayesian estimation in Dynare adapted for II; posterior mode and Hessian, then Metropolis-Hastings with two chains of 1 million draws; Sequential Monte Carlo as a cross-check; pre-estimation identification diagnostics; model comparison by Bayes factors from the modified harmonic-mean marginal likelihood, plus DIC; IRFs from estimated models and counterfactual IRFs with fixed shock persistence and volatility, and with structural parameters fixed at the RE(PI) posterior.

## Assumptions (as stated or clearly required)
- Linearised model; BR agents use point expectations (certainty equivalence) with flat forecasts over the horizon
- Fractions of RE and BR agents are exogenous and constant over the sample
- Informational consistency: RE(II), BR and the econometrician share one information set
- Eight shocks, three observables, with i.i.d. measurement errors on output and inflation
- Gaussian shocks; determinacy holds under both PI and II
- Some structural parameters are fixed at standard values and trends are taken from the data rather than estimated
- Stable low-volatility sample justifies low attention and simple heuristics

## Evaluation design
Likelihood race among five models (pure RE(PI), pure BR(AU), composite RE(PI)-BR(AU), pure RE(II), composite RE(II)-BR(AU)) using marginal likelihoods and posterior model probabilities; DIC check; extended sample; alternative inflation measure and simpler policy rules; counterfactual IRFs that equalise shock processes or fix structural parameters to separate learning effects from parameter differences.

## Key results (with numbers)
- Table 3 (RE agents with PI): LL 1656, 1666, 1672; log10 Bayes factors 0, 1.03, 1.21 for pure RE(PI), pure BR(AU), composite RE(PI)-BR(AU); posterior model probabilities 0.0000, 0.0034, 0.9966
- Table 4 (RE agents with II): LL 1692, 1666, 1708; log10 Bayes factors 1.56, 1.03, 1.72 for pure RE(II), pure BR(AU), composite RE(II)-BR(AU); posterior model probabilities 0.0000, 0.0000, 1.0000
- Text: BR explains about 85% of the improved fit under composite learning with PI and about 91% under II
- Text: pure RE(II) beats pure BR(AU) with log10 BF = 1.40, and the BF between the two non-RE models in the PI comparison is log10 BF = 0.75
- Table 5 marginal likelihoods: 1655.838984 (pure RE(PI)), 1666.473189 (pure BR), 1673.903923 (composite, n = 0.1), 1671.310091 (composite, n = 0.5), 1672.140275 (composite RE(PI)-BR(AU)), 1691.799452 (pure RE(II)), 1708.046087 (composite RE(II)-BR(AU))
- Estimated price contract length: 2.70 quarters (pure BR) and 3.45 (composite RE(PI)-BR(AU)) with 95% intervals (2.33,3.23) and (2.94,4.00); 4.35 for pure RE(PI), 6.25 for pure RE(II), 3.03 for composite RE(II)-BR(AU)
- Composite RE(II)-BR(AU): n_h = 0.95[0.92:0.97], n_f = 0.16[0.00:0.51], lambda_h = 0.04[0.01:0.07], lambda_f = 0.08[0.00:0.16]; composite RE(PI)-BR(AU): n_h = 0.45[0.42:0.50], n_f = 0.04[0.00:0.10]
- Interest-rate smoothing rho_r falls from 0.76[0.71:0.80] (pure RE(PI)) to 0.41[0.31:0.50] (composite RE(II)-BR(AU)); inflation coefficient theta_pi 2.14[1.83:2.43] in the latter
- Under II rational agents misread a technology shock as a mix of negative mark-up, monetary and government-spending shocks; the i.i.d. monetary shock is barely perceived
- Counterfactual IRFs with rho_A = rho_MS = 0.5 and unit shock s.d. still show amplified, more persistent responses under II and BR
- With structural parameters fixed at RE(PI) posterior estimates, the wedge between IRFs is attributed almost entirely to learning and expectation updating
- Rankings are reported unchanged on the extended sample (1984:1 to 2018:4), with SMC sampling, with DIC, with PCE inflation and with simpler Taylor rules

## Stated limitations
- Composite RE(II)-BR(AU) has the most parameters and can fit best; checked by DIC
- Linear Kalman filter cannot handle nonlinear (reinforcement) learning; some parameters are not identifiable under linear estimation
- Sample is a stable period, which may shift the economy to a low-rationality equilibrium
- Conventional policy rule assumed across a sample touching the zero lower bound

## Stated future work
- Embed the composite model in a richer NK model with fiscal-monetary interaction and financial sector
- Nonlinear estimation with reinforcement learning
- Optimal monetary policy robust across an estimated pool of RE(II) and RE-BR composites
- Combine macro data with survey expectations data

## Claims and support
- RE under II fits better than pure BR(AU) and pure RE(PI) | application | Tables 3-5
- Composite RE(II)-BR(AU) fits best, with estimated shares of RE and BR agents | application | Tables 4 and 5
- Kalman-filter learning generates endogenous persistence without habit or indexation | application and simulation | Figures 3-5, Section 6.3
- Rankings are robust to sample, sampler, criterion, inflation measure and rule | citation of appendix and application | Section 6, endnotes 22, 26, 30
- Results imply a stronger policy response to inflation | argument | Section 7
- Informational consistency matters for assessing behavioural heterogeneity | argument | Sections 4 and 5.3
- Parameters are identified in the general composite model | simulation (prior and posterior diagnostics) | Online Appendix H, not seen

## Reader notes
- [reader note] The log10 Bayes factors in Tables 3 and 4 do not match the marginal likelihoods in Table 5. The Table 5 gap between pure BR(AU) and pure RE(PI) is about 10.6 in log marginal likelihood (my own calculation), which would be about 4.6 on a log10 scale, against 1.03 printed. The posterior model probabilities in Table 3 (0.0034, 0.9966) are consistent with natural-log differences of the Table 5 values (own calculation), so the BF column looks mislabelled or computed differently.
- [reader note] Text values log10 BF = 0.75 (non-RE models, PI) and 1.40 (RE(II) vs BR) do not equal the differences of the Table 3 and 4 entries (1.21 minus 1.03, and 1.56 minus 1.03; own calculation). Reporting inconsistency.
- [reader note] Table 5 marginal likelihood for the composite with n = 0.1 (1673.903923) exceeds that for composite RE(PI)-BR(AU) with estimated shares (1672.140275). This sits oddly with the claim that the estimated shares fit best; under a uniform prior on n the marginal likelihood averages over n, so a fixed n can win, but the text should say so.
- [reader note] The modified harmonic-mean estimator of the marginal likelihood (Geweke 1999) is known to be unstable with heavy-tailed or high-dimensional posteriors (Neal 1994; Pajor 2017 recommends bridge or other estimators). Differences of 10 to 40 log units are driven by few draws and by prior width; no numerical standard error is given. DIC is only reported in a footnote and is not a replacement for marginal likelihood under diffuse priors.
- [reader note] 'BR explains about 85% (91%) of the improved fit' divides Bayes-factor exponents; this ratio has no standard meaning (log BF is additive across models only for nested comparisons), and the second case compares pure RE(II) with the composite, so it does not measure BR's contribution.
- [reader note] Eight shocks and three observables, two of them lagged, with RE(II) agents seeing only lagged output and inflation: the II solution can mimic persistent shock processes. Observational equivalence between 'II with different shock parameters' and 'BR with adaptive expectations' is not ruled out by local identification diagnostics at prior and posterior points (Iskrev 2010 tests rank locally, not globally).
- [reader note] The 95% interval for n_f is [0.00:0.51] in the preferred model while the text speaks of 'largely BR firms'; the data are weakly informative about n_f although the text says the data are very informative about the proportions.
- [reader note] Sample stops at 2008:2 yet the paper argues for policy implications; the extended-sample result is only cited from the appendix. Shares n_h and n_f are fixed over time while the paper itself attributes low rationality to the stable regime, an A.stationary-type assumption.
- [reader note] Survey link: Kalman filtering with i.i.d. measurement error on GDP and inflation mirrors state-space treatment of repeated surveys (Scott and Smith 1974; Binder and Dick 1989; Tam 1987; Pfeffermann 1991), where sampling errors are serially correlated through panel overlap. The paper's measurement error is not modelled this way, and data revisions are ignored (the published series are final-vintage FRED data).
