---
paper_id: poq-nfaf001
doi: 10.1093/poq/nfaf001
title: Different Standards: Observing Variation in Citizens' Respect-Based Norms for Mediated Political Communication
authors: ["Emma Turkenburg", "Ine Goovaerts", "Sofie Marien"]
journal: POQ
date: 2025-Spring
source_url: https://repository.uantwerpen.be/docman/irua/9cb569motoMb6
source_version: submitted version (author manuscript), institutional repository; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material sections A-F (item wording, descriptives, factor analyses, robustness, per-norm results) not available", "Figures 1-4 are only seen through captions", "Table 1 text appears misaligned between norm labels and item wordings"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do Belgian citizens differ in how strongly they support respect-based norms for politicians' mediated communication, who supports them more, and does norm support moderate the link between perceived norm violations and four political outcomes?

## Setup and estimand
Norm support (composite of agreement items, reverse-coded so higher means stronger support) is regressed on sociodemographics and political attitudes (RQ1, H1a-c). Four standardized outcomes (affect thermometer, political trust, political talk, information seeking) are regressed on perceived disrespect, norm support and their product (H2). Targets are regression coefficients and average marginal effects of perceived disrespect at chosen levels of norm support; no causal claim intended.

## Data
Cross-sectional online survey by the RepResent consortium through Kantar TNS panel, May 20-June 14, 2021, N completed 2,030, Belgium (Dutch and French versions, half each region). Stratified random draw from a self-registered panel with quotas on age, gender and education. Analytic N between 1,582 and 1,739 after listwise deletion. Replication data on OSF (public).

## Methods
Exploratory factor analysis of nine norm items; seven-item composites; Cronbach alpha; OLS with region and ideology controls; unweighted complete-case analysis with don't know treated as missing; standardized variables; interaction terms with AMEs at -2SD to +2SD; reruns with extra controls and per norm.

## Assumptions (as stated or clearly required)
- Quota panel respondents represent the Belgian population closely enough for unweighted regression
- Composite scale measures one construct and is comparable across Dutch and French versions
- Self-reports of norm support and perceived disrespect are accurate and independent of each other
- Linear additive OLS model correctly specified, including for ordinal outcomes
- Dropping don't know answers is ignorable
- Cross-sectional associations only; no causal reading

## Evaluation design
Hypothesis tests of regression coefficients and of the interaction term at conventional levels, followed by AMEs at several moderator values; robustness checks with added controls (political interest, exposure to political discussion) and per-norm analyses reported only in supplement.

## Key results (with numbers)
- Composite norm support M=4.529, SD=1.281, skew -0.359; perceived disrespect M=5.346 in text (5.345 in figure caption), SD=1.143
- Alpha for seven norm items 0.802; Spearman-Brown for the two dropped items 0.527
- Women 4.619 vs men 4.424; lower education 4.398, intermediate 4.460, higher 4.642
- Table 3 (N 1,739, R2 0.132): women B=0.104, p=0.079; lower education -0.215 (p=0.006); intermediate -0.205 (p=0.002); cynicism 0.277; populist -0.162; polarized -0.193; ideology -0.104; age -0.002 (p=0.402)
- Affect thermometer: interaction 0.002 (p=0.907); AME -0.256 at -2SD and -0.246 at +2SD
- Political trust: interaction 0.043 (p=0.043); AME -0.239 at -2SD, -0.111 at +1SD, -0.068 at +2SD (p=0.106)
- Political talk: interaction 0.018 (p=0.426)
- Information seeking: interaction -0.039 (p=0.076); AME -0.05 (p=0.055) at the mean, -0.089 at +1SD (p=0.002), -0.127 at +2SD (p=0.004)
- With extra controls the information-seeking interaction has p=0.025

## Stated limitations
- Composite hides differences between individual norms
- Cross-sectional data cannot support causal conclusions; reverse direction possible
- Single country; patterns may not generalize; levels of support not the aim

## Stated future work
- Analyse individual norms separately
- Experimental or longitudinal designs that manipulate violations and norm support
- Cross-national designs and other personality, issue and venue factors

## Claims and support
- Norm support varies substantially across citizens | application | figure 1a, table 3
- Higher education, populist and polarized attitudes relate to norm support (education positive, populism and polarization negative) | application | table 3
- Cynics support norms more, contrary to H1a | application | table 3
- Norm support moderates disrespect effect on information seeking | application | table 5, marginal p=0.076
- Norm support moderates effects for several individual norms | none | supplement F only, not shown
- Norm support may explain conditional effects of norm violations in the literature | argument | discussion

## Reader notes
[reader note] The moderation conclusion rests on 4 composite interactions plus unreported per-norm interactions (nine norms times four outcomes, roughly 36 further tests); no multiplicity control (Benjamini-Hochberg or Holm) is applied, and the single interaction at p=0.076 is called marginally significant. The p=0.043 trust interaction is the only one below 0.05 and runs against H2.
[reader note] Table 1 labels do not match item wordings (for example 'No interruptions' paired with a one-liner statement, 'Engaging with other standpoints' paired with comprehensible language), and the text calls items six and seven 'understandable' and 'no simplifications', which in the table text are items 4 and 7. It is unclear which items were dropped from the composite.
[reader note] Reporting problems: men's SD printed as 0.271 against 1.281 for women and overall; gender shares 47.6 and 51.9 percent; p<0.000 and p>0.000 printed; perceived disrespect mean 5.346 vs 5.345; 'marginally significant' used for p=0.079 and 0.076.
[reader note] The seven-item composite mixes content (truth, politeness, interruption, digression, justification) with a different scale direction for the dropped items; the factor split is plausibly a method (wording-direction) artifact, and acquiescence bias in agree-scale items can create spurious correlations between norm support and perceived disrespect.
[reader note] Measurement invariance across Dutch and French versions is not tested although region is a control and language differs; an additive region dummy does not absorb loading differences (see Davidov et al. on invariance in cross-national scales).
[reader note] Unweighted regression on a quota panel with listwise deletion (derived: 2,030 vs 1,739 retained in table 3) assumes MAR given the covariates; don't know may correlate with low norm support. Weighted or multiply imputed results are not shown.
[reader note] Standard errors presumably conventional; heteroskedasticity-robust errors are not stated, and the political talk outcome is an ordinal 7-category item treated as interval after standardization. AMEs at plus or minus 2SD extrapolate to sparse regions (norm support skew -0.359).
[reader note] Same-respondent self-reports of both exposure (perceived disrespect) and moderator invite common-method variance, and perceived disrespect is itself an endogenous perception shaped by trust and norm standards (reverse causation acknowledged by the authors). A Cronbach alpha of 0.802 does not establish unidimensionality (Sijtsma 2009).
