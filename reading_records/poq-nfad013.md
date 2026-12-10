---
paper_id: poq-nfad013
doi: 10.1093/poq/nfad013
title: Truth and Bias, Left and Right: Testing Ideological Asymmetries with a Realistic News Supply
authors: ["Bernhard Clemm von Hohenberg"]
journal: POQ
date: 2023-Summer
source_url: https://europepmc.org/article/PMC/10371040
source_version: published version (PMC open access copy)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary material (sections B-I: exclusion criteria, pre-test, balancing, robustness) not in text file", "figures 1-5 not visible; only captions and in-text descriptions", "table 1 extracted as a flat list; column alignment inferred"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do liberals and conservatives differ in truth discernment (telling true from false news) and in bias (crediting ideologically congruent news more), and do they differ in an interaction of the two, when the news items shown are a random sample of a defined population of political news rather than a hand-picked balanced set?

## Setup and estimand
Target population: all falsifiable political news, true and false, as supplied in the real world. Estimands: ideological gradient of the effect of item truth on belief (RQ1), of item-subject congruence on belief (RQ2), and their three-way interaction (RQ3). Respondents rate 8 randomly drawn items of 80 on a 0-6 accuracy scale; unit of analysis is the subject-item encounter.

## Data
- News collection 1: Google News API (newsapi.org) items from US sources, 1 October 2019 to 31 May 2020, 775,282 items (public API, collected by author)
- News collection 2: fact-check archives of Snopes, PolitiFact, Truth or Fiction, 710 items labelled completely true or completely false, same period
- Sampled stimuli: 80 items (40 per collection); 31 false, 49 true
- Pre-test of ideological valence: 200 raters on MTurk and 185 on Prolific, opt-in, each rating 10 items, June 19 to 30, 2020
- Main survey: Dynata online panel, quota sample, US adults, June 19 to 30, 2020, n = 1,393 after dropping speeders and dropouts; 8 items each; quotas on gender, age, education, partisanship; weights on age, gender, education (anesrake)
- Access: supplementary material and pre-registration (egap.org/registration/6720) public; raw data availability not stated in the text

## Methods
Iterative random sampling without replacement from each collection with exclusion of out-of-scope items (opinion, non-political) and resampling of the excluded number until 40 per collection. Truth of Google News items verified by the author. Valence from pre-test averages (consistency item; favorability item as robustness). OLS of belief on ideology interacted with truth and/or congruence, weighted, standard errors clustered by subject and item (R lfe). Covariate-interaction checks, ex post balancing by random subsets, and a 200-draw subsampling simulation of selective exposure. Reanalysis of Pennycook and Rand (2019) Study 2 by 500 random subsamples of 16 of 24 headlines.

## Assumptions (as stated or clearly required)
- Google News plus three fact-checker archives approximate the population of political news
- Fact-checkers' selection of items is not ideologically biased
- Pre-test raters' valence ratings transfer to the main sample
- Quota sample with weights on age, gender, education represents US adults for these relations
- Belief rating of true/false reflects discernment; congruence is defined from subject ideology and item valence
- Linear ideology gradient

## Evaluation design
Pre-registered observational comparison across ideology within one survey with randomly assigned items per respondent; no ground truth for the population targeted. Sensitivity checks reported only in supplement (partisanship instead of ideology, continuous congruence, favorability valence, including dropouts). Simulation of selective exposure by subsampling encounters.

