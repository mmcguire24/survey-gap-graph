---
paper_id: poq-nfaf041
doi: 10.1093/poq/nfaf041
title: How Can We Size Your Core Issue? Assessing Salience Validity Using Psychophysiology
authors: ["Camille Tremblay-Antoine", "Yannick Dufresne", "Francois Vachon"]
journal: POQ
date: 2025-Fall
source_url: https://europepmc.org/article/PMC/12695045
source_version: publisher version (PMC open access copy of the published version)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-5 (typology, trial sequence, signal dynamics, correlation matrix, CFA loadings) are not in the text; correlation coefficients and loadings per pair were not seen", "Appendices A-E (recruitment email, questionnaire, word table C.1, normalization in D, distributions in E) not in the text", "The CFA-CU equation is garbled in extraction; Table 2 layout is flattened so column assignment to models 1-8 is inferred", "Footnotes 1-5 not visible"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do survey measures of individual issue salience (self-reported importance and concern, forced selection of most or least important issue, response time) converge with physiological measures of emotional arousal (pupil dilation, galvanic skin response) so that they can be treated as indicators of one latent construct?

## Setup and estimand
Five measures of salience per person and issue area are put on a 0 to 1 scale. For each respondent the most and least salient issue area is identified per measure. The quantities are pairwise correlations between measures (convergent validity in a multitrait-multimethod sense), factor loadings of a one-factor model with correlated uniquenesses, and regression coefficients of the physiological score on survey scores. H1: physiological and survey measures are independent measures of one construct. H2: they give similar assessments of salience strength.

## Data
Lab study, 150 volunteers recruited by one email to an institutional mailing list of 53,826 students and staff (first responders who were eligible, stopped at 150); 116 retained after excluding 18 for encoding problems and 16 for poor pupil signal. Fieldwork May 11, 2022 to October 13, 2022, Quebec, 20 CAD incentive. Online survey of 20 questions (4 selection questions on 5 issue areas; 2 rating tasks of 8 issues drawn from 15, 0 to 10 scales; timer). Lab task: 108 words (nine per issue area plus neutral), each shown twice, pupil (Tobii, 300 Hz) and skin conductance (Shimmer3, 120 Hz). Word relevance validated on Mechanical Turk (n = 80). Nonprobability sample; individual data not stated to be released.

## Methods
- Min-max normalization of every measure to 0 (low) to 1 (high salience); issues ranked per person per measure
- Pairwise correlation matrix for each respondent's most and least salient issue; paired plots with linear fit
- Confirmatory factor analysis with correlated uniquenesses (Marsh, Byrne and Craven 1992), first eigenvalue and Cronbach alpha
- Linear mixed-effects models of the physiological score on survey scores, alone and jointly, with sociodemographic controls
- Stimulus control: word length, syllables, phonological uniqueness, book frequency and valence-arousal-dominance lexicon scores compared with neutral words by t-tests

## Assumptions (as stated or clearly required)
- Pupil dilation and skin conductance are valid indicators of emotional arousal tied to issue salience
- All five measures reflect one latent salience construct
- Salience effects appear mainly at high levels, so only the least and most salient issue per person is analysed
- Nonrandom volunteers are acceptable because the same people supply every measure
- Residual dependence within person is handled by the mixed model

## Evaluation design
Within-subject comparison of five measures in a single sample, with random order of survey and lab parts. No simulation, no comparison with external behavioural criterion, no preregistration reported in the text.

## Key results (with numbers)
- In 85.3 percent of cases all measure types identified the same least salient issue for a person, and 89.7 percent the same most salient issue; the rest were settled by majority of three or four measures
- All pairwise correlations positive with p-values smaller than 0.001 (n = 116)
- Factor loadings all above the 0.4 threshold with smallest of 0.7 for response time; first eigenvalue 3.88; Cronbach alpha 0.92
- Mixed models, N = 232: chronometer alone 0.694 (0.042), selection alone 0.684 (0.013), scaling alone 1.111 (0.043), all p = 0.000
- Joint model: selection 0.758 (0.032), chronometer 0.058 with negative sign (p = 0.061), scaling 0.088 with negative sign (p = 0.114); sociodemographics change nothing materially
- Authors conclude selection measure should be prioritized to find the most or least salient issue

