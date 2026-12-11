---
paper_id: poq-nfag070
doi: 10.1093/poq/nfag070
title: What Role Did Immigration Attitudes Play in Latinos' 2016-2024 Swing Toward the GOP?
authors: ["Daniel J. Hopkins", "William Marble"]
journal: POQ
date: 2026-11-16 (online)
source_url: https://osf.io/jgmqh/download
source_version: SocArXiv/OSF submitted version (preprint dated February 2026); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (1 to 5, F2, H3 to H6) are only partly legible as extracted text; plotted values not seen", "no replication code or data seen", "Table 1 and Table 3 column layout partly garbled by extraction", "reference list not included"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Did changing immigration attitudes, perceived party repositioning, or a change in the weight placed on immigration explain Latinos' swing toward the Republican presidential candidate between 2016 and 2024?

## Setup and estimand
A spatial random-utility voting model (Appendix C) gives three channels: attitude change, party repositioning, and issue weight. Issue weight is estimated as the OLS coefficient w of a three-category vote variable (-1 Democrat, 0 abstain or third party, 1 Republican) on the respondent's perceived distance to the Democratic party minus perceived distance to the Republican party on a 7-point deportation versus pathway scale, with demographic controls, separately by election. The analysis is restricted to Latino citizens.

## Data
- GfK KnowledgePanel Latino panel, spring 2016, fall 2016, fall 2018, English and Spanish; recruited by RDD and address-based sampling; wave sizes 820, 452, 223; first-wave completion 49%; public availability not stated
- NORC AmeriSpeak two-wave 2024 panel with Latino oversample, Feb 20 to Mar 18 and Sep 18 to Oct 14, 2024; n = 824 and n = 571 (including non-citizens); panel recruitment rate 22.3%, wave 1 completion rate 18.5%; access not stated
- ISCAP/GfK panel, fall 2020, Latino n = 111, English only, seven waves 2012 to 2020
- CES 2018-2024, YouGov opt-in, 40,282 Latino respondents; public
- AP VoteCast 2018-2024 (mixed probability and online), 48,560 Latino respondents pooled; appendix only
- ACS benchmarks used for comparison (published tables)
- Fox News and New York Times headline scrape 2015-2025 (1,942,243 and 630,202 headlines) for salience

## Methods
Weighted means and bootstrapped intervals for attitudes and party placements; OLS issue-weight regressions per election; subgroup splits; within-campaign regressions of vote on Pathway; models adding party identification and national economic perceptions; first-difference regression of change in vote on change in Pathway and party ID; CES restrictionism index (z-score average of six items, with a 2-PL IRT check, correlation 0.97); replication for non-Hispanic whites.

## Assumptions (as stated or clearly required)
- Quadratic spatial loss, iid normal utility shocks (probit), single aggregated 'other issues' dimension (Appendix C)
- Perceived party placements are measured on the same scale as self-placement and are comparable across years and vendors
- Linear OLS coefficient on absolute-distance difference is a valid proxy for the utility weight
- Panels from different vendors and years are comparable (weights, frame, mode)
- Party identification is downstream of immigration attitudes, so it is excluded from the main model
- Respondents' vote reports are accurate and nonresponse and attrition are ignorable given weights

## Evaluation design
Descriptive comparison of 2016 versus 2024 attitudes, party placements and regression coefficients across separate panels, with significance flags; no pre-registered tests or multiplicity adjustment.

## Key results (with numbers)
- Latino vote (weighted, citizens): GOP 10.9%, Other 26.0%, Democrat 63.1% (n = 572) in spring 2016; GOP 36.2%, Other 18.6%, Democrat 45.2% (n = 460) in fall 2024
- Mean self-placement on the Pathway scale fell from 5.4 in 2016 to 4.2 in 2024; share answering 7 fell from 51% to 32%; share saying deport rose from 9% to 22%
- Fall 2016 to fall 2024 self-placement 5.44 to 4.26; Democratic party placement 5.75 (2016), 5.27 (2020), 4.97 (2024); Republican party placement 2.25, 2.49, 2.72
- Average distance to Republicans fell from 3.19 to 1.54; distance to Democrats rose from 0.304 to 0.717
- Share closer to Republicans 20.9% in fall 2016 and 32.4% in fall 2024; closer to Democrats 59.2% and 42.6%
- CES restrictionism index for Latinos -0.34 in 2018 and -0.14 in 2023, described as 20% of the 2018 standard deviation
- VoteCast: share of Latinos saying most unauthorized immigrants should be deported 21% in 2018, above 33% in 2024
- Issue weight w: 0.127 (SE 0.012, N 267) in 2016, 0.163 (SE 0.024, N 105) in 2020, 0.136 (SE 0.013, N 388) in 2024; R2 0.354, 0.356, 0.244
- Non-Hispanic whites: 0.144 (October 2016), 0.143 (February 2024), 0.147 (September 2024); one-sided p-value for equality with Latinos in 2024 is 0.25
- Within-campaign Pathway coefficients -0.184 and -0.182 in 2016, -0.192 and -0.188 in 2024
- First-difference model: change in Pathway coefficient -0.045 (SE 0.014), change in party ID 0.048 (SE 0.029), N 394, R2 0.033
- Figure 1: national economic perceptions have the largest standardized association with 2024 vote, immigration is one of several

