---
paper_id: poq-nfad029
doi: 10.1093/poq/nfad029
title: Social Media Effects on Public Trust in the European Union
authors: ["Osman Sabri K\u0131ratl\u0131"]
journal: POQ
date: 2023-Fall
source_url: https://europepmc.org/article/PMC/10662665
source_version: publisher version (PMC copy, hybrid open access)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Table 1 is garbled in extraction: coefficients, p-values and model columns are separated and column alignment is partly lost; standard errors are not shown", "Figures 1 and 2 (marginal effects plots) not visible", "Supplementary Material tables A1 to A5 and section A2, A3 not in the text file", "Footnote 6 has a garbled reliability value (alpha=0.72.6)"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Is more frequent social media use, and getting EU information from social media, associated with lower trust in the EU, and is that association stronger in NUTS-2 regions with better broadband or faster mobile internet?

## Setup and estimand
Individual binary outcome (trust in the EU) regressed on social media use, EU information from social media and trust in social media, plus interactions of each with regional broadband availability. Estimands are conditional associations (logit coefficients and average marginal effects), explicitly not causal according to the conclusion. Hypotheses H1a, H1b (main effects) and H2a, H2b, H2c (cross-level interactions).

## Data
Eurobarometer 92.3, fielded 14 November to 13 December 2019, face-to-face interviews with stratified random sampling, public (GESIS ZA7601). Regional broadband availability (percent of households connectable, Eurostat TGS00048, NUTS-2) public; Ookla open data for mobile download speed, first three quarters of 2019, public. Analysis samples between 17,588 and 24,200 respondents depending on model. Replication data stated as available on Harvard Dataverse.

## Methods
Region (NUTS-2) fixed-effects logistic regressions, each interaction model estimated with a demographic-only base specification and a full specification with attitudinal controls (other online sources, traditional media use and info sources, economic perceptions, employment, trust in national government, attachment to Europe). Robust standard errors for heteroscedasticity. No survey weights. Average marginal effects plotted. Robustness: mobile speed replaces broadband. Exploratory principal component and latent class analysis of media use.

## Assumptions (as stated or clearly required)
- Region fixed effects absorb all region-level confounding of the broadband interaction
- Controls capture individual confounding; reverse causality is acknowledged but not addressed
- Self-reported media use is measured adequately
- Linear-in-logit interaction between individual use and regional broadband
- Binary trust item is comparable across countries and languages (implicit)

## Evaluation design
Observational cross-section, hypothesis tests on coefficients and marginal effects, one robustness check with an alternative moderator.

## Key results (with numbers)
- 53 percent of Europeans express trust in the EU; 47.4 percent use social media every day, 29.8 percent trust it; 15.7 percent get EU information from social media
- Regional broadband availability ranges from 70.8 percent to 99.2 percent
- Model A: social media use is negatively associated with EU trust (H1a supported); Info from Soc.Med. is negative but p-value of .307 (H1b not supported)
- Interaction coefficients in the garbled Table 1 include -0.023, -0.034 and -0.038 in base models and -0.023, -0.022 and -0.016 in full models, with p-values 0.005, 0.012 and 0.028 in the full models
- A daily social media user in a region with 99 percent broadband coverage is stated to be 13.8 percent less likely to trust the EU than one in a region with 71 percent coverage
- Mobile speed robustness: Info x speed interaction has p-value of .295
- Pseudo R2 values range from 0.0709 to 0.2886 across models

## Stated limitations
- Cross-sectional data, so causal inference would be erroneous
- Self-reported internet use may be unreliable
- Reverse causality possible
- Region fixed effects prevent estimating the direct effect of broadband

## Stated future work
- Regular updates of the analysis as platforms change (stated as motivation, not a concrete plan)

## Claims and support
Higher social media use is associated with lower EU trust (H1a) | application | Model A, Table 1
Info from social media lowers trust (H1b) | application (not significant) | Model A, p-value of .307
Effects of social media use are stronger in high-broadband regions (H2a, H2b) | application | Table 1 interaction terms, Figures 1 and 2
Trust in social media lowers EU trust more in high-broadband regions (H2c) | application | Table 1, Figure 2 panel C
Results robust to mobile speed as moderator | application | Supplementary table A4
Traditional-only consumers trust more than online-only 'netizens' | application | Supplementary table A5 (not seen)
Results suggest harm of negative discourse and disinformation | argument | Conclusion

## Reader notes
[reader note] Abstract and Results use causal language ('exert detrimental effects', 'each unit increase in social media use leads to lower trust') while the Conclusion says causal inference would be erroneous; the wording is inconsistent.
[reader note] The moderator is measured at NUTS-2 level, so identification of interactions rests on few distinct regional values; robust standard errors are not stated to be clustered by region, and the errors of a region-level moderator interacted with individual variables are typically understated without clustering (Moulton 1990; Cameron and Miller 2015).
[reader note] Survey weights are not used and country sample sizes in Eurobarometer are roughly equal, so pooled quantities such as 53 percent do not describe the EU population; with region fixed effects the interaction estimates are conditional but weights could still matter under heterogeneity.
[reader note] Interaction effects in nonlinear logit models do not equal the coefficient and can change sign over the covariate range (Ai and Norton 2003); marginal-effect plots help, but the 13.8 percent figure mixes percent and probability points and does not specify scale.
[reader note] Models differ in sample size (17,588 to 24,200) because of item missingness in attitudinal controls, so base and full models are not on the same sample and the change in coefficients between them cannot be read as confounding adjustment; the pseudo R2 jump from 0.0709 to 0.2886 is mostly the attitudinal controls (trust in government, attachment).
[reader note] Several hypotheses, several models and an alternative moderator are tested without multiplicity control; some p-values reported (0.028, 0.013) would not survive Holm over the family of interaction tests.
[reader note] Trust-in-EU and trust-in-social-media are binary self-reports in the same interview; common-method correlation and acquiescence could produce the positive association even under no substantive link. Cross-country measurement invariance of the binary trust item is not examined.
[reader note] The reverse-causality concern the author raises is not tested; a sensitivity bound (e.g. Oster 2019 or E-values) or a partial identification statement would quantify how strong confounding has to be.
