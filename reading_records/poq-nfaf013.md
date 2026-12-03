---
paper_id: poq-nfaf013
doi: 10.1093/poq/nfaf013
title: In-Party Love, Out-Party Hate, and Affective Polarization in Twelve Established Democracies
authors: ["Diego Garzia", "Frederico Ferreira da Silva"]
journal: POQ
date: 2025-Summer
source_url: https://cris.unibo.it/bitstream/11585/1037498/1/In-Party%20Love%2C%20Out-Party%20Hate%2C%20and%20Affective%20Polarization%20in%20Twelve%20Established%20Democracies%20.pdf
source_version: submitted version in institutional repository, CC BY-NC-ND; the text carries the OUP Open Access notice, published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-3 (trend plots) not visible in text", "Supplementary Material tables S1-S3 and figures S1-S3 not available (country list, question wording, regression slopes and p-values)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Is the long-run rise (or not) of affective polarization in Western democracies driven by weaker in-party affect, by more negative out-party affect, or both, and has the balance between the two shifted over time?

## Setup and estimand
For each election and country, mean in-party thermometer, mean vote-share-weighted out-party thermometer, in-party love (in-party minus the scale midpoint), out-party hate (midpoint minus out-party score), and their difference (polarity of affect, from -10 to +10). Estimand: country-level time trends in these quantities, summarized by linear regression slopes over election years.

## Data
Pooled national election study post-election surveys, 143 elections in 12 Western democracies, 1961-2022; party feeling thermometers rescaled to 0-10 (leader thermometers for Italy and Spain). European data from the West European Voter harmonization project; replication data on Dataverse (public). No weights used; item missing data listwise deleted. Sample sizes per election not given in the main text.

## Methods
In-party is the party with the highest thermometer score for the respondent (ties split using vote shares); out-party is the vote-share-weighted mean of other parties. Love and hate are measured relative to the neutral point 5. Country-level linear trend lines with significance tests (reported in supplementary table S3). Robustness check defines the in-party by self-reported partisanship.

## Assumptions (as stated or clearly required)
- The thermometer midpoint is a neutral point comparable across countries and surveys (argued from ANES evidence and instructions)
- Party and leader thermometers are interchangeable for Italy and Spain
- Rescaling to 0-10 gives comparable units across instruments
- Unweighted respondents are adequate and listwise deletion is harmless
- Linear trends describe the series

## Evaluation design
Descriptive comparison of trends across countries (figures 1-3) and country-specific regression slopes; alternative in-party definition as a robustness check; correlation between party and leader polarization for Spain and Italy as validation of the substitution.

## Key results (with numbers)
- In-party affect has a negative slope in eleven out of twelve countries, significant in Denmark, Germany, Greece, Spain and the United Kingdom
- Out-party affect has a negative slope in nine out of twelve countries, significant in Canada, Denmark, Germany, Portugal, Spain, the United Kingdom and the United States
- The decline of out-party feeling is stronger than that of in-party feeling in Canada, Denmark, Italy, Sweden and the United States
- Polarity of affect becomes more negative in ten of the twelve countries, with significant slopes in Denmark, Germany, Greece, Spain, the United Kingdom and the United States
- Recent elections in Canada, Greece, Italy, Spain, the United Kingdom and the United States show negative polarity (out-party hate exceeds in-party love)
- Spain: Pearson correlation between party and leader polarization is 0.95; Italy individual-level correlation 0.85 with means 5.12 (PAP) and 5.09 (LAP)

## Stated limitations
- Data are only from established Western democracies
- Results are described as largely robust to the alternative partisanship-based in-party definition, excluding non-identifiers and studies without partisanship questions
- Italy and Spain rely on leader thermometers because party thermometers are unsystematic

## Stated future work
- None stated explicitly; authors call for considering the relative weight of in- and out-party affect when interpreting affective polarization

## Claims and support
Generalized decline of in-party liking | application | figure 1, table S3
Generalized decline of out-party evaluations | application | figure 1, table S3
Growing prevalence of out-party hate over in-party love | application | figures 2 and 3
Out-party hate now exceeds in-party love in several recent elections | application | figure 3
Leader thermometers are a valid substitute for party thermometers in Italy and Spain | citation | footnote 3, correlations
Results robust to the partisanship-based in-party definition | application | supplementary figures S1-S3 (not seen)
The midpoint is neutral | citation | footnote 5

## Reader notes
[reader note] Algebraically, in-party love minus out-party hate equals in-party plus out-party score minus 10, so the polarity measure is a sum of the two thermometer means with a shifted origin and carries no information beyond figure 1; its 'tipping point' at zero is just in+out=10, and depends entirely on the assumed neutral value 5.
[reader note] Declaring the in-party as the maximum-rated party induces selection on the extreme of the same variable: in-party is upward biased and, with a ceiling/floor and scale-use heterogeneity, trends in respondent rating style (e.g., fewer high ratings, more compressed use of the scale) mimic changes in love and hate. Nothing separates affect from response style.
[reader note] Treating the midpoint as neutral is untested; the paper cites ANES evidence only. With rescaling to 0-10 from different original scales (0-100, 0-10, 1-7 or similar) the midpoint is not obviously the same psychological point across surveys, and the hate/love split moves one-for-one with that choice (a sensitivity analysis over the neutral point would be easy).
[reader note] Footnote 4 worked example: out-party weights 0.2, 0.4, 0.2 sum to 0.8, not 1, so the result 4 is an unnormalized weighted sum rather than a weighted average as described in the text; it is unclear whether the actual computation normalizes.
[reader note] Footnote 1 speaks of data for twelve European democracies, while the list of twelve includes the United States and Canada, so the sources of the non-European series are unclear.
[reader note] Trends rest on linear regressions over about a dozen election-level points per country, with no stated treatment of serial correlation, no multiplicity control across twelve countries and three outcomes, and counts of 'significant in X' used as evidence; comparing the significance of slopes across outcomes (declines being 'stronger') is not a test of a slope difference. Slope differences between out-party and in-party should be tested directly.
[reader note] Elections enter as points with no variance from respondent sampling, unweighted data and listwise deletion; changing response rates, mode shifts (face-to-face to web) and changes in question wording across 143 elections confound a trend; the thermometer instrument itself changes (party versus leader in Italy and Spain). Vote-share weights for out-parties also make the measure sensitive to party-system change (new parties, fragmentation) over six decades.
[reader note] The title and abstract speak of generalized patterns while the significant slopes are in roughly half the countries or fewer; the conclusion that polarity is 'increasingly negative' is stronger than the significance counts support for Canada, Italy and Sweden.
