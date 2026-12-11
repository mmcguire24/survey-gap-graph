---
paper_id: srm-v20i2-context-matters-understanding-me
doi: 10.18148/srm/2026.v20i2.8485
title: Context Matters: Understanding Measurement Noninvariance in Global Solidarity
authors: ["Vera Lomazzi", "Ann-Kathrin Reinl", "Daniel Seddig"]
journal: Survey Research Methods
date: 2026-08
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8485/7928
source_version: publisher version (Survey Research Methods, CC BY 4.0)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["online supplementary material", "appendix Tables A1 and A2 (macro indicators and sources) not in the text file", "Figure 1 (path diagram) seen only through its caption", "Mplus input files (available from authors on request)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Why is the measurement of global solidarity (concern for Europeans, all humans, immigrants) not scalar-invariant across EU countries, and can country-level economic, demographic, political and cultural contexts explain the differences in item intercepts?

## Setup and estimand
Three-factor model (local, social, global solidarity) with three 5-point concern items each. Step 1: CFA and multigroup CFA for configural, metric and scalar invariance. Step 2: modification indices locate noninvariant intercepts. Step 3: a two-level CFA for the global factor, in which country-level predictors are regressed on the between-level item intercepts of V215 (Europeans) and V219 (immigrants) and on the between-level global factor. Estimands are standardized level-2 regression coefficients. Hypotheses H1 to H5 link economic strength, type of immigrant population, Eurosceptic vote, attachment to Europe and Schwartz cultural values to item functioning.

## Data
European Values Study 2017 (wave 5), 22 EU member countries, 36,261 individuals (36,140 after dropping 121 cases with all items missing; 36,009 in the multilevel models). Nine concern items scored 1 to 5, reversed so higher is more solidarity. Country-level data: GDP per capita, intra-EU migrants and asylum seekers per capita (Eurostat, year before fieldwork), Eurosceptic vote share, mean closeness to Europe (EVS), Schwartz embeddedness and egalitarianism scores (ESS site). Access: public (EVS, Eurostat, ESS scores); Mplus files on request.

## Methods
CFA on pooled sample and by country; MGCFA with Chen (2007) change-in-fit criteria; modification indices and expected parameter changes on the scalar model; two-level CFA with between-level measurement model, equality constraints on loadings, between-level residual variance of V216 fixed at 0.001; one country predictor at a time, then a combined final model. Full-information robust ML (mlr) in Mplus; standardized level-2 coefficients reported.

## Assumptions (as stated or clearly required)
- Three-dimensional reflective measurement model with correlated residuals for three item pairs
- Ordinal 1 to 5 items treated as continuous under robust ML
- Methodological bias (translation, sampling, mode) is negligible because of EVS standards
- Country-level predictors act only on item intercepts and the latent between-level factor, not on loadings
- Level-2 inference with 22 countries is adequate with one predictor at a time
- Unequal weights and within-country clustering of EVS samples are ignored (not discussed)

## Evaluation design
Fit indices against cutoffs (CFI near or above 0.95, RMSEA and SRMR near or below 0.08). Noninvariance located by modification indices above 100. Contextual effects judged by sign and significance of standardized between-level coefficients in seven single-predictor models and one combined model. No simulation, no external validation of the interpretation story.

## Key results (with numbers)
- Pooled three-factor CFA with three residual correlations: chi2 = 3270.4, df = 21, CFI = 0.974, RMSEA = 0.065, SRMR = 0.032.
- Country fit was poor in the Netherlands, Portugal and Sweden (RMSEA 0.088, 0.083 and 0.104); they were kept.
- Factor correlation local-global 0.852; in Austria, Italy and Spain 0.904, 0.903 and 0.909.
- MGCFA: configural CFI 0.972, RMSEA 0.068; metric CFI 0.965, RMSEA 0.067; scalar CFI 0.896, RMSEA 0.104, SRMR 0.102. Scalar invariance rejected.
- Largest modification indices on V215, V216 and V219, e.g. V215 Denmark 550.175 (EPC -0.392) and V215 Great Britain 537.716 (EPC -0.619).
- Baseline two-level model: between-level variances 0.080 (V215), 0.104 (V216), 0.149 (V219). After adding a between-level measurement model (chi2 = 12.725, df = 2, CFI = 0.992, RMSEA = 0.012): residual variances 0.035 (V215), 0.002 (V216, p = 0.857), 0.037 (V219, p = 0.048).
- Table 6, V215: internal EU migrants 0.263 (SE 0.148, p < 0.10) alone and 0.400 (SE 0.094) in the final model; closeness to Europe 0.395 (SE 0.114) alone and 0.394 (SE 0.126) in the final model; embeddedness 0.227 (SE 0.110); egalitarianism -0.284 (SE 0.108) in the final model but -0.067 (SE 0.098) alone.
- Table 6, V219: embeddedness -0.173 (SE 0.100) alone and -0.241 (SE 0.113) in the final model; egalitarianism 0.158 (SE 0.090) alone and 0.194 (SE 0.125) in the final model.
- GDP, asylum seekers and Eurosceptic vote: no significant effect on V215 or V219 (e.g. asylum seekers 0.047, SE 0.032 on V215).

## Stated limitations
- Partial or approximate invariance not pursued because only one invariant global item remains
- Modest number of countries, so predictors entered one at a time
- Between-level residual variance of V216 fixed near zero to avoid negative variance
- Three countries kept despite borderline fit
- Anti-immigration party vote not used because of overlap with Eurosceptic vote
- Interpretation differences not observed directly; cognitive interviewing and web probing suggested to complement

## Stated future work
- Develop survey questions with less conceptual ambiguity about 'immigrants' and 'Europeans'
- Cognitive interviews and web probing to learn how the terms are read in each country

## Claims and support
Scalar invariance of the nine-item solidarity battery fails across 22 EU countries | application | Table 4
Noninvariance is concentrated in the items on Europeans, all humans and immigrants | application | Table 5 modification indices
Cultural values and demographic exposure explain intercept differences in V215 and V219; economic and political context does not | application | Table 6, single-predictor and combined models
The mechanism is culturally driven interpretation of 'Europeans' and 'immigrants' | argument | Section 7 discussion, no direct test
Methodological bias is unlikely to cause the noninvariance | citation | EVS data standards (Luijkx et al. 2020)
Solidarity measures are inherently limited in comparability across culturally different countries | argument | Conclusions

## Reader notes
[reader note] The abstract says 21 EU member states while the text, tables and Table 4 use 22 countries. Sample size also moves between 36,261, 36,140 and 36,009 (Table 6) with no explanation of the last drop.
[reader note] Significance is marked at p < 0.10 in Table 6 and used as evidence ('significant'). With 22 clusters, seven candidate predictors, three outcomes and two levels of model, the false positive rate at this threshold is likely well above nominal; no multiplicity or small-sample level-2 correction (e.g. Bayesian estimation with weakly informative priors, Hox et al. 2012; Maas and Hox 2005 on level-2 sample size) is applied.
[reader note] Text says both cultural values significantly affect V219. In the combined model egalitarianism is 0.194 (SE 0.125), not significant; the text partly acknowledges this ('observed only in the separate model'). The conclusion that exposure to asylum seekers explained intercept differences is not supported by Table 6 (0.047 and 0.022, SE 0.032 and 0.016); internal EU migration is significant only for V215.
[reader note] The sign of the egalitarianism effect on V215 flips from -0.067 alone to -0.284 once migration, closeness and embeddedness are included. This suggests collinearity among 22 country-level predictors (suppression), so the substantive story is fragile.
[reader note] Identification: with the between-level residual variance of V216 fixed at 0.001 and its between-level loading tied to V219's, V216 acts as an anchor with no direct country-covariate effect. Covariate effects on the item intercepts of V215 and V219 are interpreted relative to that anchor. This is the standard MIMIC/DIF anchor problem (Woods 2009; Kopf, Zeileis and Strobl 2015 for anchor selection). The paper's own MI shows V216 also has large modification indices (e.g. 343.152 in Great Britain), so the anchor itself is questionable.
[reader note] The ordinal 5-point items with means such as 1.83 and 1.80 (Table 1) are treated as continuous. Threshold-based noninvariance (Millsap and Yun-Tein 2004) and floor effects can create intercept variance that is then attributed to context.
[reader note] No individual-level covariates are in the measurement model, so differences in country composition (age, education) or in nonresponse and weighting could appear as between-level intercept variance. Design weights of EVS are not mentioned.
[reader note] Correlated residuals (V212-V213, V218-V219, V217-V220) were added after seeing the data; V218-V219 links an item of the social factor with an immigrants item, which bears on the global factor result.
[reader note] Interpretation claims ('internal calibration', 'in the same boat') are post hoc readings of coefficient signs, including a counterintuitive negative egalitarianism effect; they are not tested against probing or cognitive data.
