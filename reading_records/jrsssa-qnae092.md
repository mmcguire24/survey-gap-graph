---
paper_id: jrsssa-qnae092
doi: 10.1093/jrsssa/qnae092
title: The role of the third sector in public health service provision: evidence from 25,338 heterogeneous procurement datasets
authors: ["Charles Rahal", "John Mohan"]
journal: JRSS A
date: 2025-10
source_url: https://ora.ox.ac.uk/objects/uuid:fa357914-e02e-4a68-b0d0-56ee1d30e76f/files/rxk81jn31p
source_version: publisher version (open access, CC BY), via Oxford University Research Archive
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-7 (only captions available)", "online supplementary material S1-S3 (pipeline, matching algorithm, Tables S1-S2, Figures S2-S5)", "Table 6 is partly garbled (some coefficients lack standard errors or consistent decimals)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How much of NHS England public procurement goes to third sector (charity, social enterprise) suppliers, in which service fields, and did their involvement grow after the Health and Social Care Act 2012?

## Setup and estimand
Descriptive. Payments over 25,000 pounds published by NHS England, CCGs and NHS Trusts are scraped, parsed and linked by supplier name to the Charity Commission (CCEW), Companies House and NHS Digital registers. Targets are shares of payments (count and value) going to CCEW-registered suppliers, by tier, service field, charity size band and time, plus concentration ratios and the number of distinct suppliers.

## Data
Public procurement spending files from NHS England, 191 CCGs and 225 NHS Trusts (publication coverage 189 CCGs and 205 Trusts), 2012-2020, Open Government Licence; 25,338 raw files (12,709 CCG, 12,561 Trust, 68 NHS England monthly); cleaned 1,909,925 rows worth 445,863 Mn pounds. Registers as of 1 April 2020: Companies House (4,490,685 strings), CCEW (469,691 raw names, 327,547 registration numbers), NHS Digital (45,739 entries). Public; code and data on GitHub/Zenodo. Payments below 25,000 are not covered.

## Methods
Custom crawler and parser for pdf, csv and xls files; cleaning rules (drop payments under 25,000, non-numeric values, unparseable dates, short or redacted supplier names); automated approximate string matching ('reconciliation') of supplier names to three registers with manual verification of CCEW matches; descriptive tables, rolling-window shares, concentration ratios, and OLS regressions of monthly and rolling shares on a linear time trend and an April dummy.

## Assumptions (as stated or clearly required)
- Published files are a near-complete record of payments above the threshold, with missingness unrelated to supplier type
- Name matching to registers assigns the correct entity (low false-match and false-miss rates)
- Register snapshot from 1 April 2020 describes suppliers in earlier years
- Payments from one NHS tier to another are not double counted in a way that biases shares
- Linear time trend with independent errors for the regressions

## Evaluation design
No ground truth or formal validation of the matching. Manual audit of CCEW matches and large Company matches; comparison of the count of unique CCEW suppliers with survey and accounts-based estimates (NSTSO, NCVO). Trend assessment by regression on shares.

## Key results (with numbers)
- Matching maps over 90.5% of payment value to a register; up to approximately 10.508% of unmapped value is explained as public sector.
- 36,639 payments (23,842 CCGs, 9,008 Trusts, 3,789 NHS England) go to CCEW entities, worth 3.860Bn pounds; 1,845 unique CCEW entities versus the NSTSO estimate of 2,000.
- CCGs procure at least 0.9% and at most 1.1% by value from nonprofits; NHS England share of payments by count rises from 0.4% in 2013 to 1.3% in 2019.
- Top income band (over 100Mn): about 0.059% of all charities but 1.894% of NHS suppliers, receiving upwards of 21% of payments and upwards of 29% of value.
- Concentration ratio of top five recipients falls from 0.425 to 0.283, top ten from 0.493 to 0.366, top twenty from 0.609 to 0.446 between 2013 and 2019.
- NHS-supplying charities registered for a mean of 24.82 years versus 27.41 for the whole register.
- CICs: 202 organizations, 2.733Bn pounds in total, 0.61% of the database, rising from 0.508% in 2013 to 0.78% in 2019; City HealthCare Partnership CIC the largest at 368Mn pounds.
- Regressions: monthly trend coefficients mixed (e.g., 0.004*** for Trust counts, 0.015*** for NHS England counts); rolling-window trend coefficients all significant at 0.01 but 0.000 or -0.001.

