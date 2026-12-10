---
paper_id: poq-nfad025
doi: 10.1093/poq/nfad025
title: Income Source Confusion Using the SILC
authors: ["Christopher R. Bollinger", "Iva Tasseva"]
journal: POQ
date: 2023
source_url: https://researchonline.lse.ac.uk/id/eprint/119351/1/Income_source_confusion.pdf
source_version: repository copy (acceptedVersion per index; the file header says published version), CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material tables S1-S8 (logit robustness, gender splits, same-sample job training) are not in the text file", "Table 3 and parts of Table 2 have garbled row labels and lost cell alignment in extraction", "No figures in the paper; weighting and sampling design details are not in the text"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How do respondents in a household income survey misreport receipt and amounts of three similar unemployment benefits and of earnings, do they confuse benefits with each other or report them as earnings, and how much does this bias common regression analyses?

## Setup and estimand
Austrian SILC person records are linked to administrative records on earnings (wage tax data) and on unemployment benefits (UI, UA, ACLC). Benefit administrative records are treated as truth; earnings records are treated ambiguously because under-the-table earnings may be missing. Targets are false negative and false positive rates, amount errors, the association of reporting one source with the reporting accuracy of other sources, and the difference in regression coefficients (returns to education, returns to job training) when survey versus administrative measures are used.

## Data
Austrian EU-SILC 2008-2011 (income years 2007-2010), 4-year rotating panel, persons aged 16 plus, 44,970 person-wave observations (21,274 men, 23,696 women), retrospectively linked by Statistics Austria to administrative earnings and benefit records via a pseudonymized personal identifier. Identifiers found for 95.6 percent of the sample in 2008, 97.7 percent in 2009, 96.8 percent in 2010 and 99.4 percent in 2011. Restricted access: replication data not available, Stata code in Supplementary Material.

## Methods
Cross-tabulations of survey versus administrative receipt and amounts; linear probability models (individual-clustered standard errors) of reporting a benefit given administrative receipt with indicators for false positive, false negative and true positive in other sources; OLS of earnings error on the reverse error in the sum of benefits, by sex; Mincer log-earnings regressions on survey versus administrative earnings, with a same-sample comparison and an intermediate earnings measure (administrative earnings for benefit recipients, survey earnings otherwise); job training regressions for log earnings and an earner indicator in year t+1; joint tests of equal coefficients across datasets.

## Assumptions (as stated or clearly required)
- Administrative benefit records are the truth
- Administrative earnings may omit under-the-table earnings, so earnings truth is left ambiguous
- Linkage is essentially deterministic, so mismatch is not a driver
- Linear probability and OLS specifications are adequate; associations are not causal
- Records with missing or imputed values can be dropped or dummied without bias
- Survey annual benefit amount equals monthly amount times months reported

## Evaluation design
Descriptive comparison of linked survey and administrative values; regression associations with controls; counterfactual-style comparison of coefficients using survey versus administrative outcome or sample definitions to gauge bias.

## Key results (with numbers)
- False negative rates: 42.6 percent for UI, 52.1 percent for UA, 77.4 percent for ACLC, 38.4 percent for any of the three benefits, and 8.9 percent for earnings (Table 2).
- False positive rate among administrative nonrecipients: 0.8 percent UI, 0.2 percent UA, 0.6 percent ACLC; 6.2 percent for earnings. Among recipients of the other two programs, 22.0 percent falsely report UI.
- Table 3: of administrative UI-only recipients, 38.3 percent report UI only and 11.2 percent report earnings only; 11.0 percent of UA-only recipients report UI only.
- LPM for UI (Table 4, column 2): coefficient on survey minus administrative earnings in thousands is minus 0.013; earnings false positive 0.156; UA false positive minus 0.152; job training by labor market agency 0.112.
- LPM for UA (Table 5, column 2): earnings false positive minus 0.247; UI false positive minus 0.298.
- Table 8: coefficient on admin-survey benefits is 0.957 for men and 0.478 for women; for men with false negative benefits 1.072 and for women 0.537.
- Returns to education (Table 10): men middle 0.286 survey vs 0.320 admin; high 0.557 vs 0.626; joint test of equality p = .041 for men and .624 for women.
- Job training, log earnings (Table 12): labor market agency 0.143 survey vs 0.222 admin; self-funded minus 0.136 vs minus 0.314; employer minus 0.077 vs 0.152; joint test p = .043; observations 838 vs 1,101.
- Employment in t+1 (Table 13): labor market agency 0.024 survey vs 0.090 admin; joint test reported p = .043.

