---
paper_id: jae-jae-70082
doi: 10.1002/jae.70082
title: The Transmission of Macroprudential Policy in the Tails: Evidence From a Narrative Approach
authors: ["\u00c1lvaro Fern\u00e1ndez-Gallardo", "Simon Lloyd", "Ed Manuel"]
journal: Journal of Applied Econometrics
date: 2026-11
source_url: https://researchonline.lse.ac.uk/id/eprint/140592/1/Macropru_GDPDistribution_CleanVersion.pdf
source_version: author accepted manuscript (LSE Research Online, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (impulse-response plots, Figures 1-10) are not in the text; only captions seen", "appendices A-F (index weights, case studies, potential-outcomes formalisation, robustness tables, house-price tables) are referenced but not in the text file", "some table symbols are extracted as odd characters"]
read_date: 2026-12-11
record_version: 1
---

## Research question
What are the causal effects of macroprudential policy on the whole distribution of future GDP growth in advanced European economies, and through which channels (credit quantity, credit composition, house prices) do they operate?

## Setup and estimand
Panel quantile local projections of h-period-ahead annual average GDP growth on a narrative macroprudential policy index and controls, with country- and quantile-specific fixed effects. Estimand: beta_h(tau), the causal effect of a 1-unit tightening on the tau-th conditional quantile at horizon h. Identification: policy actions with countercyclical design or motivation are dropped, plus selection on observables given controls (credit growth, house-price growth, CPI growth, own lags of the dependent variable, US VIX, contemporaneous and first lags).

## Data
Macroprudential Policy Evaluation Database (MaPPED, Budnik and Kleibl 2018): around 480 policy actions, 12 advanced European economies, 1990Q1 to 2017Q4, quarterly, public. Country-level GDP, credit, house prices, CPI, VIX, GDP forecasts; bank CDS spreads and equity prices (daily and quarterly) for pre-trend and event-study checks. Predictability regression has 1,230 observations. Access: public or commercial series; replication access not stated in text.

## Methods
Quantile local projections (Jorda 2005) with panel fixed effects following Kato, Galvao and Montes-Rojas (2012); block bootstrap of Kapetanios (2008) with 8 blocks and 1000 replications; one-step quantile regression with reaction-function controls instead of a two-step residual shock (Lloyd and Manuel 2024); skew-t fit to quantiles at tau = 0.1, 0.25, 0.5, 0.75, 0.9 for Figure 1; credit-boom indicator (above country-specific 90th percentile of 2-year credit growth) interacted with credit growth; ARIMA-counterfactual event study around CRD-IV on 26 June 2013; Romer-Romer style narrative case studies of the largest shocks.

## Assumptions (as stated or clearly required)
- Conditional on controls, the narrative index is exogenous to other drivers of the GDP-growth distribution (selection on observables)
- Excluding MaPPED countercyclical actions removes systematic reaction to the cycle
- Index is correctly coded in direction and weights (tightening positive, ambiguous zero, weights by action type)
- Linear quantile effect of the index; effects pooled across 12 countries
- Fixed-effects quantile estimator valid because T is much larger than N
- Block bootstrap with 8 time blocks gives valid inference under serial dependence and overlapping horizons
- Partial anticipation does not invalidate the causal reading

## Evaluation design
Application to historical panel data. Validation by predictability test (F-test on lagged conditions), pre-trend local projections for bank credit, total credit, CDS and equity prices, a single-episode event study, narrative case studies of the largest shocks, subsample using biggest shocks, lender- vs borrower-based split, and robustness checks listed in the text (forecast control, implementation-lag subsample, alternative controls, discrete index, pre-2007 sample, alternative fixed-effect estimator).

## Key results (with numbers)
- Panel A of Table 2 (all shocks), tau = 0.1: 0.02 at h = 4, 0.15 at h = 8, 0.25** at h = 12 (se 0.13), 0.32** at h = 16 (se 0.14)
- Panel A, tau = 0.5: 0.03, 0.05, 0.02, 0.06, none significant; tau = 0.9: -0.00, -0.05, -0.07, -0.14** at h = 16 (se 0.09)
- OLS (Panel B): 0.02, 0.02, 0.03, 0.06, none significant
- Biggest shocks (Panel C), tau = 0.1: 0.22** at h = 8, 0.36*** at h = 12, 0.36*** at h = 16; tau = 0.9 at h = 16: -0.16**; OLS (Panel D) 0.12** at h = 8 and 0.16** at h = 12
- Credit growth (Table 3, tau = 0.9): -0.41 at h = 4, -0.89** at h = 8, -1.58** at h = 12, -2.01*** at h = 16 (se 0.78); tau = 0.1 at h = 16: -0.14; OLS at h = 16: -0.87
- Business credit at tau = 0.9 (Table 4): -2.06*** at h = 16; household credit at tau = 0.9: -1.16 at h = 16 (not significant at 10%)
- Predictability test (Table 1): F-test that all coefficients are zero has p-value 0.1736; 8Q average credit growth coefficient -0.026* (0.016); 1,230 observations
- House-price quantile responses: small and negative, not significant at any horizon or quantile
- Figure 1: a +2 tightening (index range -2 to 6) shifts the 4-year-ahead GDP distribution by raising the left tail and lowering the right tail, centre unchanged

## Stated limitations
- Event study covers one episode (CRD-IV, 26 June 2013) and CDS coverage is limited across countries
- Borrower-based measures are rare in the index, so estimates are imprecise
- Anticipated and unanticipated changes may have different effects
- Controlling for the full policymaker information set is infeasible
- Quarterly data cannot detect a robust equity or CDS response

## Stated future work
None stated explicitly.

## Claims and support
- Tighter policy raises the left tail and lowers the right tail of future GDP growth with a near-zero centre effect | simulation / application | Figure 5, Table 2
- Narrative series is exogenous and surprise-driven | argument / application | Table 1 predictability test, pre-trend plots, CRD-IV event study, case studies
- Two-step residual-shock quantile regression is biased, so the one-step estimator is needed | proof / citation | Appendix D and Lloyd and Manuel (2024), not in the text file
- Policy works through credit-at-risk: it lowers the right tail of credit growth, and credit booms drive GDP tails | application | Tables 3, Figures 7 and 8
- Policy is equally effective on household and business credit booms | application | Figure 9, Table 4
- House prices are not a main channel | application | Figure 10
- Results are robust to forecasts, lags, controls, index coding, subsample, estimator | application | Appendix E, not in the text file

## Reader notes
- [reader note] Table 1 cannot establish exogeneity: an F-test with p-value 0.1736 is a failure to reject, with unknown power, and one coefficient (credit growth) is individually significant at 10%. A power calculation or equivalence test against a plausible reaction-function strength is needed.
- [reader note] Inference uses 12 countries with 8 time blocks and overlapping horizons up to 16 quarters; bootstrap validity with so few blocks and cross-country dependence is not shown, and the star levels (including a p < 0.32 marker) lean on it. Coverage should be checked by simulation.
- [reader note] Many hypotheses (3 quantiles by 4 horizons by several outcomes and sub-indices) are read without familywise or false-discovery control; the headline left-tail result rests on a few cells at 5% and the h = 4 cells are near zero. Holm or Benjamini-Hochberg adjustment from the published standard errors is possible.
- [reader note] The 'credit-at-risk channel' is two association steps (policy on credit tail, credit on GDP tail). This is not a mediation analysis; it needs sequential ignorability for credit given policy, which the paper does not state. The boom interaction is mostly not significant at long horizons (footnote 22).
- [reader note] Text and abstract speak of 'unanticipated' shocks, while footnote 11 allows partial anticipation, and the event study is a single episode. The wording is stronger than the evidence.
- [reader note] Dropping countercyclical actions relies on MaPPED classification, which may be misclassified; the remaining actions can still respond to the cycle (e.g., risk weights). Sensitivity to the misclassification rate is untested.
- [reader note] The index is a weighted count of actions with weights from another paper, so a 'unit' tightening is not a constant-size policy; linearity of the quantile effect across -2 to 6 is assumed. Skew-t fitting to five quantiles in Figure 1 avoids quantile crossing only by construction.
- [reader note] Table 2 notes a 1-unit tightening while Figure 1 uses +2; fine, but the text states larger effects in the left tail than the right without a formal test of equality of the two tail coefficients.
- [reader note] Panel quantile fixed effects with N = 12 and pooled slopes: heterogeneity across countries is dealt with only in an appendix check.
