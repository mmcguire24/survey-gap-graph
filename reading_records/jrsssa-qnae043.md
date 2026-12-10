---
paper_id: jrsssa-qnae043
doi: 10.1093/jrsssa/qnae043
title: Re-weighting the randomized controlled trial for generalization: finite-sample error and variable selection
authors: ["B\u00e9n\u00e9dicte Colnet", "Julie Josse", "Gael P. Varoquaux", "Erwan Scornet"]
journal: JRSS A
date: 2025-04
source_url: https://arxiv.org/pdf/2208.07614
source_version: arXiv preprint v5 (13 March 2024, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (boxplots and variance curves) not visible, only captions and axis text", "long algebraic appendix proofs (A.2 to A.4, D) skimmed by structure, not verified line by line; only the proofs of Theorem 1 and Corollary 5 were checked", "equations partly garbled by extraction (fractions, hats); read from context", "R notebooks and Github code not accessed"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How do bias, variance and quadratic risk of inverse-propensity-of-sampling-weighted (IPSW) trial estimators depend on the sizes of the trial and the target sample, on whether weights and the treatment probability are oracle or estimated, and on which extra categorical covariates enter the adjustment set?

## Setup and estimand
A Bernoulli RCT of n units (categorical covariates X, treatment probability pi) and an independent covariate-only sample of m units from the target population. Estimand: target population ATE tau = E_T[Y(1) - Y(0)]. Identification by internal validity, transportability (CATE equal in trial and target) and support inclusion. Estimators: completely oracle IPSW, semi-oracle (p_T known), estimated IPSW (both probabilities estimated by cell frequencies), and versions that estimate pi per stratum (post-stratification flavour).

## Data
Toy simulation: trial n = 150, target m = 1000, binary mutation X (30% vs 75% prevalence in target vs trial). Semi-synthetic: CRASH-3 trial covariates (12, 737 individuals) and Traumabase TBI cohort (8,289 kept, 8, 058 after overlap restriction), six covariates categorised; outcome simulated; time-to-treatment in Traumabase is itself generated from a beta law. Trial data public-ish via publication; Traumabase restricted; simulation code stated to be on Github.

## Methods
Exact finite-sample algebra and bounds on bias, variance and risk for each IPSW variant with categorical X (law of total variance, empty-cell bias term (1 - min p_R)^n), limiting variances in regimes m/n -> lambda, comparison with Horvitz-Thomson, difference-in-means and post-stratification, variance inflation/deflation formulas for added covariates, Monte Carlo illustration.

## Assumptions (as stated or clearly required)
- Categorical adjustment covariates only
- Bernoulli trial design with constant treatment probability (or pi(x) known)
- Trial and target samples iid and independent; no nested design
- SUTVA, randomization, positivity of treatment
- Transportability: tau_R(x) = tau_T(x) for all x
- Support inclusion p_R(x) > 0 on the target support
- Added covariate set V independent of X for Corollaries 4 and 5
- Absolute-difference effect measure

## Evaluation design
Toy DGP with 1,000 repetitions (n = 150, m = 1,000) and 6, 000 repetitions for the regime plots; semi-synthetic simulation from CRASH-3 and Traumabase covariates with 1,000 repetitions (n = 500, m = 10 000 and n = 3 000, m = 10 000), outcome model with heteroscedastic Gaussian noise along time-to-treatment.

## Key results (with numbers)
- Completely oracle IPSW unbiased with variance V_o / n (Theorem 1)
- Semi-oracle bias bounded by (1 - min_x p_R(x))^n E_T|tau(X)| (Proposition 1); the estimated IPSW has the same bias bound (Proposition 2)
- V_so = V_o - Var_R[(p_T/p_R) tau(X)], so the semi-oracle has smaller limiting variance than the oracle (Corollary 1)
- For the estimated IPSW, lim min(n,m) Var = min(1, lambda) (Var[tau(X)]/lambda + V_so) with lambda = lim m/n (Corollary 2); with lambda = 10 the limit of n Var is Var[tau(X)]/10 + V_so; if lambda = 0, m Var tends to Var[tau(X)]
- Estimating pi per stratum gives limiting variance with V_DM,inf(x) <= V_HT(x), hence smaller than with oracle pi (Corollary 3)
- Adding an independent shifted non-modifier V multiplies the limiting variance by sum_v p_T(v)^2 / p_R(v) (Corollary 4)
- Adding an independent non-shifted effect modifier lowers the limiting variance (Corollary 5)
- Semi-synthetic overlap step: 586 modalities in target, 192 present in trial; target sample reduced from 8,289 to 8, 058
- In the simulation the IPSW variance can be as small as the trial-only variance because noise is heteroscedastic

## Stated limitations
- Only categorical covariates; binning continuous covariates causes within-stratum residual confounding and, if too fine, variance inflation and violated support inclusion
- Finite-sample behaviour degrades when n/2^d is small (d binary covariates)
- Adding many covariates endangers overlap and gives finite-sample bias
- Absolute-difference effect measure only; effect modification is measure-specific

## Stated future work
- Extension to mixed continuous and categorical covariates (smoother IPSW, density ratio estimation)
- Quantifying the trade-off between identification bias from coarse bins and variance or finite-sample bias from many bins

## Claims and support
Oracle IPSW unbiased with variance V_o / n | proof | Theorem 1, Appendix A.1
Semi-oracle and estimated IPSW bias decays exponentially in n | proof | Propositions 1, 2
Limiting variance depends on m/n regime | proof, simulation | Corollary 2, Figures 3c and 7
Estimating pi per stratum lowers variance | proof, simulation | Corollary 3, Figure 8
Adding shifted non-modifiers inflates variance by a closed-form factor | proof, simulation | Corollary 4, Figures 4a and 9
Adding non-shifted modifiers lowers variance | proof, simulation | Corollary 5, Figure 9
Re-weighted trial need not be noisier than the trial estimate | simulation, argument | Section 5.2.2
Advice to use few covariates chosen by clinicians | argument | Section 6
Bound on estimated-pi IPSW tighter than known-pi bound for n large | proof sketch | Lemma 3 with O(n^-1/4) remainder, Section 4.2

## Reader notes
[reader note] Corollary 5 as printed has E_R[(p_T/p_R) Var[tau(X,V)|X]] but the proof in Appendix B.2 yields sum_x p_T(x)^2/p_R(x) Var[tau(x,V)], i.e. the ratio should be squared; typo in the statement.
[reader note] Corollary 4 refers to V 'shifted (Definition 11)' but Definition 11 is the not-a-modifier condition and Definition 12 is the not-shifted condition; the proof of Corollary 5 also uses Definition 12 for the pT(v)=pR(v) step.
[reader note] No variance estimator, confidence interval or coverage result is given; only risk bounds. Practitioners need plug-in estimates of V_so and Var[tau(X)] and an assessment of coverage with empty or sparse cells.
[reader note] Bounds on bias and variance carry a factor 2 and a pseudo-constant (n + 1), so they are loose; the claim that the estimated-pi bound is tighter relies on Lemma 3 with an O(n^-1/4) remainder and only holds 'for n large enough' without a stated threshold.
[reader note] The selection of covariate sets is argued assuming knowledge of which covariates are shifted and which are effect modifiers; the paper offers no data-driven selection procedure or error control for misclassifying a covariate, and results on extended sets need V independent of X, which is rarely true in clinical covariates (GCS and blood pressure are correlated).
[reader note] The semi-synthetic design is partly invented: time-to-treatment in Traumabase is generated from a beta law shifted toward early treatment, and the outcome model is synthetic, so the shift in the key effect modifier is by construction. Restricting the target to cells present in the trial (192 of 586 modalities) changes the target population and is not reflected in the estimand.
[reader note] Conditional-on-nonempty-cell estimators and post-stratification literature (Miratrix, Sekhon and Yu 2013) give the same finite-sample bias treatment; the oracle-versus-estimated-weight variance reduction is the known Hirano, Imbens and Ridder (2003) result applied to cell frequencies, so novelty lies in the two-sample finite-sample bookkeeping.
[reader note] Transportability here conditions on X only; the paper does not address sensitivity to unmeasured shifted modifiers beyond citing other work. Also treating sample frequencies as iid draws ignores complex survey design in a real target cohort (weights, clustering), so the m-dependent term would change.