## Stated limitations
- Cannot tell whether cross-reporting reflects timing, stigma or confusion
- Cannot separate benefits reported as earnings from earnings missing in administrative data (under-the-table work)
- ACLC models and several cells cannot be shown because of disclosure rules
- Models are associations, not causal effects
- Error in annual benefit amounts is not split into duration and monthly amount error

## Stated future work
- Separate duration error from monthly amount error
- Distinguish cross-reporting benefits as earnings from missing earnings in administrative data
- Correct sums of income sources rather than single components

## Claims and support
All three unemployment benefits are heavily underreported in the SILC | application | Table 2
Respondents cross-report benefits as other benefits (UA as UI) | application | Tables 3, 4, 5
Respondents report benefits as earnings, nearly Euro-for-Euro for men | application | Tables 6, 7, 8
Cross-reporting biases the returns to education downward | application | Tables 10, 11
Misreported benefit receipt biases returns to job training through sample selection | application | Tables 12, 13, Supplementary S7-S8
Correcting one income component only (or taking the maximum of survey and administrative) is problematic | argument | Conclusions

## Reader notes
[reader note] The text says a 1 percent increase in the administrative UI amount raises the probability of reporting by 0.1 percent; with a log regressor in a linear probability model the coefficient 0.136 means a change of 0.136 times the log change, so the stated percent interpretation is not consistent with the specification. The same issue applies to the UA statement of 0.035 percent.
[reader note] The joint test p-value is given as .043 for both the earnings and the employment job training regressions (Tables 12 and 13 text), which looks like a copy error or coincidence; the test statistic and how the covariance between survey-based and administrative-based coefficients (same people, partly different samples) was formed are not described.
[reader note] Survey-versus-administrative coefficient differences conflate sample differences with measurement error; the authors partly address this with same-sample tables, but the test of equality across overlapping samples needs a seemingly-unrelated-regression style covariance, which is not documented.
[reader note] Tables 4, 5 and 8 report many coefficients with p-values and no multiplicity control; marginal results (p = .019, .026, .076) are interpreted as support for cross-reporting. Holm or Benjamini-Hochberg adjustment of the published p-values is straightforward.
[reader note] The LPM conditions on administrative receipt, and regressors such as false positive in earnings are themselves functions of the survey report, so they are post-outcome response behaviours; coefficients describe response patterns, and may reflect mechanical correlation of the errors (the 'reporting twice' reading is one of several).
[reader note] No weights are mentioned in the text; population-level statements (rates and Mincer coefficients) from an unweighted analysis of a rotating panel could differ from design-based estimates. Repeated observations on persons are clustered in Tables 4-11 but Tables 12 and 13 report unclustered standard errors (only last year per person is used there).
[reader note] Treating administrative benefits as truth while earnings are ambiguous makes the Euro-for-Euro transfer in Table 8 partly an identity: if benefits are missing from the survey benefit item and the total is accurate, earnings error is mechanically opposite. Nonclassical, negatively correlated errors imply that classical attenuation bias results do not apply; see Bound, Brown and Mathiowetz (2001) on mismeasured regressors and Meyer and Mittag (2019).
[reader note] Possible text/table discrepancy: the text says the loss of nearly a third of the potential sample in the job training analysis, while the observation counts shown are 838 for survey and 1,101 for administrative; the survey sample is smaller, consistent with the direction stated, but the exact share is not reported.