## Stated limitations
- Pre-2012 data not available, so no pre/post comparison is possible
- Threshold of 25,000 excludes small charities and subcontracts
- Some Trusts publish no data; coverage is uneven over time and formats; expense area unavailable for part of the data (93.51% availability)
- No unique identifier in the data; overlaps between registers
- List of public-body terms is subjective

## Stated future work
- Spatial analysis of contract distribution
- Dynamic topic models of charity purposes
- Causal analysis of contract dynamics and discontinuity designs as further data accumulate

## Claims and support
Nonprofits receive a low and stable share of NHS payments | application | Section 4.3, Figure 6
No consistent increase in involvement after HSCA 2012 | application | Table 6, Figure 6
Opportunities opened to a wider set of organizations (falling concentration) | application | Supplementary Figure S3, Section 5
Payments concentrate on large established charities | application | Table 3, Figure 4
CIC payments grew after 2012 | application | Section 4.4
Number of charity suppliers is comparable to survey estimates | citation | Section 4, NSTSO comparison
Matching maps over 90.5% of value | application | Figure 2a
Pipeline reconciles suppliers reliably | none | manual audit described, no error rates reported

## Reader notes
[reader note] Table 1 does not match the text. Files per tier are 7,750 (CCG) and 8,589 (Trust) with aggregate 16,316 in the table, but the text says 12,709, 12,561 and 25,338 raw files; the NHS England aggregate value 1,548,208 is inconsistent with 154,821 in the text and with the total 445,863; the CCG mean payment is 316 in the table and 315 in the text.
[reader note] Typos in the text: '42532% for CCEW-registered entities' cannot be a percentage; the share of rows given as 33.387% does not match the row counts (my own derived value is about 33.87%); Table 3 header says 'Minor' while text says 'Micro'; Table 2 lists Healthcare Management Trust with amount 613.26 yet ranks it fifth, which breaks the stated ordering by amount.
[reader note] There is no estimate of linkage error. Fuzzy name matching to 4.49 million company names and 463,733 charity names will produce false positives and negatives; share estimates of 'third sector' inherit this misclassification, and errors may differ by tier and year (file format affects name quality). Record linkage theory (Fellegi and Sunter, 1969; Doidge and Harron on linkage bias) implies a clean-sample audit with estimated precision and recall by stratum, and bounds on the shares.
[reader note] Coverage is a missing-data problem: not every Trust publishes, pdf-heavy Trusts have lower expense area coverage, and the 25,000 threshold truncates the distribution. Comparing 1,845 suppliers to 2,000 from a survey with a different frame and an income cut-off of 500K is not a validation.
[reader note] Time-series regressions use OLS on overlapping rolling windows (90 and 365 days). Overlapping windows are heavily autocorrelated, so conventional standard errors are far too small, which explains why every rolling-window trend is 'significant' at 0.01 with coefficient 0.000. No HAC or Newey-West correction, no multiplicity control over the many tier-by-measure regressions, and no structural break test around the 2012 Act. The conclusion of 'no consistent increase' is therefore weakly tested; an equivalence test or minimum detectable trend would be informative.
[reader note] The register snapshot (April 2020) is applied backwards to 2012-2020 suppliers; charities that closed or merged before 2020 are missed and income bands (2011/2012, 2018/2019) are matched to a fixed register, introducing survivorship bias in size and age comparisons (24.82 versus 27.41 years).
[reader note] Inter-tier flows (NHS England to CCGs to Trusts) mean that summing three tiers double counts money and the denominator of 'share going to nonprofits' mixes final and intermediate payments; the authors acknowledge this qualitatively but give no adjustment.
[reader note] The paper has no pre-period, so no difference-in-differences or event-study identification of the Act is possible; claims about effects of HSCA 2012 are descriptive only.
