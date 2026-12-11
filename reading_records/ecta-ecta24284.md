---
paper_id: ecta-ecta24284
doi: 10.3982/ecta24284
title: Genetic Prediction and Adverse Selection
authors: ["Eduardo M. Azevedo", "Jonathan P. Beauchamp", "Richard Karlsson Linn\u00e9r"]
journal: Econometrica
date: 2026-09
source_url: https://hdl.handle.net/1887/5006940
source_version: published version (Econometrica 94(5)), Leiden University repository copy, CC BY 4.0
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplemental Appendix (PGI protocol, risk factor coding, multiple-disease extension, HRS analysis, equilibrium model details) not in text file", "Figures 1-4 are only seen through captions and text", "Table I is flattened by extraction; column alignment inferred", "Replication package not seen"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How much adverse selection would arise in critical illness insurance if insurers may underwrite only on nongenetic risk factors while consumers also know a polygenic index (PGI), either today's or a future one with predictive power set by heritability?

## Setup and estimand
Each consumer has loss L (disease by age 65), current PGI Gc, future PGI Gf and nongenetic covariates W. Private risk is R = P(L=1 | G, W). Insurers use W only to form risk classes; the standard risk class is consumers whose W-based risk is between 0.75 and 1.25 times the average. Selection is summarised by Hendren's implicit tax t(r), and the headline statistic is t80, the minimum implicit tax up to the 80th percentile of risk in the class. Four information scenarios: 1 (W only), 2 (W plus current PGI), 3L (future PGI with R2 equal to SNP heritability), 3U (future PGI with R2 equal to twin heritability). Contracts: seven single-disease and two multiple-disease (male, female) lump-sum contracts bought at age 35 covering to age 65.

## Data
UK Biobank, about 500,000 people aged 40 to 69 at recruitment (2006 to 2010) with genotypes and linked NHS electronic health records; analysis sample restricted to 446,570 participants of European ancestry passing quality control; disease-specific N between 181,902 (prostate cancer, males) and 410,686 (coronary artery disease, type 2 diabetes). Disease coded by Phecodes. PGIs built with PRS-CS from the largest GWAS not overlapping UKB. Robustness: Health and Retirement Study (about 20,000 individuals, mostly self-reported health). Heritability inputs from earlier published studies (Table I). UKB access is controlled-application (restricted); HRS access is by application; heritabilities are published figures.

## Methods
- Additive linear genetic model with a noisy PGI: Gc = Gf + noise, Gf = W theta + V, both Gaussian.
- Probit disease model in Gf and W (liability threshold).
- Theorem 1: the model is identified from the distribution of (L, Gc, W) plus a known R2 of the future PGI (heritability). Proof uses Gaussian updating (Lemma 1) and a probit-in-Gc representation.
- Estimation: probit of L on Gc and W, linear regression of Gc on W, then closed-form back-out of the structural parameters; MLE separable, delta-method standard errors.
- Risk distributions for Scenarios 3L and 3U by drawing Gf 10 times per person from its conditional distribution; age set to 65 and age-dependent covariates set to expected values at 65.
- Implicit tax computed within the standard risk class; 95% confidence intervals by bootstrap with 200 draws.
- Robustness: HRS replication; calibrated Einav-Finkelstein-Cullen equilibrium model; partial take-up of 10% and 50%.

## Assumptions (as stated or clearly required)
- Assumption 1: W has full-spanning support
- Assumption 2: Gf is Gaussian given W
- Assumption 3: Gc is Gf plus independent Gaussian error with unit variance of Gc; GWAS independent of UKB
- Assumption 4: linear probit disease model; Gc has no information beyond Gf
- Assumption 5: R2 of the future PGI on the liability scale equals a known heritability
- Consumers rationally combine PGI and nongenetic information
- Consumers buy at age 35 and hold to 65; lapse and discounting ignored
- Cross-sectional UKB ages stand in for a cohort followed from 35 to 65
- Full take-up in Scenarios 2 to 3U (relaxed in Section 6.3)
- Nongenetic prediction does not improve in the future

## Evaluation design
No simulation study. Application to UKB with four information scenarios compared against Hendren's (2013) benchmark ranges of t80 for market segments that functioned and that unraveled. Robustness through HRS replication, a calibrated equilibrium model for the HRS coronary artery disease contract, and partial take-up scenarios.

