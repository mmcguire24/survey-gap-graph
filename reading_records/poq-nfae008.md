---
paper_id: poq-nfae008
doi: 10.1093/poq/nfae008
title: The Father's Love: Collective Narcissism and Defensive Reactions to Allegations about Pope John Paul II in Polish Public Opinion
authors: ["Agnieszka Golec de Zavala", "Christopher M. Federico"]
journal: POQ
date: 2024-Summer
source_url: https://research.gold.ac.uk/id/eprint/36400/7/Fathers%20Love%20AAM.pdf
source_version: author accepted manuscript, institutional repository (Goldsmiths), CC BY-NC; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-3, S1-S4 (density plots, forest plots, variable-importance plots, CFA path diagrams) are images and not in the text", "exponents in Table 2 and Table S7 Bayes factors are flattened in extraction (for example '5.5 \u00d7 1029'), so the powers of ten are not reliably legible", "Table 1 is flattened; the printed layout is inferred", "main-text reference to Supplementary Material beyond the appended tables S1-S8 (OSF data and code not opened)"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do national and Catholic collective narcissism (CN) predict defensive reactions to allegations that Pope John Paul II ignored clergy sexual abuse more strongly than non-narcissistic ingroup satisfaction (IS) does, among Polish Catholics?

## Setup and estimand
Observational cross-sectional survey. Two outcome scales (Book Offensiveness, Blame Defection) are regressed on CN and IS for the national and the Catholic identity, plus ideology and demographics. Estimands are partial regression coefficients and the relative predictive contribution (dominance statistic, Bayes factor, random-forest permutation importance) of CN versus IS. H1: national CN predicts defensive responses net of national IS and controls. H2: same for Catholic CN. H3: within each identity, CN contributes more than IS. No causal estimand; the authors say causality cannot be assessed.