## Stated limitations
- Nonrepresentative Canadian volunteer sample
- Only least and most salient issues analysed; generalization to moderately salient issues untested

## Stated future work
- Test whether results hold in other populations
- Test moderately salient issues
- Use word valence, arousal and dominance controls in question wording research

## Claims and support
- Survey and physiological salience measures converge on one construct | application | pairwise correlations, CFA-CU, alpha
- Individuals know which issues trigger the strongest reactions | application | 85.3 percent and 89.7 percent agreement on least and most salient issue
- Selection question is the best survey measure | application | Table 2 model 7
- Nonrandom sample does not affect the comparison between measures | argument | same respondents supply all measures
- Stimulus words are balanced against neutral words | application | Table 1 t-tests with p > 0.05
- Results extend to moderately salient issues | argument | optimism only, stated as untested

## Reader notes
- [reader note] Selection on the extremes: the analysis keeps only each person's most and least salient issue, defined partly by the same measures being correlated. The data are described as clustering near 0 and near 1, so a between-extremes contrast drives the correlation. Correlations of a bimodal 0/1 pair mostly reflect whether both measures put the issue at the same extreme, not graded agreement. A null simulation (independent noise per measure, pick extremes by majority) would show how much correlation this procedure produces by itself.
- [reader note] Circularity: when measures disagree, the extreme issue is picked by majority of the very measures then correlated. This inflates agreement relative to a fixed, independent criterion.
- [reader note] A one-factor CFA with five indicators and 'correlated uniquenesses' is not a multitrait-multimethod design: with one trait there is no method factor to replace, and freeing uniquenesses between measures that share a method (pupil and skin conductance; response time and selection on one screen) is not identified without constraints. The text does not say which uniquenesses were freed or give fit indices (CFI, RMSEA).
- [reader note] Alpha of 0.92 and eigenvalue 3.88 are computed on pooled extreme-issue scores and indicate a common first component, not unidimensionality or validity; alpha does not test dimensionality (Sijtsma 2009). The same data are pooled across persons, ignoring clustering of two observations per person (N = 232 from 116 respondents).
- [reader note] Table 2 reports a scaling coefficient of 1.111 for variables said to be standardized or on a 0 to 1 scale; a slope above 1 with R-type interpretation is odd and needs explanation. Standard errors differ widely across models for the same predictor (selection 0.013 versus 0.032), and p = 0.000 is printed instead of p < 0.001. The text says model 7 coefficients are negative 'and close to zero' while stating p-values of 0.061 and 0.114; the joint-model pattern (negative signs when collinear) signals multicollinearity, so the claim that survey measures are individually valid conflicts with the joint result.
- [reader note] Table 1 uses non-significant t-tests with nine words per group as evidence of balance. Absence of significance with n = 9 versus 9 has little power; equivalence testing (TOST, Lakens 2017) is the appropriate tool. Five groups by seven characteristics is 35 tests with no multiplicity statement, though only non-significance is wanted here.
- [reader note] The survey rated eight of 15 issues per person, so a person's most salient issue area may not have been rated at all; how the scaling score was aggregated to five areas and handled when missing is unclear. Response time is measured on the selection screens, whose answer is also the selection measure, so these two are not independent measures.
- [reader note] The argument that nonrandom volunteers do not matter for comparing measures holds for within-person agreement only if the validity coefficient is homogeneous. Volunteers from a student and staff list with a screen-out for anxiety may have less variation in arousal; restricted range or higher engagement shifts correlations (range restriction, Thorndike 1949). Claims about 'individuals' in general are not supported.
- [reader note] Several cognitive-mechanism statements (attention keeps eyes fixed, arousal equals salience) are asserted from literature; pupil dilation also reflects cognitive effort, and word-level arousal was controlled across categories, which may remove the very variation that issue salience produces. There is no criterion outside both families of measures (vote choice, behaviour). Sample size and effects have no uncertainty intervals other than p-values.
