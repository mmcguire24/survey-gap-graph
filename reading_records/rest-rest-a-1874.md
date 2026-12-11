---
paper_id: rest-rest-a-1874
doi: 10.1162/rest.a.1874
title: Hostility, Population Sorting, and Backwardness: Quasi-Experimental Evidence from the Red Army after WWII
authors: ["Christian Ochsner"]
journal: Review of Economics and Statistics
date: 2026-10-16 (online)
source_url: https://www.cerge-ei.cz/pdf/wp/Wp768.pdf
source_version: working paper (CERGE-EI Working Paper 768, October 2023 version), submitted version; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures and maps (Figures 1-7, C.x) not visible, only captions", "Online Appendix Tables C.1-C.23 (robustness, bandwidths, multiple-testing p-values, pseudo lines) listed but only partly read; their results are taken from the main-text description", "Appendix C tables after Figure C.9 not read in detail", "working-paper version, which may differ from the journal version"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does a short episode of exposure to a hostile army (the Red Army, 74 days in parts of Styria in 1945) cause long-run regional economic backwardness, and through which channels does the effect persist and amplify?

## Setup and estimand
Municipality-level (2011 boundaries) outcomes in Styria, Austria. Treatment: municipality seized by the Red Army versus by US/UK troops on either side of an arbitrary line of contact (May 9 to July 22, 1945). Estimand: local average effect of Red Army seizure at the line of contact on population growth since 1939, communal tax revenue per local employee (2010-2012 average, proxy for labor productivity), sector shares and machinery. Designs: pairwise regressions with contiguous municipality pairs and pair fixed effects (equation 1), spatial RD with distance (single-dimensional) or longitude/latitude (multi-dimensional) forcing variable, cubic or quadratic polynomial, border-segment fixed effects, geography controls (equation 2), pairwise difference-in-differences and event study (equation 3), synthetic control for Graz, matching for machinery.

## Data
Hand-digitised archival censuses and statistics (1934, 1939, 1946 food-voucher counts, 1951, 1961, births/deaths 1951-1971) plus Statistik Austria STATcube data (1971-2011, communal tax 2010-2012, workplaces 2011); 542 Styrian municipalities (2011 territorial status), 191 in the RD sample (within 20 km of the line of contact), 48 municipalities in 90 pair observations; agricultural machinery 1953 and 1962 at court-district level (38 units); treatment assignment from Red Army checkpoint reports in Iber et al. (2008). Access: public aggregate statistics plus self-compiled archival data (availability of the compiled file not stated in the text).

## Methods
OLS with pair fixed effects, clustered by pair; RD with polynomial in distance or in coordinates, border-segment and geography fixed effects, Conley spatial standard errors; bandwidth selection by Calonico-Cattaneo-Titiunik (CCT) with robust bias-corrected checks; balance tests; placebo (pseudo) lines of contact; pairwise DiD and event study; synthetic control with permutation-style placebo gaps (Abadie et al.); multiple-testing adjusted p-values (List et al. 2019, Barsbai et al. 2020 adaptation); propensity score matching for machinery.

## Assumptions (as stated or clearly required)
- Potential outcomes are continuous at the line of contact absent treatment
- The line of contact was quasi-random: no strategic fighting, negotiation or local resistance near it
- No other discontinuity at the line (administrative or historical borders, rivers, policies) after July 1945
- Treatment is assigned correctly at municipality level from checkpoint reports; migration across the line was free after the Red Army left
- Spatial dependence is adequately handled by Conley standard errors (RD) and pair clustering (pairwise)
- Tax revenue per employee in 2011 proxies labor productivity

## Evaluation design
Balance tests on 16 pre-WWII covariates (Table 1); pre-trend discontinuities in 1869-1939 population; alternative polynomials and bandwidths (10, 15, 25, 30 km); rdrobust; spatial cutoffs for standard errors; 36 pseudo-line estimates; controls for bombing, dismantling, highways and EU funds; DiD; synthetic control for Graz with a donor pool of 30 cities; matching for machinery.

## Key results (with numbers)
- Pre-WWII population growth is smooth: Table 2 column (1) pairwise -1.19 (6.14), single RD -0.24 (7.49), multi RD 1.57 (7.11)
- Immediate decline 1939-1946: pairwise -17.60***, single RD -11.18***, multi RD -6.43*; 1939-1951: -13.80***, -11.60***, -9.74***
- Population 1939-2011: pairwise -23.71*** (7.66), single RD -25.70*** (9.52), multi RD -22.14*** (7.91); 1951-2011: -11.42*, -14.23**, -11.87*
- Tax revenue per local employee (euro, Table 3 column 1): pairwise -153.29*** (45.96), single RD -106.71* (59.30), multi RD -74.22 (55.60); with all controls -149.31***, -99.61***, -57.35 (43.72)
- Text puts the tax gap at 14% (57/410 in Panel C) up to 32% (139/431 in Panel A)
- Age effects 1939-1951 (Table 4 Panel A): below 20 -22.43***, ages 20-65 -10.98***, above 65 -6.47 (5.13)
- Annualized natural population growth pooled 1951-2011: -0.19*** (0.06), total effect -11.17% over 60 years; marriages -0.22***
- Sector shift 1951: agriculture 4.20***, industry -4.19***; 2011 workplace share agriculture 7.68**, services -8.94**
- Machinery 1953 (Table 6): tractors all -9.98**, 1962 -34.70**
- Difference-in-differences: annualized relative decline 0.46%, text computes about 33% for 1939 to 2011
- Back-of-envelope: about one third of East Germany's relative shrinkage of 75% attributed to post-war population shock of 22 to 25%

