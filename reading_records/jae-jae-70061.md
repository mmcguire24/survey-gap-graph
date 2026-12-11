---
paper_id: jae-jae-70061
doi: 10.1002/jae.70061
title: Triply Robust Panel Estimators
authors: ["Susan Athey", "Guido Imbens", "Zhaonan Qu", "Davide Viviano"]
journal: Journal of Applied Econometrics
date: 2026-09
source_url: https://arxiv.org/pdf/2508.21536
source_version: arXiv preprint, submitted version (v3, February 2026); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Appendix (proofs of Theorem 5.1 and Theorem A1, Theorem 8.1, Appendix Tables A1-A4) is not in the text file", "Figures 1-3 are only available as axis labels and captions", "Table 1 columns are run together by extraction; some cell assignments inferred from spacing", "Section 8 / appendix covariate extension not seen"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a panel estimator that combines learned unit weights, learned time weights and a low-rank regression adjustment estimate counterfactuals for treated unit-periods more accurately and more robustly than DID, SC, SDID and matrix completion, across realistic data configurations?

## Setup and estimand
Balanced N x T panel with binary treatment matrix W and potential outcomes Y_it(0), Y_it(1); no spillovers and no dynamic effects. Target is the average effect on the treated (ATT). Working model Y_it(0) = alpha_i + beta_t + L_it + eps_it. Each treated cell is imputed separately from a weighted nuclear-norm regression on control cells, with exponential-decay time weights and unit weights based on pre-period outcome distance. Theory is for one treated unit and period with fixed weights.

## Data
- Aggregated CPS state-by-year averages (female workers, March outgoing rotation groups, selected years in 1979-2019), N=50, T=40; outcomes log-wage, unemployment rate, hours; public
- Penn World Table log-GDP, N=111, T=48; public
- Germany reunification GDP (N=17, T=44), Basque GDP (N=18, T=43), California smoking packs per capita (N=39, T=31), Mariel boatlift log-wage (N=44, T=19); public
- All are used to calibrate a rank-4 factor model plus AR(2) Gaussian errors; the simulations are fully synthetic with zero treatment effect; 1000 replications

## Methods
- Estimator: minimize weighted squared error over control cells with unit and time fixed effects plus nuclear-norm penalty on L; weights exp(-lambda_time |t-s|) and exp(-lambda_unit * RMS pre-period distance)
- Tuning (lambda_time, lambda_unit, lambda_nn) by leave-one-out cross-validation on control cells, coordinate-wise grid search
- Multiple treated cells: separate fit per treated cell, then average; inference by a nonparametric bootstrap (Algorithm 3) that resamples control and treated units
- Theory: estimated counterfactual written as an augmented balancing form; Theorem 5.1 bounds the conditional bias by the product of unit imbalance, time imbalance and the spectral norm of the regression-adjustment bias matrix B
- Covariates added additively to L

## Assumptions (as stated or clearly required)
- No spillovers, no dynamic treatment effects
- Control potential outcomes follow a factor model with conditionally mean-zero idiosyncratic errors (Assumption 1)
- Regression adjustment has expectation Gamma(I+B)Lambda' given L, true for PCA, nuclear-norm and singular-value shrinkage under isotropic noise (Assumption 2)
- Weights treated as fixed (probability limits of estimated weights), valid when N0 >> N1 and T0 >> T1
- Bootstrap validity needs a growing number of treated units
- Simulation: outcomes are exactly rank 4 plus Gaussian AR(2) noise with a common covariance

## Evaluation design
Out-of-sample RMSE of the imputed counterfactual for treated cells in placebo designs (true effect zero), 1000 replications, 10 treated units and 10 treated periods unless noted. Treatment is drawn from a logistic model on fitted fixed effects and interactive component for CPS and PWT; random, SC-weight-based or the actual treated unit for the other four datasets. Variants vary design features (shutting down F, M, autocorrelation), sample sizes (N_co, T_pre, N_tr, T_tr) and estimator components (lambda set to 0 or infinity).

## Key results (with numbers)
- Table 1: TROP has the lowest RMSE in twenty out of twenty-one settings; in the remaining case SC is better and TROP is worse by 24%
- Text: DID can have RMSE 900% higher than TROP (Basque GDP, random assignment), SC 580%, MC 300%, SDID 90% (in another place 93%)
- Table 2, ten treated units and periods, CPS logwage: TROP 0.025, SDID 0.029, SC 0.037, DID 0.049, MC 0.032, DIFP 0.032
- Table 2, one treated unit and period: TROP is best in about half of the designs and is at most 25% worse in the others; e.g. Basque random TROP 0.039 vs SDID 0.033
- Table 3: without the interactive component M, DID matches TROP (CPS: TROP 0.015, DID 0.013); without the fixed-effect part F, SC is as good as or better than TROP (CPS: TROP 0.026, SC 0.022)
- Table 4: adding one factor to TWFE reduces out-of-sample RMSE by between 10 and 60% (23% for CPS logwage, 11% for CPS unemployment, 58% for Basque); the half-sample unit-FE test rejects for 76%, 58%, 91%, 88%, 100%, 79%, 66% of units
- Table 5: dropping the regression adjustment raises RMSE up to 85%, dropping time weights up to 91%, dropping unit weights at most 10%; time weights and regression adjustment together can raise RMSE up to five times (PWT 5.35)
- Table 6: more than 50% of cumulative weight falls on the last five periods in all applications
- Theorem 5.1: |E[tau_hat - tau | L]| <= ||Delta_u||_2 x ||Delta_t||_2 x ||B||_star; DID, SC, SDID biases given in equation (10)

