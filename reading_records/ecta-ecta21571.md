---
paper_id: ecta-ecta21571
doi: 10.3982/ecta21571
title: Causal Inference for Spatial Treatments
authors: ["Michael Pollmann"]
journal: Econometrica
date: 2026 (online)
source_url: https://arxiv.org/pdf/2011.00373
source_version: arXiv preprint v3 (submitted version, April 2026); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Online Appendix (OA1-OA7: Conley variance comparison, CNN details, sample construction, identifying-assumption checks) not in text file", "Figures 1-7 are only visible through captions and axis ticks", "Appendix proofs A.2-A.5 skimmed for structure, not verified line by line; garbled equations in the extraction", "Reference list removed"]
read_date: 2026-12-11
record_version: 1
---

## Research question
What ideal experiment underlies the study of effects of treatments located in space on nearby units, and how can design-based estimation and inference be done for it, including with observational data where counterfactual treatment locations must be found?

## Setup and estimand
Individuals have fixed locations; treatment is a set S of locations drawn from a set of candidate locations with probabilities pi_s. Potential outcomes Y_i(S). Estimand: tau(d), the design-expected average effect on the treated at distance about d (Eq. 1), and a marginal version tau_marginal(d) (Eq. 2) that averages over background exposure. Randomness comes only from treatment assignment; outcomes and locations are fixed.

## Data
Application: SafeGraph weekly visitor counts to businesses in the San Francisco Bay Area, week starting April 13, 2020, with business latitude, longitude and NAICS code. 167 real and 162 counterfactual grocery store locations; 1,894 and 1,612 restaurant instances within 0.2 miles, from 752 unique restaurants with a median of 8 visits. Restaurants kept only if at least 7 visits in each of the first four weeks of 2020. Access: proprietary data available to academic researchers; replication code is public.

## Methods
IPW estimator comparing individuals near realized vs unrealized candidate locations with weights (1-pi)/pi on unrealized ones (Eq. 3); design-based variance with conservative estimator (drop three unobservable terms); nearest-location variant (Theorem 2); observational extension with three inference perspectives (latent experiment with cross-fitted double ML, hypothetical experiment, conditional inference); CNN with shift, rotation and mirror augmentation and a GAN-like objective to find counterfactual locations, then matching on the activation score and logistic estimation of treatment probabilities; post-LASSO nuisance estimation.

## Assumptions (as stated or clearly required)
- Assumption 1: independent assignment across candidate locations, probability bounded away from 1
- Assumption 2: additively separable effects (needed for tau(d) rather than only marginal ATT)
- Assumption 3: no effect (3a) or negligible effect (3b) beyond distance d0; d0 set to 0.075 miles in the application
- Assumption 4: only the nearest realized location matters (alternative identification)
- Assumption 5: treatment probabilities depend only on observable neighborhood characteristics (unconfoundedness analogue)
- Assumption 6: nuisance estimators converge at o_p(|S|^-1/4)
- Assumption 7: many approximate clusters (for LASSO result)
- Assumption 8: bounded outcomes and weights, minimum spacing of units and locations, asymptotic negligibility
- Distance measure and weights known and not depending on assignment

## Evaluation design
Theory: finite-population unbiasedness, variance formula and asymptotic normality along a sequence of growing finite populations. Application: grocery stores as treatment, restaurants as outcome units, balance checks using 10,000 draws from the assignment distribution, IPW vs double ML estimates, and comparison with an inner-ring vs outer-ring estimator for several outer-ring distances. No Monte Carlo study of the variance estimator in the main text.

