---
paper_id: ectj-utag030
doi: 10.1093/ectj/utag030
title: What do we get from two-way fixed effects regressions? Implications from numerical equivalence
authors: ["Shoya Ishimaru"]
journal: The Econometrics Journal
date: 2026-09
source_url: https://arxiv.org/pdf/2103.12374
source_version: arXiv preprint v11 (submitted version, dated 21 Jul 2026); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1 to 5 are plots with only axis labels in the text (no plotted values)", "Table 1 layout is partly garbled (lead and lag columns merged in the extracted text)", "proofs of Theorems B1 to B4, C1, C2 and Appendix D (connection to Goodman-Bacon 2021) skimmed by heading only, not checked", "Appendix equations partly garbled by extraction"]
read_date: 2026-12-11
record_version: 1
---

## Research question
What does a two-way fixed effects (TWFE) regression numerically compute, and what must hold for it to have a causal reading, when treatment is nonbinary and nonstaggered and time-varying covariates are present?

## Setup and estimand
- Balanced panel of units i=1..N and periods t=1..T with outcome Y_it, scalar treatment D_it, time-varying covariates W_it and time-invariant covariates C_i; TWFE equation with unit effects, period effects and period-specific coefficients on C_i.
- Large-N, fixed-T, iid across units; static potential outcomes Y_it(d) (no dynamics in the main text).
- Estimand: the population TWFE coefficient on D_it, interpreted as a weighted average of per-unit effects tau_it relative to a baseline level d0, and the k-period first-difference (FD) coefficients that build it.

## Data
- Application: state-year panel for 50 US states and DC, 1979 to 2019 (access level: public).
- Outcomes: log employment rate of teens aged 16-19 from the Current Population Survey (aggregated to state-year; follows Manning 2021) and net job creation rate from Business Dynamics Statistics for four sectors (public).
- Treatment: log of annual average state minimum wage from Vaghul and Zipperer (2019) (public); covariates: census region indicators, and in an appendix log per-capita income and log teen population.

## Methods
- Theorem 1: TWFE least squares equals pooled least squares over all k-period differences (k=1..T-1), by a U-statistics identity.
- Theorem 2: TWFE coefficient on D equals a weighted average of the k-period FD coefficients plus an adjustment term from covariate-coefficient differences; weights come from the unexplained variation of k-period treatment changes.
- Assumption CT-k (common trends at horizon k, conditional on concurrent covariate changes) and Assumption CT (all k at once); Theorems 3 and 4 give weighted-average-of-effects readings for TWFE and for k-period FD.
- Diagnostic regressions (9) and (10): outcome change over lag or lead window on nonconcurrent treatment change, controlling concurrent change, with Wald test of zero lead and lag coefficients.
- Appendix: dynamic effects under constant effects (B.2), no-baseline case with common trends at every level (B.3), unbalanced panels with observation indicators B_it (C).

## Assumptions (as stated or clearly required)
- Static potential outcomes (Assumption PO); no dynamic effects in main text.
- Common trends at every horizon k=1..T-1 for TWFE, only at own horizon for FD, at one baseline level d0.
- Variation in treatment changes given covariates (Assumption V).
- Linearity and time homogeneity of E[change in D | change in W, C] (Assumption LH).
- Constant effects (Assumption CE) needed for the pure reading of the diagnostics.
- Large-N fixed-T iid sampling of units; for unbalanced panels, exogenous observation pattern B_i or B_i included in C_i.

## Evaluation design
No simulation. Algebraic proofs in the appendix and one empirical illustration: FD coefficients for gaps k=1..40 plotted against the TWFE coefficient and the Theorem 2 weights, plus lead/lag diagnostic regressions for even k up to 10 with lead/lag length k/2, state-clustered standard errors.