## Stated limitations
- No single panel spans 2016 to 2024, so uncertainty is inflated because within-respondent change cannot be isolated
- Detailed other-issue questions exist only in the 2024 surveys
- Projection (attitudes adopting party position) cannot be definitively ruled out
- Sample sizes for 2020 are small; sample overestimates income and education in the 2016 panel

## Stated future work
Explore the implications of a 'politics of perpetual salience' for theories of group politics and persuasion.

## Claims and support
- Latinos became more restrictionist 2016 to 2024 | application | Figures 2 to 4, CES Figure 3, VoteCast Figure F2
- Both parties were perceived as moderating slightly on immigration | application | Figure 4 and Table G5
- Issue weight on immigration was unchanged across 2016, 2020, 2024 | application | Table 3, Tables I9 to I12
- Changing issue weights cannot explain the swing | argument | from indistinguishable coefficients in Table 3
- Attitude change, not salience or priming, explains reduced Democratic advantage | argument | follows from the issue-voting model of Appendix C
- Results are not projection | application | Tables I12 and I13
- Stability is general, not Latino-specific | application | Table J14

## Reader notes
- [reader note] Table 3 and Figure 5 do not agree on sample and wave: Table 3 labels the first column Fall 2016 with N 267, while the Figure 5 caption says spring 2016 and the text says 204 plus 127 respondents, which is more than 267. The text also describes Table 3 as the 2016-2018 panel. This is a reporting inconsistency.
- [reader note] Table 3's 2016 age coefficient 0.245 (SE 0.236) is on a different scale than the 2020 and 2024 age coefficients (-0.000, -0.002), so age appears to be coded per 100 years in the 2016 panel; the table does not say so. Table I9 does the same.
- [reader note] Sample sizes disagree across places: Table 1 reports 820 and 824 Latino respondents, Table 2 uses 572 and 460 citizens, Table G3 notes 659 wave-1 citizens, and the ISCAP 2020 n is 111 in the text but N 105 in Table 3. Table 1 lists the NORC 2024 N 571 for wave 2 but 460 citizens are used. CES index standardization is stated as 2018 in the text and 2010 in Appendix E.
- [reader note] 'Statistically indistinguishable' is used as evidence of equality. A failure to reject with SE 0.024 in 2020 is weak evidence for stability. Equivalence testing (TOST) against a stated margin is the right tool; the 2016 versus 2020 difference of 0.036 has a standard error near 0.027 if panels are independent, so a margin of about 0.05 cannot be rejected. Derived by reader from the published SEs, not reported by the authors.
- [reader note] The regression uses an absolute-distance difference with OLS on a three-category outcome, whereas the Appendix C model has quadratic loss and probit choice. Under a probit link the marginal effect of the distance difference depends on the distribution of the index, so a stable OLS slope need not equal a stable utility weight; with attitudes shifting (distance distribution changes), the slope can drift even at fixed w. No simulation verifies the mapping.
- [reader note] Perceived party positions are reported by the same respondent as the vote, so false consensus or projection (placing a preferred party near oneself) mechanically inflates the coefficient; the authors acknowledge projection only through Tables I12 and I13. In Table I13 the party-ID change coefficient is 0.048 with SE 0.029 and the sample is 394, so non-significance is weak evidence that partisanship did not move; the sign is also consistent with partisan updating.
- [reader note] Comparing 2016 and 2024 means across different vendors (GfK versus AmeriSpeak) with different recruitment rates (49% first-wave completion versus 22.3% recruitment and 18.5% completion) confounds period change with house effects and panel conditioning; no sensitivity analysis or bounds are given. Attrition across the GfK waves (820 to 452 to 223) is described as mostly harmless using Table G2, which shows a fall in Spanish interviews from 0.321 to 0.187.
- [reader note] Many significance statements (subgroup splits in Figure 5 over 7 covariates and two years, Table G4) use unadjusted 0.05 and 0.1 flags with no multiplicity control.
- [reader note] The paper never quantifies how much of the vote swing each channel explains. A Kitagawa or Oaxaca-Blinder style decomposition of the change in mean vote into attitude, perception and weight terms could be computed from the published means and coefficients, and would show how large the unexplained remainder is (other issues, economic perceptions, which Figure 1 shows matter most).
- [reader note] Coding abstention and third-party as 0 treats it as halfway between parties; the linear probability model with a trichotomous outcome imposes this scaling (compare with a multinomial model).
