---
paper_id: ssr-ssresearch-2026-103421
doi: 10.1016/j.ssresearch.2026.103421
title: Gender gaps in leisure association participation among children of immigrants: Cultural legacies, parental socialization, and peer contexts
authors: ["Anders Bastrup J\u00f8rgensen", "Frank van Tubergen", "Hans-Peter Y. Qvist"]
journal: Social Science Research
date: 2026-11
source_url: https://osf.io/5bvqz/download
source_version: author submitted preprint (SocArXiv/OSF, dated 10 September 2025, CC BY-NC-ND); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-6 (only captions and text descriptions seen)", "Supplementary material (Tables A1-A3, B1-B2, D1, E1-E3, F1, G1, Figures B1, D1, F1) not in text file", "Regression equations garbled in extraction; read from surrounding text", "Mediation numbers for medium vs low tercile (Figure 4 panel A) not in text"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Do gender gaps in participation in leisure associations (sports, music, drama clubs) widen among children of immigrants from gender-traditional origin countries, and how much of this is carried by parental gender values and by the gender values of school peers?

## Setup and estimand
Association between child gender and regular participation in leisure associations, by tercile of origin-country gender traditionalism, parental gender values and peer-environment gender values. Mediation estimand: share of the high-versus-low origin-country difference in girls' participation that runs through parental gender values. Descriptive and mediation-type association estimands; the paper uses cautiously causal language ('shape', 'influence').

## Data
CILS4EU wave 1 (2010/2011 school year, ages 14-15, England, Germany, Netherlands, Sweden), school-based sample with oversampling of schools with many immigrants, parents also interviewed. Analytic sample 17,911 respondents, of whom 7,084 are children of immigrants (3,540 immigrant girls). V-Dem women civil society participation index averaged 1990-2010 for 144 origin countries, tercile-coded; HDI averaged over 1990, 2000, 2010. Access: CILS4EU scientific-use file (registered access), V-Dem public.

## Methods
Linear probability models with gender interactions, destination-country fixed effects, controls for origin-country HDI; predicted probabilities and gender contrasts. Parents' gender values: additive scale of eight items (Cronbach's alpha = 0.78), range 0 to 10. Peer environment: mean parental scale in the child's school track, also tercile-coded. Mediation via Stata mediate, estimated separately by child gender, with robustness via regression-with-residuals (rwrmed) and a German-only complete-case version. Multiple imputation by chained equations; robust standard errors clustered at origin-country level. Bonferroni-adjusted pairwise comparisons of group means in supplementary section C.

## Assumptions (as stated or clearly required)
- Origin-country index (expert-coded national level) captures the gender culture that parents transmit
- Parental gender values are measured without differential error and reflect values at the time of socialization
- Sequential ignorability for the mediator (parental values) given origin-country HDI and destination fixed effects; individual controls X omitted from main mediation to avoid overcontrol
- Parental nonresponse ignorable given the imputation model (MAR)
- Peer mean of parents' values in the school track is a valid proxy for peer norms
- Linear probability model adequately approximates participation probabilities

## Evaluation design
Six-step observational analysis of H1a, H1b, H2, H3a, H3b with predicted probabilities, 95% confidence intervals, nonlinearity checks with quadratic terms, and three robustness variants of the mediation analysis.

## Key results (with numbers)
- Natives: girls and boys participate at similar rates (up to 70%).
- Immigrant boys: 63 to 65% regardless of origin-country gender traditionalism.
- Immigrant girls from low-traditionalism countries: 55 percent, gap around 10 percentage points; from high-traditionalism countries: 32 percent, gap of 31 percentage points.
- Parents' mean gender values: natives 3.2, immigrants from high-traditionalism countries 6.0, low 4.0, medium 5.2.
- Mediation: girls from high-traditionalism countries are 18.1 percentage points less likely to participate than from low; difference reduced to 11.6 percentage points once parents' gender values are accounted for; about 35 percent mediated. Robustness: around 35% with X added, 41% with regression-with-residuals, around 46% in the German sample without imputation.
- Table 1 (immigrant girls, N = 3,540): parents' gender values negative, 3.8 (0.7) in Model 1 and 2.6 (0.7) in Model 2; highly traditional peer environment 30.5 (5.4) and 20.0 (5.7), both negative; interaction parents x highly traditional PE 1.7 (0.9) and 1.3 (1.0), not significant, so effects read as additive.

