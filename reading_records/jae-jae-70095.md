---
paper_id: jae-jae-70095
doi: 10.1002/jae.70095
title: School Starting Age and the Gender Pay Gap Over the Life Cycle
authors: ["Kamila Cygan-Rehm", "Matthias Westphal"]
journal: Journal of Applied Econometrics
date: 2026-10
source_url: https://www.econstor.eu/bitstream/10419/308808/1/1914896386.pdf
source_version: working paper (Ruhr Economic Papers No. 1115, November 2024, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (age-profile plots, RD plots) are only axis labels in the text file; effects read from tables and text only", "published JAE version not seen; working paper version may differ", "Appendix tables are partly garbled (Table A.4 has two columns labelled (3))"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does a later school start (being born just after the school-entry cutoff) change earnings over the life cycle in West Germany, does it differ for women and men, and does it narrow the lifetime gender earnings gap? The paper replicates Fredriksson and Oeckert (2014, Sweden) for German cohorts and asks what mechanism could explain gender differences.

## Setup and estimand
Sharp reduced-form regression discontinuity in birth month relative to a state- and cohort-specific school-entry cutoff. The estimand is the intention-to-treat effect of being born after the cutoff (After) on age-specific and cumulative earnings and employment, and its interaction with a female dummy. Running variable runs from -5 to 6 months, linear on each side, cohort fixed effects, heteroskedasticity-robust standard errors. A first stage on actual school starting age comes from a separate survey and is used only to rescale (IV interpretation) in a footnote.

## Data
- SIAB (Sample of Integrated Labour Market Biographies) 1975-2019, a 2 percent sample of the German social-security population; estimation sample 306,145 individuals, West German citizens (excluding Berlin) born 1945 to 1965, 49 percent female; gross daily earnings in EUR, deflated to 2015 prices, aggregated to annual earnings at ages 15 to 64; restricted access (on-site then remote FDZ-IAB).
- NEPS Starting Cohort 6 (Adults), 6,621 individuals born 1945 to 1965 in West German states, used for first stage, balance tests and the measurement-error check on state of schooling; restricted access (FDZ-LIfBi).
- School-entry cutoff dates by state and cohort collected by Cygan-Rehm (forthcoming); manually collected from primary sources.

## Methods
Reduced-form RD with linear trend on each side of the cutoff, cohort fixed effects, robust standard errors; age-specific regressions for ages 15 to 64 (Figure 1), cumulative earnings and days worked (ages 15-64 and 30-54), interacted specification After x female for the gender gap. Mechanism checks: education outcomes, job and firm characteristics, fertility outcomes derived from maternity-leave spells. Balance tests and discrete-density test (Frandsen 2017) for validity; robustness over clustering, fixed effects, quadratic trend, donut and narrower bandwidth.

## Assumptions (as stated or clearly required)
- Smooth conditional mean of potential outcomes in the birth-month running variable at the cutoff; no manipulation of birth timing
- Cutoff rules are the only discontinuity at the cutoff (exclusion); compliance is similar by gender
- State of first residence in the social-security record is a good proxy for state of schooling, so the cutoff is assigned correctly
- Top-coded earnings imputed correctly; age-specific effects comparable across cohorts despite the unbalanced panel
- Fertility derived from maternity-leave spells is measured accurately

## Evaluation design
Replication of the Swedish findings on German register data, plus extensions: interaction models for the gender gap, mechanism tables (education, jobs, fertility), and sensitivity tables (Table A.2) over specification choices. Validity checks (balance, density, mobility) on NEPS.

## Key results (with numbers)
- First stage (NEPS): being born after the cutoff raises school starting age by 0.375 years; the scale factor to a one-year IV interpretation is 2.7.
- All (Table 1, Panel A): lifetime earnings effect -0.019 (se 0.645), prime-age earnings 0.507 (se 0.698); years of schooling 0.064***.
- Men: lifetime earnings effect -0.371 (se 0.750), prime-age 0.257 (se 0.792).
- Women: lifetime earnings 1.420 (se 0.914), prime-age 1.865* (se 1.030).
- Gender difference (After x female): lifetime earnings 1.816*** (se 0.583), prime-age 1.559** (se 0.628), days worked at ages 15-64 0.739** (se 0.352), at ages 30-54 0.529 (se 0.379); schooling difference 0.003 (se 0.016).
- Education: academic track 0.948***, college/university 0.642**, vocational training -0.658**, in the pooled sample; the shift is less pronounced for women (college 0.332 for women vs 0.958 for men).
- Fertility (women, Table A.4): motherhood indicator -0.002 (se 0.005), number of children 0.003 (se 0.008), age at first birth 0.244*** (se 0.069), age at labor-market entry 0.237*** (se 0.072).
- Donut specification (dropping -/+ 1 month) raises the interaction to 2.350*** (lifetime) and 2.131*** (prime age); narrowing bandwidth to 5 months gives 2.135*** and 1.823***.
- Footnote 21: for German women a one-year increase in school starting age raises prime-age earnings by (1.865/0.36=) 5.1 percentage points, versus 1 percentage point for Swedish women (Fredriksson and Oeckert).

## Stated limitations
- Measured state of schooling is proxied by the first state of residence observed; 85% of NEPS individuals start their career in the state where they entered primary school; authors argue any bias is attenuation
- Panel is unbalanced across cohorts outside ages 30-54, so age-specific results there 'should be treated with caution'
- The paper states it cannot provide empirical evidence on why the effects in Germany exceed those in Sweden or on norms and childcare as mechanisms
- School starting age is not observed in the register data, so only intention-to-treat effects are estimated; IV interpretation may violate exclusion and monotonicity because of relative versus absolute age effects

## Stated future work
A new avenue for research on explanations for cross-gender and cross-country differences in the effect of school starting age on earnings.

## Claims and support
- Later school start has negligible effects on men's lifetime earnings and positive effects for women | application | Table 1 Panels B, C, D
- The female excess effect compresses the lifetime gender earnings gap | application | Table 1 Panel D, Figure 1(d)
- Gender differences are not due to compliance, education, or job and firm sorting | application | Table B.3, Table 1 columns 5-8, Table A.3
- Delayed first birth is a plausible mechanism for the female gain | argument | Table A.4 (age at first birth 0.244 vs labor-market entry 0.237), literature on child penalties
- RD design is valid (smooth births, balanced covariates) | application | Figure A.4, Table B.2, Frandsen test (not shown)
- Effects for women are larger in Germany than in Sweden despite similar schooling effects | citation | footnotes 21 and 22 compared with Fredriksson and Oeckert (2014)
- Measurement error in state of schooling can only attenuate results | argument | Table B.4 (no significant effect on mobility), 85% match

## Reader notes
- [reader note] Footnote 21 divides 1.865 by 0.36, while Table B.3 and the text report 0.375 (all) and 0.367 / 0.364 (women); footnote 22 uses 0.367. The first-stage value used for scaling is not consistent across the paper and the scaled 5.1 has no standard error.
- [reader note] The text refers to academic track as column 5 and college as column 6 of Table 1, but in the table these are columns 6 and 7 (column 5 is years of schooling). Table A.4 has two columns labelled (3). Table B.4 Panel B reports 3,322 men whereas Table B.3 reports 3,299 men.
- [reader note] Figure 1 notes give the maximum number of individuals per age-specific regression as 268215 for all, while the men and women maxima (141735 and 129501) sum to a different total. Possibly different age samples for men and women, but it is unexplained.
- [reader note] Footnote 15 says clustering gives smaller differences with robust SEs 'most conservative', but the two-way clustered SE for the interaction in Table A.2 (0.455) is considerably below the robust 0.583. The running variable has only 12 support points; Kolesar and Rothe (2018) show that conventional robust CIs undercover with a discrete running variable and propose honest CIs bounding curvature. The paper cites them but reports ordinary robust SEs.
- [reader note] Donut and narrow-bandwidth estimates are larger than the main interaction (e.g. 2.350 vs 1.816), which contradicts the statement that results are 'remarkably robust'; with a 12-point running variable, bandwidth sensitivity is a sign of curvature rather than of robustness.
- [reader note] 'Lifetime' earnings sum ages 15-64 for cohorts observed over different age ranges (1945 cohort ages 30-65, 1965 cohort ages 15-54, per footnote 9). The lifetime coefficient therefore mixes imputed or missing age ranges across cohorts; it is not a lifetime effect for any single cohort unless age profiles are cohort-invariant.
- [reader note] Mediation by fertility timing is not identified: the cutoff shifts labor-market entry age (0.237) and age at first birth (0.244) by almost the same amount, plus education. The cutoff is a single instrument for several mediators; no bound or decomposition is offered. Fertility is inferred from maternity-leave spells (Mueller et al. 2022), which misses births of women outside employment and is a classification-error problem. Age at first birth is conditional on motherhood; since motherhood is unaffected, selection is limited, but not tested.
- [reader note] The attenuation argument for the state proxy ignores that a mismatched individual is placed at the wrong position of the running variable and gets a placebo After indicator; the resulting bias depends on whether movers differ in outcomes, and moving may correlate with earnings. Table B.4 only tests mobility differences at the cutoff, not mover outcome differences.
- [reader note] The first stage comes from NEPS self-reported school entry with 1st and 99th percentile trimming, no survey weights, robust SEs; the two-sample ratio (register reduced form over survey first stage) needs a variance that accounts for both samples (Inoue and Solon 2010; Fieller interval). Only pointwise 90% bands are shown for 50 age-specific estimates; no joint bands.
- [reader note] The Swedish comparison (5.1 vs 1 percentage point) mixes prime-age ranges (ages 30-54 vs 25-54) and uses different first stages (about 0.8 in Sweden vs 0.375 here); compliers differ, so this is not a like-for-like comparison.