## Key results (with numbers)
- Prostate cancer case: t80 is 6.3% in Scenario 1, 59.8% in Scenario 2, and between 86.8% and 426.9% in Scenarios 3L and 3U. In 3L the 5th and 95th percentile risks are 0.4% and 16.5%; in 3U, 31.4% at the 95th percentile.
- Hendren benchmarks: t80 of 7 to 35% for functioning markets and 43 to 83% for markets that had unraveled.
- Scenario 2 t80 ranges from 17.9% for coronary artery disease to 117.9% for Alzheimer's disease; colorectal cancer 26.5%, breast cancer 36.9%, schizophrenia 42.1%, type 2 diabetes 37.0%.
- Scenario 3L: t80 from 57.5% for breast cancer to >1,000% for Alzheimer's disease. Scenario 3U: above 100% for all seven diseases and >1,000% for three (Alzheimer's, schizophrenia, type 2 diabetes).
- Multiple-disease contracts, males: t80 30.8% (Scenario 2), 54.4% (3L), 243.9% (3U); females: 26.7%, 45.6%, 145.6%. Male 5th and 95th percentile risks are 7.8% and 50.4% in 3L and 0.7% and 91.3% in 3U.
- Without individual underwriting, Scenario 1 t80 is for example 98.3% for coronary artery disease and 379.4% for schizophrenia; in the standard class it is 5.8% to 9.0%.
- Incremental R2 of the PGI over W in 3L: 26.2 pp for Alzheimer's, 15.8 pp for schizophrenia, 10.8 pp for coronary artery disease.
- HRS coronary artery disease analogue: t80 18.9% (current), 51.8% (3L), 96.0% (3U).
- Equilibrium model: share buying falls to 21.4% in Scenario 2 from a calibrated 30%, and to zero in 3L and 3U.
- Partial take-up: low (10%) gives little selection; at 50%, t80 remains high for all single-disease contracts in 3L and 3U.

## Stated limitations
- Heritability-based future PGI power is an assumption, not a statistical bound, and timing is unknown
- Contract is stylised: 30-year one-time contract, no lapse, no discounting
- Estimation uses people of different ages rather than a cohort observed from 35 to 65
- Assumption 2 may fail for Alzheimer's disease because of APOE; checked via multiple-disease results excluding it
- European ancestry only
- Risk preferences and equilibrium ignored in the main analysis; equilibrium model is parsimonious
- Nongenetic prediction assumed not to improve
- Other insurance lines (life, health, long-term care) not analysed

## Stated future work
- Optimal policy design for the critical illness insurance market
- Extension to life, health and long-term care insurance

## Claims and support
Model is identified from observed data plus heritability | proof | Theorem 1, Appendix A
Noticeable selection with current PGIs if widely adopted | application | Table IV, Scenario 2
Potentially crippling selection with future PGIs, including multiple-disease contracts | application | Table IV, Scenarios 3L and 3U
Selection across single-disease contracts is driven by the PGI's incremental predictive power | argument | Section 5.2 with Table IV Panel B
Results replicate in the HRS | application | Section 6.1
Future PGIs lead to market unraveling in an equilibrium model | simulation | Section 6.2, Figure 4
Selection remains high at 50% take-up | application | Section 6.3
Bans on genetic underwriting are sometimes Pareto dominated | argument | Introduction and Section 6.5

## Reader notes
[reader note] Scenarios 3L and 3U are not estimates but conditional projections: their level rests entirely on Assumption 5, with R2 of the future PGI equal to SNP or twin heritability. Table IV shows a large spread between the two scenarios, so the bounds are very wide; no statement about timing is possible.
[reader note] The 200-draw bootstrap covers sampling variation in UKB only. It cannot reflect uncertainty in the published heritability inputs (the paper calls them ballpark figures from nonuniform methods) or noise in the PGI weights. Confidence intervals for Scenarios 3L and 3U are therefore too narrow for the stated purpose, and no interval is reported in the extracted text for Table IV.
[reader note] t80 is a ratio whose denominator is the risk at the margin; the paper admits it explodes for rare diseases (Alzheimer's, schizophrenia). The >1,000% entries are then not comparable with Hendren's ranges, and the bootstrap of a statistic with a near-zero denominator is unreliable.
[reader note] In the proof of Theorem 1, Part 2 uses one liability variance Var[L] for both R2c and R2f, but footnote 11 defines each pseudo-R2 with the variance of the liability in that reduced regression, which differs between Gc-only and Gf-only probits. The step R2c/R2f = Var[Gf] needs to be checked under the footnote 11 definition (my reading, not verified); a small simulation would settle it.
[reader note] Reporting: the text gives the population average prostate cancer risk as 0.0547, while the Figure 1 caption gives 0.0521 for the average in the standard risk class and Table IV gives 5.5% and 5.2%; these are probably different objects but the text labels are confusing. The sample is described as 446,570 European-ancestry participants, while Table II Panel B uses 415,847. Case shares in Table II Panel A do not obviously match cases over N in Table IV for several diseases (for example breast cancer and prostate cancer), possibly because of different samples or age restrictions; this is not explained in the extracted text.
[reader note] UKB is a volunteer cohort (healthy-volunteer selection, European ancestry only). Selection into UKB can bias disease risk and PGI-disease associations, and nothing like inverse-probability weighting to the UK population (cf. Fry et al. 2017 on UKB representativeness) is applied. Applying implicit tax results to the insurance-buying population needs a further step.
[reader note] Take-up is treated as an exogenous share of consumers who know their PGI; if testing is itself driven by risk or by family history, take-up correlates with R and selection could be larger or smaller than in the random take-up scenarios.
[reader note] The Gaussian assumption for Gf conflicts with large-effect variants (APOE, BRCA), which the paper concedes; a mixture model would change the tail of R and hence t80. The cross-sectional age trick (age set to 65, covariates imputed at 65) assumes cohort effects and period effects in risk factors are absent.