## Key results (with numbers)
- Theorem 1: tilde tau is unbiased for the ATT under Assumptions 1 and 2 and for the marginal ATT under Assumption 1; variance given in closed form under Assumptions 1 and 3(a); asymptotic normality under 3(b)
- Theorem 3: with cross-fitting and rate o_p(|S|^-1/4) for nuisances, the double ML estimator has the same asymptotic distribution; Theorem 5: LASSO attains the usual rate under many approximate clusters
- Table 1, IPW, IHS units, bin 0.000-0.025 mi: 0.97 (0.45); then 0.46 (0.44), 0.31 (0.32), 0.13 (0.26), 0.21 (0.26), 0.07 (0.25), 0.08 (0.25), 0.01 (0.28)
- Table 1, IPW, level: 14.92 (6.33) in the closest bin, then -0.42 (8.86), 3.78 (4.18), 1.53 (3.91), 2.52 (3.00), 0.43 (3.68), 2.93 (4.70), -7.79 (6.49)
- Table 1, DML, IHS: 1.07 (0.44), 0.49 (0.43), 0.10 (0.36), 0.01 (0.27), -0.02 (0.25), -0.03 (0.27), -0.17 (0.30), -0.09 (0.32); level: 16.16 (7.40) in the closest bin
- Percent increase in closest bin: 166 (IPW, IHS) and 158 (IPW, level), 193 and 171 for DML
- Inner vs outer ring estimates vary noticeably with the outer-ring distance, e.g. 0.2-0.225 vs 0.225-0.25 miles (Figure 7)
- Paper reports restaurants within a couple of minutes walk had about twice as many visitors as at counterfactual locations

## Stated limitations
- Independent assignment may be implausible if grocery stores cluster; covariance of locations could be imposed if known
- Assumption 3 (no effect beyond d0) is not proven by near-zero point estimates; only average marginal effects are suggested to be zero
- Asymptotics approximate finite sample behavior best when treatment locations are many and spread out
- Omitting spatially correlated characteristics from Assumption 5 can bias and give wrong standard errors
- Unobservable variance terms make the estimator conservative, more so with more candidate locations

## Stated future work
- Use of other covariates plottable on a map (house prices, education) in the CNN
- Combined use with inner vs outer ring difference-in-differences when panel data are available

## Claims and support
- IPW estimator is unbiased for the ATT under independent assignment and additive separability | proof | Theorem 1(ii)
- Closed-form design-based variance with a conservative estimator | proof | Theorem 1(iv), Appendix A.1
- Asymptotic normality allowing small effects at long distances | proof | Theorem 1(v)
- Double ML estimator ignores first-step noise in the design-based setting | proof | Theorem 3
- LASSO achieves the usual rate in the design-based framework | proof | Theorem 5
- Inner vs outer ring estimator is not justified by the ideal experiment | argument | Remark 3, Section 5 and Figures 6-7
- CNN finds observationally similar counterfactual locations | application | Figures 3-4 balance
- Grocery stores strongly raise restaurant visits at very short distances, none farther away | application | Table 1, Figure 5
- Design-based variance has advantages over Conley (1999) variance | argument | Online Appendix 2 (not seen)

## Reader notes
- [reader note] The 'no effect at larger distances' conclusion rests on insignificance with standard errors of order 0.25 to 0.32 in IHS units; this is a low-power null, and no equivalence test or minimum detectable effect is given.
- [reader note] Eight distance bins are tested and reported without multiplicity control; only the closest bin has a 95% interval excluding zero in IHS units, so a Holm or max-t band would be informative.
- [reader note] Consistency of reported results: text says estimates are 'qualitatively and quantitatively similar' for IPW and DML, but level estimates at 0.025-0.050 mi differ in sign (-0.42 vs 2.44) and at the last bin the DML IHS is -0.09 versus 0.01.
- [reader note] Level-bin percent increases are relative to the control mean and the IHS percent interpretation is known to be unreliable with many zeros (Bellemare and Wichman 2020; Chen and Roth 2024), which the paper notes in a footnote; the headline 'more than doubles' mixes both.
- [reader note] The CNN is trained with outcome-free inputs, which protects against outcome snooping, but the matched sample and treatment-probability logit are estimated once and then treated as known in the hypothetical-experiment variance; the uncertainty from choosing counterfactual locations is ignored.
- [reader note] Independence in Assumption 1 is hard to defend for stores in shopping malls; positive or negative dependence changes the variance, and the conservativeness argument covers unobserved potential-outcome terms, not misspecified assignment.
- [reader note] Sample size of 167 treated locations with 752 restaurants is far from the asymptotic regime of Assumption 8; the conservative variance estimator has not been checked by simulation in the main text.
- [reader note] The design-based approach matches the Neyman variance for clustered and overlapping-cluster assignment (compare Abadie et al. 2023; Savje, Aronow and Hudgens 2021), so a simulation of coverage for the plug-in conservative estimator would be a natural check.
