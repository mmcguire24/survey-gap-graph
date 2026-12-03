---
paper_id: poq-nfaf064
doi: 10.1093/poq/nfaf064
title: Ideological Cues, Partisanship, and Prejudice Against LGBTQ Judges
authors: ["Andrew R Stone", "Tony Zirui Yang"]
journal: POQ
date: 2026-Spring
source_url: https://europepmc.org/article/PMC/13034043
source_version: publisher version (open access via PubMed Central)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1 and 2 (only captions seen)", "Appendix A and table A1 (attribute levels, attention check, sample details)", "Supplementary Material figures D.1 to D.5 and section E (robustness)", "author list not in the extracted text", "footnotes appear only as numerals in the text"]
read_date: 2026-12-03
record_version: 1
---

## Research question
After separating a judicial nominee's LGBTQ identity from the ideology it signals, do Democrats and Republicans still penalize LGBTQ nominees, and is support from the left genuine or instrumental?

## Setup and estimand
Preregistered conjoint experiment. Each respondent sees a hypothetical Biden Supreme Court nominee profile with randomized attributes (gender identity, sexual orientation, ideology, age, race/ethnicity, job, law school, optional Biden endorsement) and rates support. Estimand: AMCE of transgender vs cisgender and gay/lesbian vs straight on binary support, overall and by respondent party.

## Data
1,249 US adults on the CloudResearch Connect online platform, December 22, 2023 to January 4, 2024; quotas on race, ethnicity, gender, age and partisanship (leaners coded as partisans); no weighting; two nominee evaluations per respondent; outcome is a five-point support scale recoded to binary (strongly or somewhat support = 1). Opt-in panel; data access not described in the text.

## Methods
AMCE estimation with standard errors clustered by respondent; subgroup analyses by party; baseline-recoded analysis for gay-and-transgender profiles; split by nominee gender; tests of differences between AMCEs.

## Assumptions (as stated or clearly required)
- Random assignment of all attributes, independent of respondent characteristics
- Stated ideology label fully absorbs the ideological signal of LGBTQ identity
- No carryover between the two evaluations by the same respondent
- Binary support is a valid summary of the five-point scale
- Opt-in quota sample is informative about the US public
- Conjoint design limits social desirability so stated support equals actual attitude

## Evaluation design
Randomized between-profile experiment with attribute randomization; effects averaged over other attributes; partisan subgroup contrasts; intersectional and gender-split contrasts; robustness is referred to the supplement.

## Key results (with numbers)
- Gay or lesbian nominees: 8.1 percentage point decrease in support (p < 0.001); transgender nominees: 13.8 percentage point decrease (p < 0.001); difference between the two p = 0.037
- Transgender penalty 15.4 percentage points among Republicans and 12.3 percentage points among Democrats (both p < 0.001); the two do not differ (p = 0.361)
- Baseline support higher among Democrats than Republicans by 53.5 p.p.
- Non-top 100 law school: 12.3 percentage points lower support than Ivy graduates (p < 0.001)
- Republicans favor moderate over very liberal nominees by 14.0 percentage points (p < 0.001); Democrats prefer very liberal over moderate by 3.2 percentage points (p = 0.395)
- Nominees both gay and transgender: 6.0 p.p. lower support than those with one trait (p = 0.011)
- Women nominees: 16.8 (transgender) and 12.0 (gay/lesbian) p.p. penalties; men: 10.4 and 3.3; difference significant for gay/lesbian (p = 0.027), not transgender (p = 0.108)

## Stated limitations
- Conjoint design minimizes social desirability, so the study cannot examine preference falsification
- Findings may not extend to support for specific policies such as adoption or education
- Hypothetical Biden nominee only; Supreme Court nominees only

## Stated future work
- Assess when Democrats or liberals falsify preferences
- Extend the instrumental ideological inclusivity argument to legislators, executives and policy areas

## Claims and support
- Both parties penalize LGBTQ nominees after controlling ideology | application | Figure 1, AMCE estimates
- Transgender penalty larger than gay/lesbian penalty | application | p = 0.037 contrast
- Penalty does not differ by party | application | p = 0.361, nonsignificance read as equality
- Little genuine support from the left; support is instrumental | argument | randomized ideology plus interpretation
- Double penalty and larger penalties for women LGBTQ nominees | application | Figure 2
- Effects second only to shared partisanship | application | supplementary figures D.1, D.2; law school effect comparable

## Reader notes
- [reader note] Randomizing a stated ideology label holds the label fixed, not respondents' beliefs about the nominee's true ideology; if LGBTQ identity still shifts perceived ideology given the label, the residual penalty mixes prejudice with ideological inference. No perceived-ideology measure is reported.
- [reader note] A penalty after conditioning on ideology shows disfavor, but the step to 'instrumental rather than genuine' support is argued, not tested; Democrats' ideology AMCE is near zero, so the instrumental channel is not visibly operating in the data.
- [reader note] Equality across parties is inferred from p = 0.361; a nonsignificant difference of 15.4 vs 12.3 is not evidence of equivalence without an equivalence test or power statement (Lakens-style TOST).
- [reader note] Many subgroup and baseline contrasts (party, nominee gender, intersectional) are reported with no multiplicity control; the p = 0.027 and p = 0.037 results would be fragile under Holm or Benjamini-Hochberg.
- [reader note] Abstract says roughly 14 points for transgender and 8 for gay/lesbian, consistent with 13.8 and 8.1. The abstract claim of 'second only to shared partisanship' sits uneasily with the text, where the law school effect (12.3) is described as comparable and exceeds the gay/lesbian effect.
- [reader note] Two evaluations per respondent with clustered SEs handle dependence, but carryover or contrast effects between profiles are not tested; Hainmueller, Hopkins and Yamamoto (2014) report carryover checks as standard.
- [reader note] Opt-in quota panel, unweighted: AMCEs are sample-internal causal effects, and the claim about 'Americans' relies on effect homogeneity; dichotomizing the outcome discards information and the AMCE depends on the chosen cutoff.
- [reader note] AMCEs are not preference parameters in a forced-choice sense; with a single-profile rating they are defined relative to the randomization distribution of other attributes (Abramson, Koc and Ryan 2024 on subgroup comparisons), so the party contrast is affected by differing baselines.
