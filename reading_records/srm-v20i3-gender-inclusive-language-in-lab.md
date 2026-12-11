---
paper_id: srm-v20i3-gender-inclusive-language-in-lab
doi: 10.18148/srm/2026.v20i3.8554
title: Gender-Inclusive Language in Labour Markets: Lessons From a Digital Field Experiment
authors: ["Anica Waldendorf", "Klarita G\u00ebrxhani", "Arnout van de Rijt"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8554/7971
source_version: publisher version, open access (diamond), CC BY 4.0
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-7 (only axis labels extracted)", "appendices 1-9 and supplementary material (power calculation, descriptives by gender, full test statistics, open comments, materials)", "pre-registration page"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does advertising a maths task on a crowdworking platform with a gender-star inclusive noun (instead of the generic masculine) raise the share of women who sign up (RQ1) and women's performance after sign-up (RQ2a, RQ2b)? A second aim is to reflect on design features of digital field experiments that may explain a null.

## Setup and estimand
2x2 factorial design: the language of the task advertisement (inclusive gender star vs generic masculine) and of the task description/instructions (same two levels). Estimands: difference in the share of women among participants by advertisement language (H1); difference in mean performance score (0-8 correct answers) by language, separately for women and men, for the advertisement (H2a, H2b) and for the description (H3a, H3b). Advertisement arms alternated in four daily time blocks per language; description arms were randomised within block in Qualtrics. Performance is observed only for those who signed up.

## Data
Original field experiment on Prolific, Germany and Italy pooled, 14th June 2023 to 27th June 2023 (10 weekdays). 1321 participants (569 women, 731 men, 21 non-binary excluded), analysis n = 1300; Germany n = 476, Italy n = 824. Outcome: sign-up (share of women among participants) and number of eight maths problems solved. Replication package stated to be available; access level public (as stated, not checked).

## Methods
Two-tailed proportion (chi-square) test for H1; two-tailed independent-samples t-tests for H2 and H3 within gender; exploratory OLS with advertisement x description interaction by gender; separate analyses by country. Pre-registered at OSF. Attention check flagged but did not exclude.

## Assumptions (as stated or clearly required)
- Availability of women and men on the platform is balanced across time blocks (stated, appendix)
- Participants are not irritated by mixed use of inclusive and masculine forms across advertisement and description
- Alternating time blocks make arms comparable (no day or time-of-day confounding)
- Maths task is perceived as male-typed (not measured)
- Performance is comparable across arms despite possible selection into the study by maths affinity

## Evaluation design
Pre-registered hypothesis tests plus exploratory interaction and country subgroup analyses; confidence intervals reported for the German subgroup; the authors then qualitatively discuss six design features (tight market, low stakes, no task stereotype, power, two countries, self-selection).

## Key results (with numbers)
- Target sample size was 2000; achieved 1321 participants (1300 women and men).
- H1: share of women was 44% under the inclusive advertisement and 44% under the masculine one (χ2(1, N = 1300) = 0.016, p = 0.9).
- H2a: women's performance M = 3.3, SD = 1.56 (inclusive) vs M = 3.51, SD = 1.55 (masculine), t(567) = 1.61, p = 0.11.
- H2b: men M = 4.3, SD = 1.84 vs M = 4.36, SD = 1.74, t(729) = 0.42, p = 0.67.
- H3a: women M = 3.33, SD = 1.57 (inclusive description) vs M = 3.49, SD = 1.54, t(566) = 1.24, p = 0.22.
- H3b: men M = 4.28, SD = 1.69 vs M = 4.38, SD = 1.89, t(722) = 0.76, p = 0.44.
- Interaction OLS, women: R2 = 0.011, F(3, 565) = 2.09, p = 0.10; interaction β = –0.40, p = 0.13. Men: R2 = 0.001, F(3, 727) = 0.356, p = 0.79; interaction β = –0.14, p = 0.60.
- Germany only, women, advertisement: inclusive M = 3.34, SD = 1.65 vs masculine M = 3.89, SD = 1.62, t (186.46) = 2.33, p = 0.02, which the authors call unreliable; no other country or gender subgroup was significant.
- Participation rates 34% (Italy) and 23% (Germany).

## Stated limitations
- Sample below target power (1321 vs 2000); Germany subgroup small (189 women, 287 men)
- Self-selection into a voluntary study on maths affinity
- Different operationalisation of the gender star in German and Italian
- Maths task stereotypicality not measured; low stakes; tight labour market
- Post-treatment measure of own GIL use

## Stated future work
- Two-step design in which recruited participants choose among tasks varying in stereotypicality and language, making selection observable
- Field experiment in compulsory testing (schools, universities) to remove selection
- Test the tight-market conjecture in slack labour markets

## Claims and support
- No effect of inclusive language on the share of women signing up | application | chi-square test, Fig. 2
- No effect on women's or men's performance | application | t-tests H2-H3
- Tight labour market attenuates gendered participation and expectations | argument | Section 8.1, not tested
- Self-selection makes performance test conservative | argument | Section 8.6, not tested
- Null results are not explained by one country | application | Section 6.2 (German women difference reported as unreliable)
- Attitudinal effects need not translate into behaviour | citation | discussion

## Reader notes
- [reader note] Non-significance is read as support for H2b and H3b (equal performance) and as a null for H1. With n = 1300 and no equivalence test or minimum detectable effect, the nulls are informative only with stated power; the achieved power is not reported in the text. A TOST or MDE statement is needed.
- [reader note] The sign-up outcome is the share of women among participants, not a sign-up rate among exposed women. Exposure counts (impressions, clicks) by arm and gender are not reported, so H1 depends on the assumption of balanced availability across alternating blocks.
- [reader note] Advertisement arms are assigned by time block, not by individual randomisation, so assignment is clustered by block; t-tests treat individuals as independent. Block-level variance (cluster-robust or randomisation inference on blocks) could change the p-values. Only the description arm is individually randomised.
- [reader note] Performance is observed only after sign-up, and the advertisement may change who signs up. The advertisement effect on performance is therefore a post-selection contrast; principal stratification or Lee (2009) bounds would be the standard remedy. The authors argue qualitatively that this is conservative but do not show it.
- [reader note] The 'surprising' German result (p = 0.02) is one of several subgroup tests (two countries, two genders, two treatments) without multiplicity correction. The text calls it unreliable because the confidence intervals overlap; overlapping 95% intervals do not imply a non-significant difference, so that argument is not valid, though the multiplicity point stands.
- [reader note] Reported subgroup sizes are consistent: 189 + 287 = 476, 92 + 97 = 189, and Italy 824 + Germany 476 = 1300. The abstract refers to a 'crowdfunding platform' while the body says crowdworking: a reporting slip.
- [reader note] Mixed exposure (inclusive advertisement with masculine description) means the two factors are not independent treatments to participants who see both; the interaction model has low power (women interaction p = 0.13) and the main-effect coefficients in an interaction model are conditional effects, not average effects, so the quoted 'main effects' are not comparable with the t-tests.
- [reader note] Reported GIL use measured after treatment is described as 44% vs 41% (a small difference) and cannot be used as a manipulation check.