## Stated limitations
- Municipal capital stock and informal looting cannot be measured; only agricultural machinery at court-district level is available
- Multi-dimensional RD tax estimates are imprecise; inference becomes ambiguous when the spatial cutoff for standard errors is increased
- Small RD samples limit precision in subsamples and at 10 km bandwidth
- Recent (post-2015) municipality mergers prevent a sharp RD with current data
- Sector shares by head of family do not map one to one into workplaces; tax per employee is likely an upward-biased proxy of the productivity gap

## Stated future work
Not stated explicitly; the conclusion points to the relevance for post-conflict reconstruction (Ukraine) and return migration policy.

## Claims and support
- Red Army seizure caused an immediate relative population decline of about 12%, amplified to about 25% by 2011 | application (RD, pairwise) | Table 2, Figure 5
- Amplification comes from age-selective migration and lower fertility/higher mortality afterwards | application with argument | Table 4 Panels A and B
- Seized municipalities have lower labor productivity proxied by tax per employee | application | Table 3, at least 15% per conclusion
- Lag in sector structure and machinery reflects skill-specific migration and hampered investment | application | Tables 5 and 6, Figure 7
- Bombing and official dismantling do not explain the discontinuity | application | Tables C.12, C.13 (appendix, partly read)
- The line of contact is as good as random | argument plus balance tests | Section 4.3, Table 1, Appendix A
- Soviet legacy of occupation alone cannot explain the East-West divide; about one third of Germany's shrinkage is due to the post-war shock | argument (back-of-envelope) | Conclusion, footnote 47

## Reader notes
- [reader note] The text says the 32% tax gap is 139/431 in Panel A, but Table 3 column (6) Panel A prints -149.31 and the baseline column prints -153.29, so 139 matches neither; the stated range is not reproducible from the printed table (reporting).
- [reader note] The text says there are no significant discontinuities of covariates 'in all RD setups' except distance to Graz, but Table 1 Panel C also shows sea level -141.15* and Panel A shows sea level -196.37***, Farms<10ha 10.37**; 16 covariates by 4 panels without multiplicity control, and the balance exercise has no joint test.
- [reader note] The pairwise design repeats a municipality in every pair it belongs to (48 municipalities, 90 observations) yet clusters by pair; units sharing a member are not independent, so pair-level clustering understates variance; dyadic or multiway clustering (Cameron, Gelbach and Miller 2011; Aronow, Samii and Assenova 2015) would be the appropriate comparison.
- [reader note] Cubic polynomials in distance or coordinates fitted on 191 spatially dependent observations are the kind of high-order global polynomial Gelman and Imbens (2019) advise against; the 20 km window is also a fixed choice, with the CCT bandwidths 'close to 20 km' only on average. Conley errors with a single cutoff and the Kelly (2019) critique mean nominal coverage is not demonstrated.
- [reader note] Treatment is assigned at the municipality (centroid) level but the line crosses municipalities (three divided units excluded, some farms reassigned); a few arbitrary decisions (River Enns, connecting roads) are acknowledged, so the as-if-random claim holds mainly at the contact points, not along the whole line.
- [reader note] The line of contact bundles rape, looting, dismantling and fear; the paper shows by exclusion that bombing and dismantling are not the channel, but 'hostility' as a single treatment is not separable from fear-driven selective migration itself; the estimate is a total effect of seizure, not of hostile acts.
- [reader note] The mechanism section infers migration from age-structure of residents and from natural growth, not from flows; the age-cohort results 1939-1951 mechanically include cohort ageing and war deaths, and the 60-year total effect multiplies an annual percentage-point difference by 60 (linear, no compounding of a shrinking base) and is said to match 'one to one' the 1951-2011 column, which prints -11.42 (pairwise) and -14.23 (RD), not -11.17.
- [reader note] The 1946 population counts are food-voucher counts under rationing and refugee registration; any difference in registration or ration rules across the line would be a discontinuity in measurement and would feed straight into the immediate 12% effect. Not discussed.
- [reader note] Tax per employee divides a payroll tax (with allowances, public sector and self-employed excluded) by employees located in the municipality; an agricultural share difference alone can mechanically change the ratio, and the controls are post-treatment ('bad controls' the author rejects elsewhere in Section 4.1).
- [reader note] The multiple-testing claim that population and productivity are the main outcomes (Table C.18) rests on appendix output not read here; the multi-dimensional RD on tax is not significant in Table 3 Panel C (-74.22, standard error 55.60), so the headline productivity effect depends on the specification.
- [reader note] The method (geographic RD with Conley errors, pairwise border design) has survey uses where area-level outcomes come from a sample rather than a census, since the paper treats municipal counts as exact; see questions.
