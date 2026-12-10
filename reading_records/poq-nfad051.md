---
paper_id: poq-nfad051
doi: 10.1093/poq/nfad051
title: Autocratic Legalism, Partisanship, and Popular Legitimation in Authoritarian Cameroon
authors: ["Natalie Wenzell Letsa", "Yonatan L. Morse"]
journal: POQ
date: 2023-Winter
source_url: https://europepmc.org/article/PMC/10748577
source_version: publisher version via PubMed Central (hybrid open access)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-3 (only captions in text; subgroup means read from prose)", "Supplementary Material sections A, C, F, G, H, I (power analysis, nonrespondent comparison, awareness interaction) not available", "Table 1 is flattened by extraction; column alignment inferred"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Does reminding citizens that a repressive act was carried out by a special legal body (autocratic legalism) change their approval of that repression in an electoral autocracy, and does the effect depend on partisanship (regime, opposition, nonpartisan)?

## Setup and estimand
Two-arm survey experiment embedded in a face-to-face survey. Respondents hear a vignette about an opposition-leaning minister arrested and sentenced to 10 years for alleged embezzlement; the treatment arm is also told the trial was in the Special Criminal Tribunal (SCT). Outcome: binary answer to whether the sentence was appropriate. Estimands: average treatment effect (difference in means) overall and by partisan subgroup (self-reported closeness to a party). Nonpartisans are further split post hoc by trust in the president into ruling-party leaners and opposition leaners.

## Data
Original face-to-face survey of 1,200 respondents, fielded January 20 to February 4, 2021, in four of ten Cameroonian regions (Centre, Littoral, Ouest, Sud). Non-probability, purposively selected enumeration areas to balance partisanship; not nationally representative; systematic house selection with random start. Only 50 percent opted into the experiment; analysis sample 583. Unit: adult respondent (individual). Also Afrobarometer Rounds 5 and 6 used descriptively (public). Access: survey data and supplement said to be in supplementary material (not verified here).

## Methods
Randomized vignette experiment; difference-in-means with standard errors and two-sample t-tests; covariate balance table; subgroup analyses by partisanship and by a dichotomised trust-in-president item; 95 percent confidence intervals in figures; comparison of respondents with nonrespondents to the experiment in the supplement.

## Assumptions (as stated or clearly required)
- Random assignment to treatment and control was implemented as planned and arms are comparable
- Participants who opted into the experiment are informative about effects (selection into the experiment is treated as not strongly strategic)
- Partisanship and trust in the president are measured without classification error and are not affected by treatment
- Respondents answer the sensitive question truthfully
- Independent observations despite clustered sampling by area and double-sampled households
- Dichotomising trust at 'somewhat' versus 'just a little' is a meaningful split for leaner types

## Evaluation design
Single experiment; hypotheses H1 (ruling-party partisans increase support) and H2 (opposition partisans decrease support) are stated a priori; nonpartisan analyses are labelled post hoc and exploratory. Balance checked via Table 1; power for the low-trust nonpartisan effect is argued in the supplement.

## Key results (with numbers)
- Overall ATE on support for the sentence is -0.04 (0.04), p = .378; mean response 0.56 in control and 0.52 in treatment; sample size 583
- Baseline approval across arms: 40.5 percent of opposition partisans, 54.4 percent of nonpartisans, 65.5 percent of regime partisans
- Regime partisans: a 9 percent jump in support under treatment, not statistically significant; opposition partisans show no reaction
- Nonpartisans: support falls by 11 percentage points under treatment, described as bordering on statistical significance
- Trust split of nonpartisans: 235 trusting the president (71 somewhat, 164 a lot) and 179 not trusting (76 just a little, 103 not at all)
- Trusting nonpartisans: 63.9 percent support across arms, versus 65.5 percent for regime partisans; no treatment response
- Distrusting nonpartisans: support drops from 58 percent in control to 33 percent in treatment, versus 46 percent for opposition partisans across arms; reported significant
- Table 1 balance: age difference 2.07 (p = .017) and socioeconomic status difference 0.20 (p = .016) flagged significant; gender 0.06 (p = .874); education 0.27 (p = .080)
- About two-thirds of sample familiar with the SCT; 50 percent opted into the experiment

## Stated limitations
- Non-representative sampling strategy
- Only 50 percent opted into the experiment; respondents more often male, educated, aware of the SCT and less often nonpartisan
- Small subgroup sample sizes limit detection of effects
- Nonpartisan analysis is post hoc; interpretation as anti-establishment is conjecture
- Treatment differs by prior familiarity with the SCT
- Sensitive setting limits candour

## Stated future work
- Collect more data to test the interpretation of nonpartisans inside Cameroon and in other electoral autocracies
- Study how political communication and institutional innovation intersect with different meanings of nonpartisanship

## Claims and support
- Autocratic legalism has no average effect on approval of repression | application | Table 2
- Regime and opposition partisans are not swayed by legal justification | application | Figure 1
- Nonpartisans respond negatively to legalism | application (post hoc) | Figure 2
- Effect concentrated among nonpartisans who distrust the president and is adequately powered | application, argument | Figure 3 and Supplementary section G
- Nonpartisans in autocracies are partly anti-establishmentarian rather than closeted opposition partisans | argument | final sections, partly Afrobarometer Round 6 trust ranking
- Treatment and control are well balanced | application | Table 1

## Reader notes
- [reader note] Nonpartisan counts disagree: the text reports 235 trusting plus 179 distrusting nonpartisans among experiment respondents, while Table 1 lists 125 and 125 nonpartisans in control and treatment and the total analysis sample is 583.
- [reader note] Opposition-partisan support is given as 40.5 percent in one place and as 46 percent in another, both described as across treatment and control; one of them is inconsistent or uses a different subsample.
- [reader note] Table 1 age means 38.1 and 35.4 do not match the printed difference of 2.07, and the text calls the experiment well balanced although age and socioeconomic status differ at p < .05. With seven rows tested, about one rejection is expected by chance, but covariate adjustment would be advisable.
- [reader note] The headline subgroup finding rests on a post hoc split of a split (nonpartisan, then trust dichotomised) with no multiplicity control and no formal test of the interaction; a significant subgroup next to non-significant ones is not evidence of heterogeneity (Gelman and Stern 2006). The nonpartisan effect is described as only bordering on significance, yet the distrusting subgroup is declared significant and powered; a data-driven cutoff inflates such effects (winner's curse).
- [reader note] Nonresponse into the experiment (50 percent) can be differential by arm only if refusal followed the vignette; since the opt-in came before assignment, it changes the estimand to the opt-in population rather than biasing the randomized contrast, but then generalisation is limited. Lee or Manski bounds would not be needed for internal validity, only for external extension.
- [reader note] Clustered area-based sampling and double-sampled households imply dependence; standard errors from simple two-sample t-tests ignore it, and with three partisan groups of about 75 per arm the confidence intervals are wide, so the 'no effect' reading for partisans is an absence of evidence rather than evidence of absence; an equivalence test or minimum detectable effect would be the proper statement.
- [reader note] The outcome is a vignette judgment about a sentence's appropriateness, which conflates support for the legal body, the minister and the punishment; social desirability toward interviewers in an authoritarian setting is untested.
