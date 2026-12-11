---
paper_id: ectj-utag034
doi: 10.1093/ectj/utag034
title: Estimation of latent group structures in time-varying panel data models
authors: ["Paul Haimerl", "Stephan Smeekes", "Ines Wilms"]
journal: The Econometrics Journal
date: 2026-10-24 (online)
source_url: https://arxiv.org/pdf/2503.23165
source_version: arXiv preprint (submitted version v2, November 2025, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-4, A.1 and F.1 are not in the text (only axis residue)", "long appendix proofs (Theorems 3.2-3.6, Lemmas B.1-B.7, roughly lines 1850-5630) were only skimmed by headings and the start of the Theorem 3.1 proof, not checked line by line", "the secondary exposition of the extensions in Appendix D is conjectural and was read but not verified", "garbled equation extraction (for example the knot-number heuristic in Section 4.2)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a single convex penalized sieve problem jointly recover an unknown latent group structure among panel units and the smooth, group-specific time-varying slope functions, with oracle properties, and does it beat the time-varying C-Lasso?

## Setup and estimand
Panel y_it = fixed effect + beta_i(t/T)'x_it + error, i = 1..N, t = 1..T. The slope function of unit i equals one of K0 unknown group functions alpha_k(t/T), smooth (theta-times differentiable); K0 and memberships are unknown. Targets: group memberships, K0, and the group-specific coefficient functions. Individual functions are approximated by cubic-type B-splines with M basis functions and control points pi_i; group structure is time-invariant (Remark 2.2).

## Data
Simulation: three DGPs (trending, trending with one exogenous regressor, dynamic AR with time-varying coefficient), N in {50, 100}, T in {50, 100}, K0 = 3 groups with proportions 0.3, 0.3 and 0.4, 300 replications, standard normal fixed effects and errors; synthetic. Application: annual production-based CO2 emissions (Global Carbon Project, national fossil carbon emissions v2024, public) and GDP (World Bank NY.GDP.MKTP.CD, public), 1960 to 2023, 92 countries, unbalanced (series of 29 to 64 years); CO2 in million tonnes, GDP in billion 2024 U.S. dollars. Seven outlier economies were dropped by the authors.

## Methods
FUSE-TIME: within-transform out the fixed effects, minimize squared residuals plus a pairwise adaptive group fused-Lasso penalty on all N(N-1)/2 differences of control-point vectors, with adaptive weights built from an unpenalized initial estimate (kappa = 2). Solved by ADMM. Post-Lasso variant re-estimates by least squares within each estimated group. Tuning parameter lambda chosen by a BIC-type criterion with rho_NT = c log(NT)/sqrt(NT), c = 0.04. HAC-type variance estimator is suggested but not proved. Benchmark: time-varying C-Lasso of Su, Wang and Jin (2019) and an infeasible oracle with known groups.

## Assumptions (as stated or clearly required)
- Strong mixing with geometric decay, moment bounds (q >= 6) and eigenvalue bounds on regressors
- Weak cross-sectional dependence of errors (summable cross-covariances)
- Group functions smooth of order theta, M grows slower than sqrt(T), minimum group separation shrinks slower than the estimation rate
- Group sizes do not all vanish relative to N
- For the limit distribution of the penalized estimator the penalty must vanish asymptotically (Assumption 3), and N T M^(-2 theta) goes to zero
- Group structure is constant over time (otherwise excess groups appear)
- Underfitted models have strictly larger MSE (Assumption 5) for the information criterion
- Asymptotics are conditional on the true grouping, not uniform

## Evaluation design
Monte Carlo with 300 replications for three DGPs and four (N,T) combinations, with variants having AR(1) errors with coefficient 0.3 and 30% of observations randomly discarded; metrics are frequency of K-hat = K0, frequency of exact group recovery, average ARI, average K-hat, and RMSE of coefficient functions for PSE, post-Lasso, C-Lasso and oracle. Speed benchmark on 100 replications. Empirical illustration on CO2 intensity of GDP with a grid search over d, M* and lambda by IC.

## Key results (with numbers)
- Theorem 3.1: pointwise rate O_p(M T^(-1/2) + M^(-theta+1/2)); mean-square rate O_p(M^2 T^(-1) + M^(-2 theta+1)).
- Clustering consistency (Theorem 3.3, Corollary 3.4): K-hat = K0 and the true grouping recovered with probability going to one.
- Oracle efficiency of both PSE and post-Lasso (Theorem 3.5); the Nickell-type term is O_p(sqrt(N_k/T)) for dynamic models.
- Table 1, DGP 1: frequency K-hat = K0 equals 1.000 in every (N,T); exact grouping 0.960 at N=50, T=50 and 0.943 at N=100, T=50.
- Table 1, DGP 2: frequency K-hat = K0 of 0.937 (N=50, T=50) and 1.000 (T=100); exact grouping 0.623 and 0.487 at T=50, and 0.983 and 0.977 at T=100.
- Table 1, DGP 3 (dynamic): frequency K-hat = K0 of 0.713 and 0.750 at T=50, 0.937 and 0.993 at T=100; exact grouping 0.120 and 0.047 at T=50; ARI between 0.829 and 0.983 versus 0.485 to 0.542 for C-Lasso. C-Lasso never gets K right in DGP 3 (0.000).
- Table 2: post-Lasso RMSE for DGP 1 is 0.160, 0.146, 0.146, 0.139 against oracle 0.159, 0.146, 0.146, 0.139; PSE is clearly worse (0.274 at N=50, T=50) and C-Lasso much worse.
- Speed: median 15.240s for FUSE-TIME against 141.435s for the C-Lasso, which converged in only 0.060 of paths.
- Serially correlated errors: frequency K-hat = K0 falls to 0.140 (DGP 2, N=50, T=50) and 0.073 (N=100, T=50).
- Application: grid d = 2, M* = 4, lambda = 0.72 gives five groups of 18, 28, 24, 8 and 14 countries; panel mean CO2 intensity 1.381.

## Stated limitations
- Limit distributions hold conditional on the true grouping, not uniformly (post-selection problem; Leeb and Poetscher)
- No inference or confidence sets for the group structure, and no poolability tests
- Consistency of the HAC variance estimator is not proven
- Group membership is time-invariant; coefficient-specific or time-varying groups only conjectured in Appendix D
- Performance falls markedly with serial correlation in errors, small T, dynamic panels
- Free-knot splines not covered
- Splinter groups require an ad hoc 5% size floor

## Stated future work
- Inference methods for latent-group panels, confidence sets for groupings, tests of poolability and constancy
- Rigorous theory for the variance estimator
- Free-knot spline extension and formal theory for coefficient-specific groups

## Claims and support
- Convex single-step estimator recovers K0 and groups consistently | proof | Theorems 3.3, Corollary 3.4
- PSE and post-Lasso are oracle efficient with identical limit distribution | proof | Theorem 3.5
- BIC-type criterion selects true K0 | proof | Theorem 3.6
- FUSE-TIME outperforms time-varying C-Lasso in grouping and RMSE | simulation | Tables 1-2, 300 replications, one DGP family from Su et al. (2019)
- Post-Lasso beats PSE in finite samples | simulation | Table 2
- FUSE-TIME is about nine times faster | application | Table E.6, 100 replications, one cell (N=50, T=50)
- Five groups with distinct CO2 intensity trends | application | Section 5, Figure 3, Table F.2
- Robust to missing data | simulation | Appendix E.2 (performance declines in small samples)

## Reader notes
[reader note] Table 2, DGP 2, second coefficient at N=100, T=100: the C-Lasso post-Lasso RMSE is 0.075, which is below both the FUSE-TIME value 0.121 and the infeasible oracle 0.085, contradicting the text that C-Lasso returns considerably poorer RMSE and that no estimator should beat the oracle. This looks like a typo or a column slip.
[reader note] Theorem 3.6 text says the IC is not maximized by under- or overfitted models, while the criterion is minimized; wording slip. The constant c_lambda is also used both in Assumption 2(iii) and for the IC (0.04), which is confusing.
[reader note] The tuning constant 0.04 was chosen after preliminary experiments on the same DGP family used for evaluation, and lambda grids differ by DGP and scenario (Table E.1); this is tuning to the simulation design, and the sensitivity of the group count to c is only described as small in large samples.
[reader note] Oracle statements are pointwise and conditional on the true grouping; with finite separation, intervals based on Theorem 3.5 are expected to undercover (Leeb and Poetscher 2005, 2008). No coverage simulation is given although the variance estimator and limit law are presented as usable.
[reader note] Clustering accuracy in Table 1 does not improve with N, as the authors admit, because each unit's control points are estimated from only T observations; the stated oracle property needs both N and T large, with the grouping error depending on T alone. A rate for the exact-recovery probability depending on N (union bound over N(N-1)/2 pairs) would show when N hurts.
[reader note] The simulation tables give no Monte Carlo standard errors; with 300 replications a frequency near 0.5 has standard error of about 0.03, so some differences in Table 1 are within noise. No multiplicity issue in testing, but cells are not independent.
[reader note] The empirical grouping is described as economically meaningful, yet Group 1 contains Angola, Chile, Italy, Sweden and Uruguay, which does not fit the description of Eastern Europe and Asia. No uncertainty on group membership is shown; seven countries were excluded after inspecting their trajectories, and the 5% group-size floor was imposed in the application, so the five-group result partly rests on researcher choices. d, M* and lambda were all chosen by the same IC over a grid (180 combinations for d and M* alone), a selection step ignored in the interpretation.
[reader note] Assumption 1(ii) with fixed effects and the unbalanced panel extension (T_min goes to infinity) is only argued by reference to Su et al. (2019). The within transformation with smooth coefficient and trend x_it = 1 in the application (time-varying intercept after demeaning) is identified only up to the group-level constant; fine for trends but worth stating.
[reader note] Known result: pairwise fusion estimators with adaptive weights give the oracle property but not uniform validity (Potscher and Schneider 2009 for adaptive Lasso distributions), so the PSE and post-Lasso equivalence holds pointwise only.