## Stated limitations
- Theory is for single treated unit and period with fixed weights; arbitrary nonlinear regression adjustments left to future research
- Bootstrap requires many treated units
- Time weighting beyond exponential decay may improve results
- No dynamic treatment effects; distance metrics, AIPW integration and dynamic effects are future work
- Few treated periods and units make other estimators competitive

## Stated future work
- Alternative distance metrics (covariate-based Mahalanobis)
- Combining TROP with augmented inverse-propensity weighting or proxy variables
- Dynamic treatment effects
- Efficient estimation of effects under homogeneous effects
- Optimal time weights beyond exponential decline

## Claims and support
- TROP has lower RMSE than SDID, SC, DID, MC and DIFP in twenty out of twenty-one settings | simulation | Table 1
- Bias is the product of unit imbalance, time imbalance and regression-adjustment bias, so TROP is triply robust | proof | Theorem 5.1, Corollary 1 (appendix, not read)
- Interactive fixed effects are empirically important and cause DID bias | simulation / application | Tables 3-4, Figure 1
- Time weights and regression adjustment drive the gains, unit weights matter less | simulation | Tables 5-6
- Bootstrap gives valid inference with multiple treated units | none | Algorithm 3, asserted; no coverage results shown
- Researchers should use data-calibrated simulations to choose estimators | argument | Sections 3-4

## Reader notes
- [reader note] Table 1 is compressed by extraction. By my reading, the largest DID entry is 9.11 (Basque random), i.e. 811% above TROP if the table is normalized by the best RMSE, while the text says 900%. The text appears to mix ratio and percentage excess; the quoted SC 580% matches the entry 5.82 (Germany simulated), not the Basque case the introduction names for SC. MC 300% likewise matches a ratio of 3.02.
- [reader note] Section 4.2 gives baseline PWT RMSEs as 2.5% for TROP and 19.8% for DID, 'in percentages of the variance of the outcome'; Table 2 and Table 3 print 0.023 for TROP and 0.198 for DID, so TROP differs between text and table. Small differences also appear between Table 2 and Table 3 baselines for the same design (e.g. MC 0.045 vs 0.046, DID 0.049 vs 0.050).
- [reader note] Section 4.1 says the half-sample test rejects for more than 58% of units in each application, but Table 4 prints exactly 58% for CPS unemployment. The text also refers to 'Assumption 5' where Assumption 2 is meant, and says B enters through the nuclear norm while Theorem 5.1 uses the spectral norm.
- [reader note] The Table 4 test (unit effects estimated in first half differ from second half) rejects under any unit-specific trend or serial correlation, not only an interactive factor; no per-unit multiplicity control is described and its size under TWFE with AR(2) errors is not shown. Interpreting rejections as evidence for interactive effects is not established.
- [reader note] The simulation DGP is exactly rank 4 plus Gaussian AR(2) noise with common covariance, and the units and periods are calibrated to the real panel, so the factor-model component of TROP (and MC) is correctly specified by construction. The ranking is conditional on this; there is no design with misspecified rank, heavy tails, heteroskedastic units or non-zero treatment effects.
- [reader note] No Monte Carlo standard errors are given for the normalized RMSEs; with 1000 replications and the same panel realization per row, ranking differences of a few percent (e.g. SDID 1.02 vs TROP 1.00) are not distinguishable from noise. Hyperparameters are tuned by cross-validation on control cells, whose assignment differs from treated cells when treatment depends on loadings (extrapolation); the same CV is used for the placebo RMSE evaluation, so the evaluation is not pure out-of-sample for tuning.
- [reader note] Theorem 5.1 covers the augmented balancing form in equation (9) with fixed weights, not the weighted nuclear-norm regression of equation (2) with LOOCV-tuned lambda, and the proof is not in the text. Existing results (Arkhangelsky et al. 2021 SDID; Ben-Michael, Feller, Rothstein 2021 augmented SC; Imbens and Viviano 2023 on imbalance products) give the same two-way product structure, so the new element is the third factor, not the product form.
- [reader note] The bootstrap in Algorithm 3 resamples units with replacement; duplicated control units create ties in the unit-distance weights, and resampling is known to be inconsistent for matching-type estimators (Abadie and Imbens 2008). Arkhangelsky et al. 2021 recommend jackknife or placebo variance when treated units are few. With N1 = 1 the resampled treated sample is degenerate. No coverage evidence is reported.
- [reader note] Survey use: the CPS panel is state-by-year cell means of survey microdata, treated as exact in the simulation. Sampling error of cell means is heteroskedastic across states and correlated across years because of the CPS rotation design, which is not modeled.
