---
paper_id: jae-jae-70092
doi: 10.1002/jae.70092
title: Revisiting Oil Supply News Shocks: Proxy vs. Non-Gaussian Structural Vector Autoregressions
authors: ["Helmut L\u00fctkepohl", "Till Strohsal"]
journal: Journal of Applied Econometrics
date: 2026-09-29 (online)
source_url: https://www.econstor.eu/bitstream/10419/334163/1/1941714811.pdf
source_version: DIW Discussion Paper 2146, submitted version (working paper, November 13, 2025); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 and 2 (impulse responses, historical decomposition) are graphics not in the text; only captions and the authors' verbal description were seen", "Kanzig's (2021) data and proxy construction not in the text", "Appendix B-matrix table is flattened text; column alignment taken as printed"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Is the oil supply news shock that Kanzig (2021) identifies with an OPEC-announcement futures proxy also recovered when shocks are identified only from non-Gaussianity of the reduced-form VAR errors, so that the contested proxy is not needed?

## Setup and estimand
Six-variable monthly VAR(12) with a constant (real oil price, world oil production, world oil inventories, world and US industrial production, US CPI), sample 1984M1-2017M12. Structural shocks w_t satisfy u_t = B w_t with independent components, at most one Gaussian. Estimands: impact matrix B, shocks, impulse responses and historical decomposition of the oil price; the target is whether one non-Gaussian shock matches Kanzig's proxy-identified shock.

## Data
Kanzig (2021) benchmark data: six monthly macro series, 1984M1-2017M12, plus his proxy-VAR shock series and his seven-variable extensions (monthly ones only). Public replication data of a published article (public / replication package; not seen by the reader).

## Methods
Reduced-form VAR estimated as in Kanzig. Multivariate Jarque-Bera test on residuals. B estimated by pseudo maximum likelihood with t-distributed shocks (Gourieroux, Monfort and Renne 2017), three-step algorithm of Lanne, Meitz and Saikkonen (2017), R code of Lange et al. (2021). Shocks w_hat = B^-1 u_hat; univariate JB tests per shock. Kanzig's shock recomputed as b_K' Sigma_u^-1 u_t / (b_K' Sigma_u^-1 b_K) (Stock and Watson 2018). Labeling by correlation with Kanzig's shock; 90% and 68% bands from moving block bootstrap with block size 24 and 10,000 replications.

## Assumptions (as stated or clearly required)
- Shocks are linear transforms of reduced-form errors, mutually independent, at most one Gaussian
- Non-Gaussian residuals are necessary but not sufficient for identification
- Pseudo-likelihood with t densities gives consistent, asymptotically normal estimates under general conditions (cited)
- Linear VAR with constant transmission over the sample
- Labeling of a statistical shock as 'oil supply news' is justified by similarity to Kanzig's shock

## Evaluation design
Applied replication: compare the best-matching non-Gaussian shock with Kanzig's shock by correlation, impact vector, impulse responses and historical decomposition; repeat on twelve seven-variable extensions.

## Key results (with numbers)
- Multivariate JB p-value of reduced-form residuals is basically zero; excess kurtosis present
- Table 1 univariate JB statistics per shock: 52.431, 964.337, 28.974, 54.316, 160.517, 83.241, all p-values 0.000
- Estimated t degrees of freedom: 7.414, 3.274, 6.781, 7.576, 6.589, 6.769 with standard errors 2.389, 0.534, 2.403, 2.759, 1.850, 0.410
- Correlation of first non-Gaussian shock with Kanzig's shock 0.911; others 0.171, 0.190, 0.126, -0.234, 0.238
- First column of B_nG starts 6.438 versus Kanzig's impact vector starting 6.596
- Impact response of inventories to the non-Gaussian shock is almost zero, unlike Kanzig's positive response
- Extensions (Table A.1): correlations mostly above 0.8, e.g. 0.931 excess bond premium; low for VXO 0.573 and exchange rate 0.632 and 0.650

## Stated limitations
- No empirical study is perfect; results can differ with other methods
- Shocks identified only statistically; unclear a priori whether any is an oil supply news shock
- Non-Gaussian shock fails to match for VXO and exchange-rate extensions

## Stated future work
- None stated beyond noting alternative approaches (Degasperi 2025, Bruns and Lutkepohl 2023, Forni et al. 2025)

## Claims and support
- One non-Gaussian shock closely matches Kanzig's shock | application | Table 2, Figures 1-2
- All six shocks are non-Gaussian so full identification holds | application | Table 1 (JB tests, df estimates)
- Kanzig's identification is robust across methods and model extensions | application | Table A.1
- The proxy is not needed to obtain the shock | argument | Section 4

## Reader notes
- [reader note] Labeling uses the maximum over six correlations with a shock that is itself estimated; no sampling distribution or null benchmark for 0.911 is given (what max correlation arises by chance among six candidates?).
- [reader note] Matching is by correlation, but the non-Gaussian shock is only identified up to the independence assumption; if the true shocks are dependent in variance (GARCH-type) the PML-t estimator is misspecified and independence is not guaranteed by JB rejections.
- [reader note] A JB rejection per shock and df below 10 are not a test of the identifying condition (independence, at most one Gaussian); Table 1 shows df estimates of 7.576 with se 2.759, so Gaussianity in the limit is not excluded for several shocks. Compare Maxand (2020) and Lanne et al. identification tests.
- [reader note] The authors admit the impact response of inventories is almost zero, contradicting supply-news interpretation, yet the conclusion states strong support; the check rests on visual overlap of bands.
- [reader note] Correlation with a proxy-based shock does not show the shock is supply news: both could pick up the same confounded demand component (Degasperi 2025; Kilian 2024). Agreement of two methods that share the same VAR and residuals is weaker evidence than independent replication.
- [reader note] Sign and column order are not identified; bootstrap label matching across 10,000 draws is not described, and permutation of labels in bootstrap draws can inflate bands.
- [reader note] Section 3 text says 'standard deviations reasonably small' for df, but the first, third and fourth shocks have standard errors about a third of the point estimates.
- [reader note] Method transfer to surveys is plausible for separating non-Gaussian signal from approximately Gaussian sampling error in repeated-survey series; no survey use is discussed in the paper.