## Key results (with numbers)
- Teen employment: TWFE coefficient is -0.266, the one-year FD coefficient is -0.001, FD coefficients grow in magnitude with the gap; the weighted average of all 40 FD coefficients reproduces -0.266.
- Net job creation rate: TWFE coefficient is -2.65, one-year FD is -5.74, and some long-run FD coefficients have different signs.
- The hypothesis that all FD coefficients are identical is rejected at a significance level of 0.01%.
- Diagnostics, teen employment: Wald p-values 0.019 (k=2), 0.288 (k=4), 0.936 (k=6), 0.048 (k=8), 0.002 (k=10); for k=2 future change coefficient 0.101 and past change -0.128.
- Diagnostics, net job creation: p-values 0.280 (k=2), 0.004 (k=4), 0.017 (k=6), 0.037 (k=8), 0.005 (k=10); future-change coefficients 1.88, 4.24, 2.99, 2.79, 4.18.
- With time-varying covariates added: TWFE -0.282 versus weighted FD average -0.286 for teen employment; TWFE -2.80 versus -2.90 for job creation.
- Weights on states correlate with years above the federal minimum at 0.798; 24 states get negative weights.

## Stated limitations
- Diagnostics are not direct tests of common trends: Conditions I and II are sufficient not necessary, and zero lead/lag coefficients do not establish exogeneity of concurrent changes.
- Pure interpretation of diagnostics requires constant effects; heterogeneity or dynamic effects can also make the coefficients nonzero.
- Static potential outcomes; dynamics handled only under constant effects, where FD and TWFE coefficients still lack a clean horizon reading.
- Linearity and time homogeneity (LH) cannot be relaxed within TWFE.
- Paper diagnoses rather than proposes a robust estimator for general treatment paths.

## Stated future work
Extend heterogeneity-robust causal inference to general treatment paths and time-varying covariates.

## Claims and support
- TWFE equals pooled FD least squares | proof | Theorem 1, Appendix A
- TWFE coefficient is a weighted average of FD coefficients with an adjustment for covariates | proof | Theorem 2, Appendix A
- TWFE needs common trends at all horizons, FD only at its own | proof | Theorems 3 and 4
- Diagnostics flag common trends violations horizon by horizon | argument | Section 3.2, sufficient conditions, with application in Table 1
- In the minimum wage panel, common trends is credible only at short horizons | application | Table 1, Figure 1
- FD coefficients differ across horizons, so efficiency justification of TWFE fails there | application | Figure 1, test rejecting equality at 0.01%

## Reader notes
- [reader note] The diagnostics are two-sided Wald tests applied separately to five horizons and two outcomes with no multiplicity control; the k=8 teen employment p-value is 0.048, so the conclusion that common trends is credible only at short horizons is fragile.
- [reader note] With 51 clusters and T=41, cluster-robust Wald tests of two coefficients may over-reject; no wild bootstrap or small-G correction is reported (Cameron, Gelbach and Miller 2008).
- [reader note] The test that all 40 FD coefficients are equal is not described: FD coefficients at different k share observations, so their joint covariance must come from the cluster sandwich; the paper does not say how.
- [reader note] The outcome is a CPS state-year survey estimate with its own sampling error and unequal state sample sizes; the regressions are unweighted and ignore design variance. The Theorem 2 weights depend only on X, so they are not precision weights.
- [reader note] The diagnostics identify a violation or heterogeneity or dynamics; the paper argues this is informative either way, but cannot say which, so 'credible only at short horizons' is stronger than the evidence.
- [reader note] Appendix C itself notes that in unbalanced panels the TWFE coefficient is not a convex combination of FD coefficients (separability restrictions bind), so the headline decomposition holds exactly only for balanced panels or the modified objective.
- [reader note] Theorem 1 is the within-transformation identity (Han and Lee 2017, 2022 use it); novelty is interpretive. Connection to Goodman-Bacon 2021 is stated in Appendix D (not checked).
- [reader note] Survey use: the framework applies to repeated panel surveys and survey-based area panels; no survey weights, rotation or attrition are analysed beyond the observation indicator B_it in Appendix C.
