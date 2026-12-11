---
paper_id: srm-v20i3-dealing-with-inconclusive-findin
doi: 10.18148/srm/2026.v20i3.8543
title: Dealing With Inconclusive Findings in Survey Research: The Case of Plain-Language Question Comprehensibility
authors: ["Tanja Kunz", "Tobias Gummer", "Cornelia Neuert"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8543/7955
source_version: publisher version (diamond open access, CC BY)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary material (Tables A1, A2, Figures A1-A4) not in text file", "Figures 1 and 2 (design diagrams) and Figures 3 and 4 only partly legible as extracted numbers; per-item labels of Fig. 3 percentages not reliably alignable", "Table 1 flattened by extraction; superscripts read from layout and may be misaligned for a few cells", "No standard deviations, test statistics or cell sizes are printed, so tests cannot be checked from the text"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does translating survey questions into plain language (PL) raise comprehensibility and response quality in web surveys relative to standard language (SL)? When the first experiment gives null or contrary results, can a follow-up with experts show whether participants, stimuli or measures are to blame?

## Setup and estimand
Study I: between-subjects randomized experiment, PL versus SL, with each respondent seeing one of three blocks of five items (15 items). Estimands are item-level contrasts between arms in item means, item nonresponse, extreme and midpoint responding shares, response time and a comprehensibility index (mean of three 7-point probes: words and terms, sentence structure, content). Study II keeps the same stimuli and asks 27 survey experts to rate comprehensibility (random assignment to SL or PL, 10 of 15 items), to rate pairwise comparability of five item pairs, and to say which version is more understandable.

## Data
Study I: web survey in Germany, December 2022, nonprobability online access panel with quotas for gender, age and education based on the 2021 Microcensus; 5661 invited, 4353 began, 907 screened out, 3256 completed, 190 break-offs; ages 18-69; 49% female, mean age 46, 41% higher education entrance qualification. Study II: 27 survey experts recruited purposively from the authors' institute contacts, August/September 2024, all invited participated, 18 female and nine male. Anonymized data in the GESIS Data Archive (public access, doi 10.7802/3048).

## Methods
Item-by-item web presentation; PL translations by a professional PL organization adopted unmodified; items classified by the authors as moderate or large changes; satisficing indicators (item nonresponse, extreme, midpoint, response time with exclusion of values more than two standard deviations above the group mean); closed-ended web probing; item-wise significance tests at p <= 0.05 with no stated test or correction; expert review.

## Assumptions (as stated or clearly required)
- Random assignment to language version and block produces comparable arms
- A non-significant difference in comprehensibility ratings means the versions are equally comprehensible
- PL and SL versions measure the same construct (checked only through expert ratings)
- Probe ratings are a valid measure of comprehension, in Study I and for experts
- Better comprehensibility should lead to better response quality (satisficing theory)
- Item-level tests are read separately, without a family-wise error rule

## Evaluation design
Two-step logic: Study I tests the expected effects. Study II holds stimuli fixed and changes the participants (experts) and the measure (pairwise comparison, comparability rating), so that remaining explanations point to the stimuli. Pairwise parts use subsamples of n = 9 experts per item block.

## Key results (with numbers)
Study I: 12 of 15 items differed significantly in item means. Item nonresponse was very low and did not differ. SL had higher extreme responding for seven of 15 items, PL for two. PL had higher midpoint responding for 12 items. Response times differed for 10 items, with PL longer. Comprehensibility was very high for both versions (for example item i1 6.4 SL against 6.5 PL), and for 11 of 15 items almost identical; three items (i3, i7, i12) were slightly higher in SL and one (i5) in PL. Study II Part I: no significant difference for 12 of 15 items; three items differed (two for PL: i4 and i10; one for SL: i3). Part III: for four items (i2, i4, i10, i14) most experts found PL more comprehensible, for two items (i1, i3) SL. Part II: comparability means ranged from 3.6 to 5.6, standard deviations about 1.2-1.7, up to 2.4 for i11-i13. Authors conclude that the PL translations did not produce meaningful comprehensibility differences, so the stimuli rather than participants or measure explain the null.

## Stated limitations
- Subsamples of experts in Parts II and III are very small (n = 9)
- Translations were not briefed, reviewed, independently double-translated, optimized by survey experts or pretested
- Classification of changes as moderate or large is subjective
- Existing PL guidelines are general, not tailored to survey context

## Stated future work
- PL translation standards and tailored guidelines
- Closer collaboration between survey researchers and PL translators
- Systematic pretesting with target-group respondents
- Documentation along TRAPD
- AI-assisted PL translation with expert review and pretest

## Claims and support
PL did not improve comprehensibility in Study I | application | Table 1
PL was associated with lower response quality (more midpoint, longer times) | application | Table 1
The null in Study I is not due to participant selection or measure | argument | Study II, expert ratings
The PL stimuli did not differ meaningfully in comprehensibility, which explains the null | argument | Study II
PL and SL items measure the same construct for most items | application | Fig. 4, n = 9
Unsystematic translation practice causes the weak stimuli | none | Conclusions (no translation process was varied)
Supplementary analyses help disentangle substantive from methodological causes | argument | Sections 3 and 4

## Reader notes
[reader note] Equivalence is inferred from absence of significance. No equivalence test, margin or confidence interval is given, and Study II Part I rates about half of 27 experts per arm per item, so power is low (my approximation). TOST or minimum detectable effects are needed (Lakens 2017).
[reader note] Table 1 Study II shows PL minus SL gaps such as i15 4.2 against 5.5 and i13 4.7 against 4.4 reported as not significant, while text calls the versions equally comprehensible; point estimates are not small for several items.
[reader note] The comprehensibility index sits near the top of the 7-point scale (about 6) in Study I, so a ceiling effect, not equal comprehensibility, may explain the null; the probe is also self-reported and subject to the silent misunderstanding problem the authors cite.
[reader note] 15 items times several indicators are tested at p <= 0.05 with no multiplicity control and no stated test; a few single-item flags (e.g. i5 PL favored) are expected by chance. Benjamini-Hochberg would be the standard fix.
[reader note] Study I item means differ significantly for 12 of 15 items, which suggests PL and SL are not measuring the same thing (non-invariance). Study II comparability means of 3.6 to 5.6 on a 7-point scale are called relatively high, but the lowest are near the midpoint; the comparability threshold is not defined.
[reader note] Table 1 prints a mean response time of 49.3 seconds for PL i15 against 26.3 for SL with no significance flag; this looks like an outlier or typo, and the two-SD trimming rule applied by group can distort time means.
[reader note] The causal chain (PL to comprehensibility to response quality) is never tested as mediation; the argument that no comprehension gain implies no quality gain does not explain why PL worsened midpoint responding and time. Longer time may reflect the visual layout changes, which are confounded with wording.
[reader note] Study II does not vary the stimuli, so 'due to the stimuli' follows only by elimination; the claim about unsystematic translation practice has no evidence in the paper.
[reader note] The participation rate of 95% is computed for a nonprobability opt-in panel after screening out quota-full cases; it is not comparable to probability-sample response rates (AAPOR 2023 participation rate is not a response rate), and generalization to the population is not warranted.
[reader note] Expert ratings of comprehensibility are known to correlate weakly with respondent behavior (Olson 2010 is cited); agreement among experts is not quantified (no reliability coefficient), cf. TEST.reliability.