## Key results (with numbers)
- Reanalysis of Pennycook and Rand: in only 49.2 percent of subsamples did Democrats show significantly better truth discernment
- 775,282 Google News items and 710 fact-checked items; 80 sampled, 31 false and 49 true; false items valence 0.52 units more conservative than true items
- Table 1 RQ1: news item truth 0.86 (SE = 0.10); ideology*truth negative with printed (SE = 0.10, p = .001); 10,431 observations, R2 0.05
- Predicted truth discernment 1.13 for extremely liberal and 0.6 for extremely conservative
- Table 1 RQ2: ideology*congruence negative (SE = 0.06, p = .019), 7,234 observations
- Table 1 RQ3: ideology*truth -0.11 (SE = 0.06, p = .053); three-way interaction 0.10 (SE = 0.11, p = .361)
- Selective exposure simulation (200 draws): discernment for most liberal 1.05 versus 1.13, most conservative 0.58 versus 0.6; liberals see 13.75 false items, conservatives 25
- Correlates of conservatism: media trust r = −0.32, digital literacy r = −0.11, age r = 0.2; cognitive reflection not correlated

## Stated limitations
- Fact-checker archives are small and not comprehensive; their selection is a black box
- Collections include out-of-scope items and omit much misinformation
- Low temporal validity: snapshot of 2019-2020
- Does not model individual demand or selective exposure; simulation is only suggestive
- Under-powered for small three-way interactions
- Mechanisms (need for closure, cognitive reflection) not uncovered

## Stated future work
- Sample from lists of untrustworthy sites or RSS feeds to cover the misinformation universe
- Designs reflecting individual news diets
- Test the possibility that liberal bias is greater for false than true news

## Claims and support
- Conservatives are less truth-discerning than liberals | application | Table 1 RQ1, Figure 3
- Liberals show greater bias than conservatives | application | Table 1 RQ2, Figure 4
- No significant three-way interaction | application | Table 1 RQ3; supplement G
- Results from hand-picked balanced stimuli are unstable across item subsamples | simulation | Figure 1 reanalysis
- Asymmetries shrink under ex post balancing on valence | application | supplement H (not seen)
- Liberal advantage persists under simulated selective exposure | simulation | Figure 5
- The 80 items represent the population of political news | argument | data section; sampling procedure

## Reader notes
- [reader note] Table 1 RQ1: the negative ideology*truth coefficient with SE = 0.10 cannot give p = .001; likely a typo in the SE (the predicted discernment gap 1.13 versus 0.6 across the scale implies a much smaller SE). Reporting inconsistency.
- [reader note] The text gives n = 11,125 encounters, but Table 1 reports 10,431 and 7,234 observations; the drop for RQ2 and RQ3 (presumably neutral-valence items) is not explained in the text. Also 1,393 subjects times 8 items is more than 11,125.
- [reader note] The sampling frame is two non-probability collections, with iterative exclusion-and-resample, so item inclusion probabilities are unknown; the 'random sample of the population of news' is a sample of a frame, with coverage error not quantified. Items are 49 true (40 Google News, 9 fact-checked) versus 31 false from fact-checkers only: truth is confounded with source, and source with topic and style.
- [reader note] Item-level random effects: with 80 items, clustering by item with few clusters gives unreliable sandwich SEs; two-way clustering needs a small-cluster correction (e.g. Cameron-Gelbach-Miller, wild bootstrap).
- [reader note] Congruence is computed from subject ideology and item valence, hence it is a deterministic function of both; ideology*congruence is not separately identified from ideology*valence without care. Valence is rated by opt-in raters and treated as error-free; averaging of 10-item ratings gives measurement error in item valence that attenuates the congruence effect.
- [reader note] The 'bias' estimate pools belief level and does not separate response style on a 0-6 scale from belief; ordinal Likert scale treated as cardinal.
- [reader note] Several tests across RQs and covariate checks (supplement F) with no multiplicity control; RQ3 interaction p = .053 and the p = .019 result are borderline.
- [reader note] The selective exposure simulation resamples encounters in a way that fixes 10 cross-cutting items; it is a reweighting, with no uncertainty from the 80-item sample; variability across the 200 draws is Monte Carlo variability only, not sampling uncertainty.
- [reader note] The 49.2 percent figure is rejection frequency of subsamples that share the same respondents, so the subsamples are strongly dependent; it measures stimulus sensitivity, but a 16-of-24 subsample also reduces the information on items; the statement that power is unaffected is questionable.
