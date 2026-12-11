---
paper_id: poq-nfag020
doi: 10.1093/poq/nfag020
title: Reassessing Racial Differences in Authoritarianism in the United States: Measurement Invariance and Group Comparisons Using the ANES Child-Rearing Values Scale
authors: ["Fabr\u00edcio Mendes Fialho"]
journal: POQ
date: 2026-Winter
source_url: https://europepmc.org/article/PMC/13773847
source_version: publisher version via PMC (hybrid open access)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figure 1 (latent mean differences) not in text", "Supplementary sections S1-S5 not available", "Tables are flattened; column assignment inferred"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Is the four-item ANES child-rearing values scale really non-comparable between Black and White respondents, as Pérez and Hetherington (2014) argued, or does it show at least partial measurement invariance that supports group comparisons of authoritarianism?

## Setup and estimand
Multiple-group CFA for three-category ordered items with one latent factor (authoritarianism). Invariance is tested sequentially (configural, thresholds plus loadings, intercepts) following Wu and Estabrook (2016). The target is the latent mean difference between Black and White respondents, with the White mean fixed at zero, under full or partial invariance.

## Data
American National Election Studies 1992 to 2016 (face-to-face and telephone modes only; online 2012-2016 and 2020 excluded). Four ternary items. Group sizes after listwise deletion: 2008 Blacks 498, Whites 1,033; 1992 262 and 1,561; 2000 151 and 1,192; 2004 153 and 750; 2012 475 and 855; 2016 107 and 710. Poststratification weights normalized within group. Public; replication data on Harvard Dataverse (doi 10.7910/DVN/GG6XHW).

## Methods
Ordered-categorical CFA with delta parameterization and ULS estimator in lavaan; mean- and variance-adjusted chi-square; CFI, RMSEA, unbiased SRMR with 90 percent CIs and close-fit tests; change-in-fit cutoffs; expected parameter change (EPC) and modification indices to locate noninvariant parameters; post hoc correlated unique variances for RESPECT and BEHAVED; partial invariance by freeing flagged parameters; listwise deletion.

## Assumptions (as stated or clearly required)
- Items are ordinal indicators of one latent factor (unidimensional)
- At least the anchor items are invariant when partial invariance is claimed
- Post hoc residual covariance is a legitimate part of the measurement model for both groups
- Weights and listwise deletion do not alter conclusions (stated in a footnote)
- Fit-index cutoffs from the literature remain informative with unequal group sizes (acknowledged as a concern)

## Evaluation design
Reanalysis of the 2008 ANES that Pérez and Hetherington used, then replication across five other ANES waves. Single-group fit first, then configural, thresholds plus loadings, intercepts, and partial-intercept models, judged by chi-square, change in CFI/RMSEA/SRMR and EPC.

## Key results (with numbers)
- 2008 original model fit: Blacks chi2(2) = 4.89, CFI = 0.985; Whites chi2(2) = 24.61, p < 0.001, RMSEA = 0.105
- Residual correlation for RESPECT-BEHAVED among Whites is -0.132; modification index 32.56; EPC = |0.24|
- Respecified 2008 model fits: Blacks chi2(1) = 1.24, Whites chi2(1) = 0.86
- 2008 configural chi2(2) = 2.08, CFI = 1; thresholds plus loadings chi2(5) = 5.70, CFI = 0.999
- 2008 intercepts rejected: chi2(8) = 26.26, p = 0.001, CFI = 0.973; freeing the RESPECT intercept gives chi2(7) = 9.61, CFI = 0.996
- Loss of fit under intercept constraint: ΔCFI = -0.027, ΔRMSEA = +0.048; EPC = |0.662| among Blacks
- Noninvariance in 1992 (loading), 2000, 2004 and 2008 involves only RESPECT; 2012 and 2016 show full invariance
- Black latent mean is higher than White in all six surveys, significant in every year (Figure 1 not available)

## Stated limitations
- Data cannot explain why RESPECT is noninvariant
- Post hoc model modification may capitalize on chance
- Partial invariance becomes impractical in longitudinal or many-group settings
- Online 2012-2016 versions cannot be compared because of different category numbers
- Fit indexes are sensitive to unequal group sizes

## Stated future work
- Web probing to study the meaning of the independence versus respect for elders pair across ethno-racial groups
- Alignment, approximate invariance and Bayesian SEM for longitudinal comparisons
- Measurement study of the online version
- Test the hypothesis that the 2008 latent gap reflects Obama's election
- Develop the eight-item scale

## Claims and support
- Pérez and Hetherington's original model misfits and needs a RESPECT-BEHAVED residual correlation | application | tables 1, 3, 4
- At least partial invariance holds for Black-White comparison in ANES 1992-2016 | application | tables 3, 4
- RESPECT is the only noninvariant item in every wave with noninvariance | application | tables 3, 4 and text
- Black respondents score higher on latent authoritarianism in all six surveys, not an artifact | application | Figure 1 (not seen)
- Noninvariance reflects Black parenting emphasis on respect and group conformity | argument | discussion citing prior work

## Reader notes
- [reader note] Post hoc residual correlation chosen on the 2008 White data, then imposed on Black data and later waves; a split-sample or cross-validated check of the modification is absent, and sequential tests (several waves, several steps, EPC screens) have no multiplicity control (cf. MacCallum et al. 1992 on specification searches).
- [reader note] Table 1 gives the SRMR 90 percent CI for Blacks original as 0.012-0.031, but the text gives 0.001-0.068; one is wrong.
- [reader note] Text reports ΔSRMR(Black) = +0.02 for thresholds plus loadings, while Table 3 shows 0.018 to 0.020 (a change of 0.002). The partial-intercept deltas (ΔCFI = +0.002) do not match Table 3 relative to the loadings model (0.999 to 0.996) and only make sense relative to the full-intercept model (derived: 0.996 minus 0.973 is 0.023), so the reference model is unstated.
- [reader note] The text says 'five surveys' replicate 2008 and cites table 3 for 2000/2004, which are in table 4. Table 4 labels 1992 as 'Loadings, partial' while the abstract says only one item shows DIF, which is consistent but never says which parameter was freed.
- [reader note] The Cheung-Rensvold and Chen cutoffs were derived for continuous or large balanced samples; with ULS ordinal data and a 2016 Black n of 107 the tests have low power (wide RMSEA CIs reaching 0.124), so 'full invariance' in 2012 and 2016 may reflect low power rather than equivalence. Equivalence testing is the right frame for supporting a null (cf. Yuan and Chan 2016).
- [reader note] With only four items and one freed intercept, the latent-mean comparison rests on three anchors and a two-parameter residual structure; sensitivity of the mean gap to which item is freed is not reported. Standard errors from lavaan with normalized weights do not reflect the ANES complex design (strata, clusters), so 'significant in all years' lacks design-based variance.
- [reader note] The paper treats 'partial invariance implies valid comparison' as settled; this holds only if the invariant items are truly invariant (Byrne et al. 1989 assume this); Steinmetz (2013) is cited for composites, but the effect of the freed item on the latent gap is not quantified. The 2008 gap being dissonant is explained by an untested hypothesis.