## Stated limitations
- Immigrant selectivity and change in parents' values before or after migration not modelled
- Community-level in-group pressures (the unexplained part of the legacy effect) not measured
- Type and ethnic or gender composition of associations not considered
- Sparse data at the high end of the peer-values scale

## Stated future work
- Study selectivity and assimilation of parents' gender values
- Measure community-level normative pressures
- Examine how gender-conservative socialization shapes which types of associations children join

## Claims and support
Gender gaps wider among immigrant youth, especially from traditional origins (H1a) | application | Figure 1, Table B1
More traditional parental values widen the gap (H1b) | application | Figure 3
Parental values partially but not fully mediate the origin-country effect | application | Figure 4, Tables E1-E3
Traditional peer environment lowers girls' participation (H3a) | application | Figure 5, Table 1
Peer environment does not moderate parental effect; influences additive (H3b rejected) | application | Table 1
Underrepresentation of minority groups in associations is driven by girls, not boys | argument | Conclusion
Unexplained mediation share reflects in-group community pressure | argument | Discussion, not measured

## Reader notes
[reader note] The mediation share (about 35 percent) is read off a total of 18.1 and a direct effect of 11.6 percentage points; sequential ignorability for parental values is untestable and parental values plausibly share unmeasured causes with girls' participation (family religiosity, class), so the share is an association decomposition, not an identified causal share. A sensitivity analysis (Imai, Keele and Yamamoto 2010; VanderWeele E-value) is missing.
[reader note] Parental gender values are an eight-item scale with alpha = 0.78; measurement error in the mediator attenuates the indirect share and inflates the direct share, so the 'only partial mediation' conclusion (H2) is partly mechanical. The 'unexplained' remainder is also attributed to community pressure without any measure of it.
[reader note] Standard errors are clustered on origin country while sampling is by school and class; with a school-based clustered design with oversampling, the paper does not state use of design weights or school-level clustering. Clustering on 144 countries with tercile contrasts needs a check on small-cluster behaviour (wild cluster bootstrap), and peer-environment effects are identified from school-track level variation, so school clustering matters most there.
[reader note] The peer measure is the school-track mean of parents' reports, which are missing for many respondents (parental unit nonresponse high outside Germany) and includes the child's own parent. Missingness of the school mean is in effect imputed. Mechanical overlap with parental values and measurement error in a mean from few parents per track both bias the interaction test.
[reader note] H3b is rejected on interaction terms of 1.7 (0.9) and 1.3 (1.0); these are about as large as the main parental effect and imprecise, so 'additive rather than reinforcing' is a failure to reject, not equivalence. No power calculation or TOST is given; no multiplicity control across five hypotheses and many contrasts apart from Bonferroni for group means.
[reader note] Reporting: the abstract gives N approximately 18,000 and the Figure 2 caption N = 17,911 including natives, while Figures 3 and 5 use 7,084 and the girls' subsample 3,540; the multiple-imputation m is not stated, and the text extraction shows 'about 3 5 percent' for the mediation share (garbled), later stated as around 35%. Figure 1 prints the 31-point gap for girls at 32 percent, implying boys near 63 percent, consistent with the 63 to 65% boy range.
[reader note] Binary outcome modelled by linear probability with interactions and tercile-coded country index; the index is expert-coded and its comparability across origin countries is assumed (the WVS alternative dropped to 88 countries). Selection of migrants into destination countries and out-migration of the traditional-values families are untreated.
