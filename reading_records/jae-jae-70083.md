---
paper_id: jae-jae-70083
doi: 10.1002/jae.70083
title: Large Datasets for the Euro Area and Its Member Countries and the Dynamic Effects of the Common Monetary Policy
authors: ["Matteo Barigozzi", "Claudio Lissona", "Lorenzo Tonni"]
journal: Journal of Applied Econometrics
date: 2026-11
source_url: https://arxiv.org/pdf/2410.05082
source_version: arXiv preprint (submitted version, v3, 9 June 2026, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (IRF plots read only as axis ranges)", "Supplementary Appendices C to J: only data tables and table of contents seen, robustness results not read", "Table 1 and A2 checkmarks garbled by extraction"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a public, regularly updated panel of euro-area and ten-country macro series be built, and what does it show about country-level responses to a common euro-area monetary policy shock and their drivers?

## Setup and estimand
Two contributions. (1) A dataset, EA-MD-QD, of 1136 monthly or quarterly series for the euro area and ten countries, with code for transformation, imputation, outlier and COVID handling. (2) Country-specific impulse responses (and their differences from the euro-area response) to a 100 basis point contractionary euro-area policy shock, followed by correlations between peak responses and country characteristics. Estimand: impulse response at horizons 0 to 36 months.

## Data
EA-MD-QD: 1136 series (118 euro-area, of which 47 monthly and 71 quarterly; ten countries) from Eurostat, ECB, OECD and FRED; first vintage 2000:M1 to January 2024, updated monthly since; public (Zenodo). Baseline panel: 47 euro-area monthly variables and 200 national series, 247 series, 2002:M1 to 2023:M10, T=263. Instruments: high-frequency OIS surprises of Altavilla et al. (2019), public. Country characteristics (Table 6) from OECD, Eurostat, HFCS and published studies; 10 countries, so the cross-country regressions rest on very few units.

## Methods
Static approximate factor model estimated by principal components on standardized data, number of factors set to 6. Common Component VAR (Forni et al. 2025): VAR with 8 lags on the 2-year rate, five euro-area common components and one national common component, with a COVID volatility scaling. Identification by high-frequency proxy-SVAR (Gertler-Karadi): residual of 2-year rate projected on the 1-year OIS surprise, purged of information shocks by sign of Euro Stoxx 50 co-movement; shock normalized to 1 on the policy rate. Inference by wild bootstrap with 1000 repetitions and bias correction, 68% bands. Cross-country analysis by pairwise correlation of peak IRF with characteristics.

## Assumptions (as stated or clearly required)
- Approximate factor structure with pervasive factors and weakly correlated idiosyncratic components
- Number of factors equals the number of common components in the VAR (n* = r)
- Instrument relevant and exogenous to other shocks (conditions (5) and (6)); no other macro shock between press statement and press conference
- Sign restriction separates conventional shocks from information shocks
- Missing values imputed by EM; outliers beyond ten interquartile ranges
- Linear VAR with 8 lags stable across the sample including COVID

## Evaluation design
Application to euro-area data; comparison of euro-area IRFs across 49 VARs in CC-VAR versus VAR and FAVAR to show invariance; robustness in appendices (alternative transformations, quarterly and mixed-frequency data, sign restrictions, sample ending 2019:M12). No simulation study. Cross-country heterogeneity assessed by differences between national and euro-area IRFs with bootstrap bands.

## Key results (with numbers)
- Data: 1136 series; euro area 118 series, 47 monthly and 71 quarterly
- Number of factors by method (Table 3): 8 (Bai and Ng), 6 (Alessi et al.), 2 (Onatski), 2 (Ahn and Horenstein); r=6 is used
- Instrument: standard first-stage F-statistic 16.6 and robust F-statistic 11.3 for the 2-year rate and 1-year OIS; alternatives gave F of 13.9, 12.0 and 12.8
- Share of variance explained by the common component (Table 4): euro-area IPMN 0.88, HICPOV 0.82, LTIRT 0.93, SHIX 0.90, UNETOT 0.64; Greece LTIRT 0.13, Belgium IPMN 0.18; unemployment for Austria 0.10
- Peak industrial production decline ranges from approximately 6% for Italy to around 2% for Greece; Greece stock price declines roughly 20%; Greece interest rate peaks around 120 bps; maximum price IRF difference approximately 1.5 percentage points
- Table 6 correlations with peak IRFs: saving rate and HICPOV -0.78***; saving rate and LTIRT -0.65**; homeownership without mortgage and HICPOV 0.76**; homeownership with mortgage and HICPOV -0.66**; explained variance and IPMN -0.82***; explained variance and LTIRT -0.78***; total homeownership and HICPOV 0.37 (0.33)

## Stated limitations
- Cross-country correlations rest on a small cross-section and are descriptive, no causal inference implied
- Comovement analysis does not account for lead-lag relations across variables and countries
- Quarterly sample short, so end-of-sample seasonal filtering unreliable
- Relatively few vintages prevent a fully real-time analysis
- CC-VAR convergence rate min(sqrt T, sqrt N) is slower than the FAVAR rate

## Stated future work
- Analysis of comovements with leads and lags across countries and variables (requires method modifications)
- Continued monthly updating of the dataset

## Claims and support
EA-MD-QD is a comprehensive, updated public dataset | application | Sections 2, Tables 1 and 2
CC-VAR gives euro-area IRFs invariant to the national variable added | proof | cited to Forni et al. 2025; application, Fig. 1 and Appendix E
Contractionary shock lowers prices, industrial production and stock prices in all countries | application | Section 7.2, Fig. 2
Moderate but significant core-periphery heterogeneity in price and interest rate responses | application | Section 7.3, Fig. 3 (68% bands)
Stock price responses are relatively homogeneous | application | Fig. 3 panel D
Homeownership and saving behavior are potential drivers of heterogeneity | application | Table 6, 10 countries, no multiplicity control
Instrument is strong enough | application | first-stage F 16.6, robust F 11.3
Results robust to transformations, frequency and identification | application | Appendices D to J (not in text read)

## Reader notes
[reader note] Table 6 reports 15 characteristics times 5 variables = 75 correlations on about 10 countries with no multiplicity adjustment (Holm or Benjamini-Hochberg) and standard errors of 0.2 to 0.4; a few starred entries are about what chance would give, especially as peak IRFs and characteristics are correlated across rows.
[reader note] The abstract and introduction say homeownership is a potential driver, but Section 7.4 says homeownership per se provides little information (correlation 0.37 with standard error 0.33 for HICPOV); only the split by mortgage status is starred. The summary overstates the text.
[reader note] Row 15 of Table 6 correlates peak IRFs with the explained variance from Table 4, which is computed from the same common components, so the link may be partly mechanical (large common component implies larger estimated response).
[reader note] The instrument/indicator pair is chosen by the highest first-stage F-statistic among several candidates, then F is reported as evidence of strength; this is a pretest and the selected F is biased upward. The robust F of 11.3 is just above the threshold of 10, and the robust-F rule of thumb differs from the Olea-Pflueger effective-F critical values, which depend on the number of IRF-relevant constraints. See Montiel Olea, Stock and Watson (2021) for proxy-SVAR inference with weak instruments.
[reader note] 68% (one-standard-deviation) bands are used; statements of 'statistically significant' deviations are at that low level, and with many countries, horizons and variables, pointwise significance across 0 to 36 horizons is not controlled jointly (see Inoue and Kilian on joint bands).
[reader note] The wild bootstrap is described for the VAR step; it is not stated whether the factor estimation step (PCA, choice of r) is re-estimated in each replication, which matters for coverage since the CC-VAR rate is only min(sqrt T, sqrt N) and Table 3 shows r ranging from 2 to 8 across criteria; the choice r=6 is exactly what makes the invariance claim (n* = r) hold, and if the true r is 2 invariance holds with fewer components but the extra components are noise-fitted.
[reader note] Reporting inconsistencies: the baseline panel is N=247 in Section 3 but N=241 in Section 6.1; Table 1 numbering skips 78, repeats 79 and runs to 120 for a 118-series euro-area set; text says Italy's industrial production IRF peaks near 6% but the Figure 2 axis for IPMN runs only to -5 (possible rescaling or misreading); text says IPMN is unavailable for Ireland, consistent with Table 2 showing 0.
[reader note] Information-shock purging by sign of Euro Stoxx co-movement discards observations and can leave measurement error in the instrument; F can fall afterwards. Sign-restriction robustness (Appendix H) was not in the text read.
[reader note] The result differs from Corsetti et al. (2022) (price increases) and Mandler et al. (2022) (inverted ranking of countries), so the 'core-periphery' ordering is sensitive to identification and sample.
