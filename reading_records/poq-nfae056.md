---
paper_id: poq-nfae056
doi: 10.1093/poq/nfae056
title: Angry Politics: Populism and the Erosion of Political Support during Hard Times
authors: ["Daniel Auer", "Markus Freitag"]
journal: POQ
date: 2024-Winter
source_url: https://osf.io/w43ap/download
source_version: submitted/accepted version on SocArXiv (OSF Preprints), CC BY-NC; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Online Supplement (Tables A.1 to A.9, Figures A.1 to A.4) not in text file", "Figures 1, 4, 5, 6 are plots; point estimates and intervals only partly given in the text", "Treatment pictures in Figure 2 not visible, only the texts"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does threat-induced anger raise populist attitudes and lower political support in general, or only when the threat violates social norms (noxiousness) and the domestic political system is held responsible?

## Setup and estimand
Randomised online survey experiment in Germany with five arms: sunset control and four threats (Ukraine war, Monkeypox, COVID-19, economic crisis). Estimand: anger-mediated effect of each threat arm versus control on standardised populism and five layers of political support, via OLS causal mediation (Imai et al. 2010 product of coefficients, lambda2 times tau3), with fear and enthusiasm as additional mediators.

## Data
Main data: online experiment fielded July 2022 via Kantar, N=2,414 residents of Germany aged 18+, sample drawn to resemble the adult population on age, gender, education; 115 sampled people gave no consent and dropped out; arm sizes 481, 486, 483, 482, 484 (equal assignment probability 0.2). Access: preregistered at osf.io/ntwsa/; microdata availability not stated in the text. Context data: repeated cross-sectional survey, six countries, April 2020 to January 2022, N=24,677, used only for Figure 1; not public as far as the text says.

## Methods
Random assignment to one picture with text; 12-second minimum exposure; open-text keywords to anchor emotion; then anger rating, then outcomes. Three OLS equations (total effect, treatment on mediator, outcome on treatment and mediator) with pretreatment controls (age, gender, education, income situation, health, past COVID-19 infection, Big Five). Outcomes standardised. Noxiousness proxied by treatment effect on anger; responsibility attribution proxied by agreement with 'The current government cannot solve problems'. Robustness: no-controls regressions, dropping fastest and slowest 10%, free-text check for reverse causality.

## Assumptions (as stated or clearly required)
- Randomised assignment balanced on pretreatment covariates
- Sequential ignorability: no confounders of the anger-outcome link after covariate adjustment (stated as untestable)
- Linear additive OLS mediation with no treatment-mediator interaction
- Anger rating is a valid measure of the emotion and fear and enthusiasm are the only other relevant mediators
- Classification of threats as high or low noxiousness and responsibility is correct
- Anger is transient and answers are not affected by the anchoring task

## Evaluation design
Descriptive balance checks (Figure A.2), manipulation checks via anger and responsibility item (Figures 4 and 5), mediation estimates per threat (Figure 6, Tables A.4 to A.7), robustness tables A.8 and A.9. No multiplicity correction and no formal test of differences between threats are reported in the main text. The authors say the preregistered hypotheses do not match verbatim and the tests are exploratory.

## Key results (with numbers)
- Anger prevalence in the six-country survey: about 50 percent at least somewhat angry; 15 percent fairly angry; 11.5 percent very or extremely angry.
- All four threats raise anger versus control; higher for Ukraine war and economic crisis.
- Populist attitudes, anger-mediated effect in SD: Ukraine war 0.060 (insignificant), economic crisis 0.160, Monkeypox 0.073, COVID-19 0.075.
- Political support, mean anger-mediated difference: Ukraine war 0.001 SD lower (largest negative effect -0.041 SD, none of five indicators significant); economic crisis -0.170 (largest -0.215 SD, all highly significant); Monkeypox -0.041 (largest -0.058 SD, mostly insignificant); COVID-19 -0.062 (largest -0.096 SD, significant throughout).
- Raising anger from lowest to highest under the economic crisis arm is associated with roughly 25% increase in the pool of anti-democrats (sample mean about 20%).
- External risk index (Bunde et al. 2023): 78 war, 75 economic crisis, 50 pandemic proxy for Monkeypox, 42 COVID-19.
- 17 respondents or 0.6% of the sample mention politicians, government, democracy in free text.
- Correlation anger and fear 0.514.

## Stated limitations
- Threats differ in many ways; realism requirement prevents homogeneous descriptions
- Presentation and framing affect emotions; study is not conclusive on threat characteristics
- Noxiousness and responsibility are subjective and classified only relatively
- Preregistered hypotheses differ from those stated, so tests are exploratory
- Sequential ignorability for the mediator-outcome link cannot be tested

## Stated future work
- Attention to heterogeneity of threats in further research
- Study the nature of threat-induced emotions in more detail

## Claims and support
Anger raises populist attitudes in every scenario (H1) | application | Figure 6
Responsibility attribution to the domestic political system is the key condition for anger to erode political support (H3) | application | Figure 6, Tables A.4 to A.7
High noxiousness amplifies but does not by itself produce erosion (H2) | application | Figure 6
Anger effect on populism is only mixed with respect to the two threat characteristics | application | Figure 6
Randomisation worked | application | Figure A.2, Table A.2
Results are robust to controls, speeders and dawdlers | application | Tables A.8, A.9
No reverse causality from outcomes to anger | argument | free-text analysis
Threat classes on noxiousness and responsibility are valid | application | Figures 4, 5; external risk index citation

## Reader notes
[reader note] Noxiousness and responsibility are not randomised; each takes only two levels across four threats that also differ in topic, wording, numbers and imagery. The factor effects are confounded with threat identity, and with four threats the comparison has very few degrees of freedom.
[reader note] The mediator (anger) is measured post-treatment and is not randomised. The sequential ignorability assumption is acknowledged as untestable; any unmeasured post-treatment variable (blame, perceived threat severity, other emotions) correlated with anger and outcomes biases the mediation estimate (Imai, Keele, Yamamoto 2010 sensitivity analysis would bound this). No such sensitivity analysis is reported in the text.
[reader note] The responsibility measure (government cannot solve problems) is conceptually close to the outcome (political support), and Figure 5 shows Monkeypox departing from the expected pattern. This weakens the manipulation check and makes classification circular.
[reader note] Six outcomes by four threats with no multiplicity control; conclusions rest on contrasts between significant and insignificant estimates, but a difference between significant and non-significant is not itself significant (Gelman and Stern 2006). No test of equality of mediated effects across threats is given.
[reader note] Arm sizes in Figure 2 sum to 2,416 by my addition, versus N=2,414 stated; the text also says 115 dropped out after assignment, so the analysed N per arm is unclear (derived). Differential post-randomisation attrition by arm is not reported.
[reader note] Sample is a Kantar online quota-type sample, not a probability sample; generalising to the German population and to other times is untested. The text reports only three-way quotas, and no weights are mentioned.
[reader note] The statement that the 'average' political support effect is 0.001 SD lower for the Ukraine war is described as an average over five indicators, which are highly correlated, so the effective number of independent outcomes is small.
[reader note] The roughly 25% increase in anti-democrats is a derived, extrapolated effect from a standardised linear model moving anger from lowest to highest; it is outside the typical range of variation and no calculation is shown.