## Data
Original online survey (CAWI, in Polish) in March of 2023 on the Ariadna Research Panel, a commercial panel. Full sample 1,019 adults (543 women, 476 men), ages 18 to 84 (M=45.98, SD=16.17); quota-type selection on age, gender and town described as representative. Analysis sample: self-identified Roman Catholics, N=811 (431 women, 380 men; M=46.21, SD=15.67). Variables recoded to 0-1: CN (5 items, 7-point), IS (4 items), Book Offensiveness (7 items, alpha=0.90, M=0.49, SD=0.25), Blame Defection (8 items, alpha=0.79, M=0.47, SD=0.19), ideology (one 5-point item), age, male, education (six categories), income (nine categories), urban residence. Replication data and code are public on OSF (https://osf.io/4ug35/); the paper itself gives no response rate or weights.

## Methods
OLS with HC3 robust standard errors (separate models for national, Catholic and both identities, two outcomes); dominance analysis (average increment to R2 over all subsets of predictors); Bayes factors comparing the full model with a model fixing a coefficient (or pair) to zero, labelled with the Wetzels et al. (2011) categories; multivariate random forest (randomForestSRC, 500 trees, Mahalanobis splitting) on both outcomes with permutation importance as percentage increase in MSE; paired t tests for mean differences; four-factor versus two-factor CFA (lavaan, MLR) with BIC-based Bayes factor; robustness check replacing IS with identity strength.

## Assumptions (as stated or clearly required)
- Linear additive conditional mean for the outcomes given the predictors (OLS)
- Self-identified Catholics from the Ariadna panel are comparable to Polish Catholics (representativeness asserted, not shown)
- CN, IS and the outcome scales are measured without differential error and treated as interval variables
- Priors for the Bayes factors are default and not reported in the text
- Directionality: general identity constructs are prior to the specific attitudes (stated as an expectation, not tested)
- Complete cases; missingness is only mentioned in a footnote

## Evaluation design
Descriptive correlations (Table 1); OLS coefficients with HC3 intervals; dominance statistics and Bayes factors (Table 2); random-forest variable importance (Figure 3); CFA distinctness check; robustness repetition with identity strength in place of IS. No simulation, no multiplicity control, no out-of-sample validation beyond the forest's out-of-bag error.

## Key results (with numbers)
National-only model: national CN b=0.50 (p<0.001) for Book Offensiveness and b=0.24 (p<0.001) for Blame Defection; national IS b=-0.003 (p>0.250) and b=0.10 (p=0.005); ideology b=0.26 and b=0.25. Catholic-only model: Catholic CN b=0.56 and b=0.27 (p<0.001); Catholic IS b=0.02 (p>0.25) and b=0.12 (p=0.001). Joint model: national CN b=0.22 and Catholic CN b=0.41 for offensiveness; for Blame Defection national CN b=0.08 (p=0.07), Catholic CN b=0.22, Catholic IS b=0.10 (p=0.02). R2 in Table S3 is 0.544 and 0.491. Dominance (national only, offensiveness): national CN 0.22 versus national IS 0.07; (Catholic only) 0.28 versus 0.14; (joint) Catholic CN 0.20, Catholic IS 0.11, national CN 0.12, national IS 0.04. Bayes factors for freeing CN are very large (9.6 × 1039 in the joint offensiveness model; exponent as extracted); for IS the joint offensiveness factor is 0.002 and the joint blame-defection factor is 38.34. Random forest multivariate R2 is 0.41 (national), 0.52 (Catholic) and 0.54 (joint); permutation importance in the joint model: Catholic CN 23%, Catholic IS 8.10%, national CN 5.3%, national IS 1.6%, ideology 2.8%. Correlations in Table 1 include Catholic CN with Book Offensiveness 0.71 and national IS with Book Offensiveness 0.41. CFA: four-factor chi2(120)=300.64, robust CFI=0.983, robust RMSEA=0.052; two-factor robust RMSEA=0.150. Substituting identity strength for IS gives virtually identical coefficients (for example Catholic CN b=0.61 and 0.33 in Table S5).

## Stated limitations
- Observational, cross-sectional data; causality and direction of the relationship cannot be assessed
- Future work should use longitudinal or experimental designs

## Stated future work
- Longitudinal or experimental designs to address causality
- Further study of CN versus IS across intersecting social and political identities

## Claims and support
National CN predicts defensive responses net of national IS and controls (H1) | application | OLS, Figure 2, Table S1
Catholic CN predicts defensive responses net of Catholic IS (H2) | application | OLS, Table S2
CN contributes more than IS within each identity (H3) | application | dominance analysis, Bayes factors, random forest (Table 2, Figure 3)
Catholic identity variables outweigh national ones | application | Table 2 joint model, Figure 3 bottom
CN and IS are empirically distinct constructs | application | four-factor versus two-factor CFA, Section 4 of Supplement
Results are robust to substituting identity strength for IS | application | Tables S4-S7, Figure S2
Catholic IS is positively related to blame deflection but not to offense | application | Tables S2, S3
Sample is representative of Polish adults | none | asserted from quota variables only

## Reader notes
[reader note] The text says going from the minimum to the maximum of national CN is associated with 50% and 34% increases, yet the printed coefficients are b=0.24 for blame defection (and b=0.27 with 27% for Catholic CN, where the text is consistent). The outcomes are on a 0-1 scale, so a 0.24 coefficient is a 24 point rise on that scale, not 34. The 34% looks like a reporting error (P.reporting).
[reader note] The text says Catholic CN had a stronger relationship 'as expected by Hypothesis 1'; this should be Hypothesis 2.
[reader note] Table 1 prose says all four CN and IS variables correlate with both outcomes at rs>0.50 and with ideology at rs>0.35; the table gives 0.41 and 0.43 for national IS with the outcomes and 0.29 for national IS with ideology.
[reader note] Random-forest importances are quoted inconsistently: national IS is 1.6% in one sentence and 2% in the next, and the text's ideology figure (2.8%) is compared with national IS '(2%)'. Run-to-run Monte Carlo variation is acknowledged in a footnote but no repeat-run spread is reported, so the ranking of the small importances is not established.
[reader note] Bayes factor labels do not follow the cited Wetzels et al. scale: 0.03 and 0.002 are called 'Anecdotal for H0', but a factor of 1/33 or smaller would be 'very strong' or beyond evidence for the restricted model on that scale; 26.27 is called 'Decisive', though the scale reserves that for factors above 100. Priors are not stated. The labels are therefore not reproducible from the text.
[reader note] H3 compares the size of CN and IS contributions, but no formal test of the difference between the two coefficients (b_CN minus b_IS) is reported. Because CN and IS correlate (for example r=0.69 nationally, 0.81 for Catholic CN and IS), dominance statistics and permutation importance are sensitive to collinearity and to scale reliability (alpha 0.93 versus 0.94 are similar, so differential attenuation is not obviously the cause, but it is untested). A Wald test or bootstrap of the contrast with Holm correction over the eight CN-versus-IS contrasts would settle it.
[reader note] Several arms of the results (two outcomes, three model sets, dominance, BF, RF, robustness check) are reported without multiplicity control; the key CN effects are far from the threshold, but the IS findings (p=0.005, 0.001, 0.016, 0.02) are the ones where this matters, and the marginal national CN estimate (p=0.07) is described as marginally significant.
[reader note] The CFA section reports a chi-square difference of 878.99 on 125 degrees of freedom, but the models have 120 and 125 degrees of freedom (a difference of 5) and the printed chi-squares differ by a different amount (1648.07 minus 300.64 is 1347.43, my own computation). With robust (MLR) estimation the difference needs the Satorra-Bentler scaled correction. Also the BF of 6.96×10443 implied by a BIC difference of 1997.92 appears inconsistent with exp(1997.92/2) under the standard BIC approximation (derived: about 10 to the 434). Treat the CFA comparison numbers as unreliable until recomputed (P.reporting).
[reader note] 'Representative' rests on quotas for age, gender and town in an opt-in commercial panel; no weights, response rate or coverage assessment is given, and the subsample of Catholics (811 of 1,019) is a post-selection on a variable that may itself relate to CN. Population-level claims about Poles are not supported; the results concern associations within this panel. Nonprobability selection could be examined with sensitivity bounds.
[reader note] The text lists urban residence as a control but says 'income' was measured; income does not appear in Tables S1-S3, and footnote 1 says analysis sample sizes are smaller than 811 for some variables whereas all tables print N 811. Item nonresponse handling is therefore unclear.
[reader note] Some outcome items overlap in content with CN items (hypersensitivity to criticism, anger at foreign critics), so the CN-outcome association may be partly built into the item content; the 'Russian provocation' and 'foreigner insults Poland' items in Book Offensiveness are close to the CN item 'angry when others criticize'. Predictive dominance is then not evidence for the stated motivational theory.
[reader note] Treating seven-point items averaged into 0-1 scales as interval and comparing CN means with IS means by paired t tests (t(810)=21.20) assumes the two scales are on a common metric, which is not established; the means comparison across different item sets is not informative about relative levels.
