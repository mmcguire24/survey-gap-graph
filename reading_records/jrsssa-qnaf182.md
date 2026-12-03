---
paper_id: jrsssa-qnaf182
doi: 10.1093/jrsssa/qnaf182
title: New tools for network time series with an application to COVID-19 hospitalizations (Discussion Paper)
authors: ["Guy P. Nason", "Daniel Salnikov", "Mario Cortina-Borja"]
journal: JRSS Series A
date: 2026-01
source_url: https://arxiv.org/pdf/2312.00530
source_version: arXiv preprint v1 (submitted version, CC BY, dated December 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-7 (network maps, Corbit and Wagner plots, heat maps) are only axis labels in the text; plot content known only from the authors' descriptions", "Supplementary material (proof of Theorem 2, NACF derivation and properties, proof of bound (16), r-stage adjacency algorithms, R package, data file) not in the text file", "Supplementary Tables 4-5 and 6-15 are partly present; the table for the tenth experiment is cut off after the last rows", "Preprint version; published discussion-paper version may differ"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can autocorrelation-style diagnostics adapted to the generalised network autoregressive (GNAR) model choose the model order for a network time series faster than AIC or BIC, and can GNAR then give a parsimonious, interpretable and accurate forecasting model for daily COVID-19 mechanical-ventilation-bed admissions across NHS Trusts?

## Setup and estimand
A network time series is a d-dimensional series X_t on a fixed undirected graph with one nodal series per node. The global-alpha GNAR(p, [s_1,...,s_p]) model regresses each node on its own lags and on weighted averages of its r-stage neighbours (shortest-path distance r), with one alpha per lag and one beta per lag and stage, shared across nodes. Targets are the model order (p, s) and one- and two-step-ahead predictions of log(1+Y) of ventilation-bed admissions per trust. New objects: the network autocorrelation function nacf(h,r), the partial version pnacf(h,r), the Corbit plot (rings = r-stage, angle = lag), the Wagner plot (several time slices or covariate splits), and two node-relevance indices (globindex, local).

## Data
Daily counts of COVID-19 patients transferred to mechanical ventilation beds, 140 NHS Trusts in England (abstract also says England and Wales), T = 452 daily observations, April 2020 to July 2021, from the UK Government Coronavirus Dashboard. Public. Analysed on the log(1+Y) scale. Network built from as-the-crow-flies distances with a connection radius of 120km chosen by best one-neighbourhood MSE prediction. The paper also uses the simulated fiveNet network from the GNAR R package with 200 realisations for illustrations.

## Methods
- GNAR written as a VAR with autoregressive matrices constrained by the weights matrix W (Hadamard product with r-stage adjacency S_r); stacked OLS estimator which is the MLE under Gaussian errors
- NACF (Definition 3): lagged quadratic form with (W Hadamard S_r + I) divided by a variance term inflated by (1 + lambda), where lambda is the square root of the largest column sum of W Hadamard W
- PNACF (Definition 4): same statistic applied to residuals from a GNAR(h-1, r-1) fit with estimated parameters plugged in as if true
- Theorem 2: GNAR processes give an inverse-spectral-matrix hierarchy; nodes at network distance at least 2r*+1 are conditionally uncorrelated at all lags
- Section 4.2: GNAR as an l0-constrained sparse VAR with shrinkage; Proposition 1 links coefficient shrinkage to ridge regression
- Forecast comparison of GNAR(1,[1]) against VAR(1), sparse VAR(1), restricted VAR(1) and nodewise AR(1), plus order comparison on 452 days with held-out final observations

## Assumptions (as stated or clearly required)
- Network is static and known (distance-threshold graph)
- Nodal noise is IID with common variance (acknowledged; GLS offered as a relaxation)
- Stationarity via the sufficient condition of Theorem 1 (sum of absolute coefficients below 1)
- Same dynamics at every node (global alpha and beta shared across nodes)
- Log(1+count) is close enough to Gaussian for least squares
- Parameters estimated by OLS can be plugged in as truth when computing PNACF
- Stationarity over the sample, with only a descriptive Wagner plot to check it

## Evaluation design
- Simulated GNAR(2,[1,1]) and GNAR(2,[2,1]) series on fiveNet, 200 realisations each, one replication, to show NACF/PNACF cut-offs recover the true order
- COVID series: Corbit plots pick GNAR(1,[1]); compared with GNAR(1,[6]) and GNAR(6,[6,...,6]) by one- and two-step mean squared prediction error (MSPE), model fitted to the first 447 observations
- Comparison with four other multivariate models using one-step prediction repeated ten times for the last ten days t = 443,...,452
- Second-wave-only comparison with the last five realisations as test set
- Local-alpha variant as robustness check

## Key results (with numbers)
- Table 1 (MSPE one-step, two-step): GNAR(1,[1]) 2 parameters 5.09 and 8.81; GNAR(1,[6]) 7 parameters 5.06 and 8.8; GNAR(6,[6,...,6]) 42 parameters 5.24 and 9.88
- Table 2 one-step MSPE (sd) over ten predictions: GNAR(1,[1]) 7.4(2.98) with 2 parameters; Sparse VAR(1) 11.4(2.80) with 3089; restricted VAR(1) 10.6(2.48) with 3773; VAR(1) 12.3(3.18) with 19600; AR(1) 87.4(5.15) with 140
- Authors state the GNAR MSPE is about 35% smaller than sparse VAR(1) and almost 30% smaller than restricted VAR(1)
- Estimates alpha-hat about 0.95 and beta-hat 0.043, both significant at the 0.1% level
- Local-alpha GNAR with an extra 139 parameters improves predictive error by never more than 3%, often 1 or 2%
- Supplementary Table 4: GNAR(1,[1]) 7.414(2.977); local-alpha version GNAR(1,[1])* 7.313(2.900) with 141 parameters; sparse VAR(1) 11.307(2.768) with 2962
- Table 3 (second wave): GNAR(1,[1]) one-step 5.43 and two-step 12.74 with 2 parameters; GNAR(1,[6]) 5.46 and 12.73 with 7; GNAR(6,[6,...,6]) 5.87 and 12.99 with 42 (20 significant)
- Supplementary Table 5 (differenced series): sparse VAR(1) 7.686(2.940) beats GNAR(1,1) 7.847(2.908) and AR(1) 7.816(2.931)
- Top ten globindex trusts range from 1.000 to 0.952; the authors report two geographic clusters of influential trusts

## Stated limitations
- GNAR is useful only when the data are approximately described by the network structure; not a general multivariate method
- Equal nodal noise variance may not be sensible
- Network assumed static
- Trend removal and tests of stationarity not yet done
- Properties of NACF and PNACF need further analysis
- Code to be added to the CRAN GNAR package later

## Stated future work
- Trend removal and stationarity tests
- Further analysis of NACF and PNACF statistical properties and their relation to AIC and BIC
- Priors on the association function between nodes
- Generalisations connecting GNAR to generalised linear models

## Claims and support
- Corbit plots of NACF and PNACF identify GNAR order faster than AIC or BIC | application | simulations on fiveNet (Figures 2, 3) and COVID data (Figure 4); no timing or recovery-rate study
- NACF is bounded between minus one and one for all (h,r) via autocovariance bound lambda | proof | supplementary material, inequality (16)
- NACF reduces to ACF for one node | proof | Remark 1
- GNAR is a constrained VAR with stationarity condition | citation | Theorem 1, Knight et al. 2020
- r-stage hierarchy corresponds to inverse cross-spectrum hierarchy; nodes at distance 2r*+1 or more are conditionally uncorrelated | proof | Theorem 2, supplementary material
- GNAR coefficients are a selected and shrunk version of VAR coefficients, tied to ridge regression | argument | Section 4.2 and Proposition 1
- GNAR(1,[1]) beats VAR, sparse VAR, restricted VAR and AR on one-step prediction | application | Table 2, ten test days, supplementary Tables 4-15
- Ventilation admissions spread mostly through direct neighbours | application | alpha-hat and beta-hat, Table 1, Table 3
- Correlation is higher in second wave than first | application | Wagner plot, Figure 5 (visual only)
- Influential trusts form two geographic clusters, not in big urban centres | application | globindex, Figure 7
- Communities can protect themselves by isolation | argument | conditional uncorrelatedness, Section 5.5

## Reader notes
- [reader note] The NACF and PNACF are plotted without any null distribution or confidence band. Under white noise a classical ACF has Bartlett bands; no analogue is given, so deciding that a ring value has 'decayed' is visual. A permutation or parametric-bootstrap band is the obvious fix.
- [reader note] The claim that Corbit plots select order faster than AIC/BIC is supported only by the cost argument for p x s models and two single simulated series. No replicated simulation of order-recovery rate, and no comparison with BIC on the same data, is given. Also the 4^12 count compares against an exhaustive search nobody would run; a stepwise search is the proper rival.
- [reader note] Definition 3 and Remark 1 do not obviously agree for one node: with W = 0 the denominator contains (1 + lambda) times the sum of squares with lambda possibly 0, so equality holds only if lambda = 0. The proof that |nacf| <= 1 sits in the supplement and could not be checked. Whether sqrt of the largest column sum of W Hadamard W bounds the operator norm of W Hadamard S_r + I by 1+lambda is not obvious for non-symmetric W and needs a proof.
- [reader note] Table 2 (main text) and supplementary Table 4 disagree for sparse VAR(1): MSPE 11.4 versus 11.307 and mean parameters 3089 versus 2962; the supplement text also says on average 3061 coefficients. Table 1 gives 8.8 where other entries have two decimals. Supplementary Table 9 says X-hat 446 is predicted with the previous 455 observations (should be 445). Text says 'tables 6 thru 15' for local-alpha but Tables 6-14 are the ten day-by-day tables as shown; the ten-day experiment covers t = 443 to 452 yet Table 1 holds out from 447. These are reporting inconsistencies.
- [reader note] Reporting: significance 'at the 0.1% level' for alpha-hat and beta-hat in Section 5.2 but 'at the 1% level' in Section 5.3; standard errors are not reported and the OLS standard errors ignore cross-node dependence in the shared-parameter regression (n d pseudo-observations treated as independent). Treat the stated significance as inflated.
- [reader note] Prediction comparison rests on ten consecutive one-step errors for days 443 to 452, sharing almost all of the training set; they are strongly dependent and are not an independent replication. No Diebold-Mariano or other test is given for 7.4 versus 10.6. The final days sit in the decline after the second wave, so the result may not hold on the rising phase. In the differenced series (supplementary Table 5) sparse VAR(1) is better than GNAR, which contradicts the 'superlative' language and shows the advantage depends on handling the strong persistence.
- [reader note] Own derived check, not from the paper: alpha-hat plus beta-hat is about 0.993, so Theorem 1's sufficient stationarity condition is barely met (below 1) for a series that is visibly non-stationary across waves. A near-unit-root fit means the large AR(1) coefficient dominates, and forecasts are close to persistence forecasts. A random-walk benchmark is missing.
- [reader note] Log(1+count) with an absorption state of zeros in July to September 2020 gives a mixed distribution; Gaussian OLS and 'significant parameters' are doubtful. Count GNAR (Armillotta and Fokianos, 2021) or a zero-inflated alternative should be compared.
- [reader note] The 120km radius was tuned on prediction MSE of the one-stage model with the same data, so the network is chosen with the evaluation data in sight; the order comparison is partly circular. A geographic network misses patient transfers and shared catchments between trusts that are not near each other.
- [reader note] The influence index globindex uses column sums of W Hadamard S_r*, but with row-normalised weights its variation is mainly determined by node degree and edge position. Interpreting high globindex as epidemiological influence, and the policy remark about 'isolation', are not supported by causal analysis or uncertainty bounds; the stated clusters could be an artefact of the 120km graph geometry.
- [reader note] The Wagner plot comparison of three time slices has no sampling variability; the slices have very different lengths, and NACF is biased in short samples, so apparent differences between waves may be partly a length effect.
- [reader note] Proposition 1 shows an equivalence of form with ridge, but GNAR coefficients are tied (a single beta across neighbours), which is an equality constraint, not l2 shrinkage; the claim that the weights perform 'shrinkage' is an analogy and not a derivation. Standard post-selection results (Leeb and Poetscher) imply inference after choosing order from plots needs adjustment, and the abstract's claim of 'superior prediction' relative to existing techniques is made over only a few rivals.
