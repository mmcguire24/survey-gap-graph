---
paper_id: jssam-smag043
doi: 10.1093/jssam/smag043
title: Structural Bias in Stylized Items with Point-Valued Categories: A Calibrated Approach
authors: ["Ettore Scappini"]
journal: JSSAM
date: 2026-10
source_url: https://cris.unibo.it/bitstream/11585/1089690/1/smag043.pdf
source_version: author submitted manuscript from institutional repository (CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1 to 4 (images, not in text)", "supplementary materials: appendices A to C (PRICSSA checklist, counts, derivation of EI for top category), tables S1 to S4", "equations partly garbled by extraction (minus signs and fractions), reconstructed from context and checked against Table 1"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Do frequency questions with ordered point-valued answer categories (for example 'once a month' coded 12 per year) create a structural bias when the codes are read as quantities, how large is it, and how can it be identified and corrected?

## Setup and estimand
Each response category i gets an annual value o_i. The observed retrocumulative frequency CFR(o_i) is the weighted share reporting category i or above. The target is the share whose underlying behavior is at least o_i. Latent behavior inside category i is taken to be uniform on the interval between the midpoints to the neighbouring anchors; the outer bounds are 0 and 364. The structural bias component SBC_i is the position of o_i inside its interval, and Bias_i = SBC_i times f_i. The error index EI is the bias relative to the calibrated retrocumulative value.

## Data
European Values Study (EVS) Trend File, waves 1 (1981-1984), 3 (1999-2001) and 5 (2017-2021); eight countries present in all waves (Denmark, France, Germany, Italy, Netherlands, Spain, Sweden, Great Britain); about 1,000 to 1,500 respondents per country, adults 18+, stratified multi-stage probability samples, mainly face to face, weighted. Item: religious service attendance, eight categories. Wave 1 pooled unweighted N is 10,640. Public (GESIS archive); calibration software CaSty 2.4 and input files in a public repository.

## Methods
Assign annual point values to eight categories (0, 0.5, 1, 2, 3, 12, 52, 130) by constrained judgment; build a piecewise uniform density and distribution function over midpoint intervals; compare observed and calibrated retrocumulative values at the anchor points; decompose the discrepancy into a purely structural component (SBC) times the category share; summarise across waves and countries.

## Assumptions (as stated or clearly required)
- Behavior is uniform within each midpoint interval
- Respondents pick the closest available category to their true pattern
- The assigned annual values are reasonable anchors; the top category is anchored at 130 with outer bound 364
- Eight categories remain comparable across waves despite administration differences (wave 5 lacks category 4)
- Calibration is meant for aggregate distributions, not individual-level values

## Evaluation design
Descriptive comparison of observed and calibrated retrocumulative frequencies for the pooled sample, by wave and by country, at the monthly and weekly thresholds. No external ground truth for actual attendance, no standard errors, no simulation. A robustness check of anchor values is relegated to a supplementary table.

## Key results (with numbers)
- Wave 1 pooled: weekly-or-more share is 20.9 percent observed and 15.3 percent calibrated, an overestimate of 5.6 percentage points, 36 percent relative.
- Monthly-or-more: overestimate of 2.2 percentage points, 7 percent relative; special holy days category: 0.9 percentage points, 2 percent relative.
- SBC ranges from 0.100 to 0.500 across categories; for the top category EI equals SBC/(1-SBC), independent of the category share.
- Absolute errors range from 0.6 to 5.6 percentage points, relative errors from 2 percent to 36 percent.
- Wave 5 versus wave 1: monthly bias falls from 2.2 to 1.5 percentage points; weekly bias from 5.6 to 3.5 percentage points; relative errors stay near 8 percent and 35 percent.
- Countries, wave 1: weekly bias from 0.9 percentage points in Denmark to 8.8 in Italy and 10.0 in Spain, relative 33 percent to 45 percent. Denmark weekly share 1.9 percent calibrated against 2.8 percent observed; Spain 30.1 percent against 40.1 percent.
- Author concludes that comparative or explanatory conclusions are largely unchanged, while absolute levels can be materially overstated.

## Stated limitations
- Uniform within-interval assumption is convenient and not the only possible specification
- Calibrated results are aggregate only and cannot be passed to later individual-level models

## Stated future work
- Alternative distributional assumptions inside intervals
- Interval-valued response formats and more careful category design
- Other domains such as transport, alcohol, food and civic participation

## Claims and support
Point-valued categories create a structural bias component | proof (algebraic derivation conditional on uniformity) | Section 4.2
SBC is invariant to category frequencies and to reporting behavior and can be computed before fielding | proof (conditional on the model) | Section 4.2
Uniform calibration gives more accurate estimates of cumulative quantities | none (asserted, no external validation) | Section 3.2
Bias reaches 5.6 percentage points and 36 percent at the weekly threshold in wave 1 | application | Table 1
Bias leaves comparative and theoretical conclusions largely unchanged | application (informal, no tests) | Sections 4.3 and 5
Secularization is more advanced but slower than uncorrected statistics suggest | argument | Section 5
Interval-valued categories could reduce SBC to a residual level | citation and argument | Sections 5.2 and 6

## Reader notes
[reader note] The 'bias' is a definitional consequence of the model: CFR counts all of category i as at-or-above o_i, while the uniform model puts a share SBC_i of that category below o_i. Whether it is a bias in a statistical sense depends on the target (reported category at or above, versus latent frequency at or above the anchor) and on the reporting rule, neither of which is tested.
[reader note] Respondents who attend exactly weekly sit at a point mass at the anchor 52; spreading them uniformly sends part of them below 52, so the calibration can understate the share truly attending at least weekly. Heaping on salient values is the standard finding for frequency reports (Heitjan and Rubin 1990 on coarsening at random; Wright and Bray 2003 on heaping and rounding), and the model excludes it.
[reader note] Derived by the reader, not in the paper: with the stated outer bounds and midpoints the top interval is 91 to 364, whose uniform mean is 227.5, far above the assigned anchor 130; the monthly interval 7.5 to 32 has mean 19.75 against anchor 12. The calibrated distribution therefore implies category means that disagree with the anchors used to define it.
[reader note] SBC_i = (o_i - m_(i-1,i)) / (m_(i,i+1) - m_(i-1,i)) depends only on anchors, but Bias_i = SBC_i f_i depends on f_i, so the claim that SBC can be computed in advance to judge validity only gives the conditional share, not the distortion. I rechecked the Table 1 row for percentage point error against SBC times the weighted share for all categories and found them consistent.
[reader note] Table 1 has seven density values for eight categories and does not label which category is omitted; from the formulas the first value matches category 2.
[reader note] No standard errors or design-based uncertainty are given although the data are weighted multi-stage samples; the statements that differences are 'not significant' or 'do not change the interpretation' are therefore informal. Calibrated values are linear in the category shares, so linearization or replicate weights would be straightforward.
[reader note] Anchors are judgmental (for example 0.5, 2, 3, 130) and wave 5 drops category 4; the sensitivity of results to anchors is only in supplementary Table S1, which I could not read.
[reader note] The paper's own limitation that results cannot enter later models sits uneasily with the conclusion about 'explanatory factors': no regression with the item as covariate or outcome is shown.
[reader note] The problem is a case of grouped or interval-censored data; nonparametric estimation (Turnbull 1976) and rounding-error theory (Sheppard corrections; Heitjan 1989 on grouped data) are not discussed, and interpolation from actuarial work is only cited.
