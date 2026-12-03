---
paper_id: jrsssa-qnaf060
doi: 10.1093/jrsssa/qnaf060
title: Estimating methane emissions from the upstream oil and gas industry using a multi-stage framework
authors: ["Augustine Wigle", "Audrey B\u00e9liveau"]
journal: JRSS A
date: 2026-04
source_url: https://arxiv.org/pdf/2407.08827
source_version: arXiv preprint v1 (submitted version, 11 Jul 2024), CC BY-NC-ND; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-4 (only captions seen; Figure 2 point estimates and intervals not readable)", "Supplementary information SI 1 (true variance formulas, derivations, simulation study of coverage and Hajek bias) and SI 2 (R tutorial) not in the text file", "Several equations garbled by extraction (Hajek variance, Eq. 19 and the SRS variance forms); checked only for structure", "Algorithm 1 is present but the pseudo-code layout is flattened"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can measurement-based methane inventories from aerial surveys of oil and gas facilities be estimated, with analytic variances and a variance breakdown by source, by treating the survey as a multi-stage probability sample in which non-detection is nonresponse, instead of the nested Monte Carlo and mirror-match bootstrap now in use?

## Setup and estimand
Target T is the provincial total emission rate of measurable methane: components summed over the year, each component's rate averaged over passes within day and over days. Stage I selects components (via facilities, stratified), stage II selects survey days, stage III is detection per pass (Poisson sampling with probability from a published detection function of true rate, altitude and wind). Measurement error is handled outside the design by a superpopulation model for the true rate given the measured rate; the target then becomes the total expectation tau over design and measurement model. Only measurable emissions (non-zero detection probability) are covered.

## Data
Aerial gas-mapping LiDAR survey of upstream oil and gas facilities in British Columbia, Canada, in 2021, with 543 unique components, 1171 passes with successful detections, one to five passes per day per component (median two). 18 strata from Petrinex facility subtypes after merging so each has at least 10 sampled facilities; population sizes from Petrinex (June or September 2021). Emissions in kg/h per pass, results in kt/y. Access: full data restricted (provided by BC OGRIS and the Methane Emissions Research Collaborative); a subset is public in the R package methaneInventory.

## Methods
- Horvitz-Thompson style three-stage estimator (Eq. 5) and Sarndal-type variance (Eq. 6-7) with Wald 95% interval (Eq. 8), plus stage-wise variance shares (Eq. 9-11) truncated at zero.
- Detection corrected by inverse probability weighting (IPW, Eq. 12-13), or by a Hajek ratio estimator (Eq. 18) which requires conditioning stage II on at least one detection, giving modified inclusion probabilities (Eq. 14-17) and mean imputation of the day-level detection probability when some passes were missed (Eq. 20).
- Stage I: components in sampled facilities, treated as post-stratified SRS of facilities within strata (cluster sampling with all components surveyed; Eq. 21-22). Stage II: SRS of d_p days from D days (D = d_p, or 365).
- Measurement error: log-logistic distribution of true rate given measured rate (mean 0.918 times the measurement); either multiply by that factor, or Algorithm 1 Monte Carlo with B = 8000 draws, total variance as sum of measurement and stage components (Eq. 28).
- Wells treated by splitting site emissions equally among wells (Appendix B). Components with no detections are set to zero; single-day components get the pooled stratum variance.

## Assumptions (as stated or clearly required)
- First and second order inclusion probabilities of all stages are known; BC survey is analysed as if probability sampled
- Facilities are a post-stratified SRS within stratum (stratum sample size treated as fixed); components in different strata independent
- Surveyed days are an SRS of the days in the year, and the number of survey days per component is effectively fixed
- Detection is independent between passes given true rate, altitude and wind; detection function known without error
- Log-logistic measurement model known without error
- Components with no detection emit zero
- Wald intervals rely on approximate normality
- No facility has zero inclusion probability (northern facilities are not systematically different)

## Evaluation design
Application to the BC 2021 data in eight configurations (IPW or Hajek, D = d_p or D = 365, bias-correction factor or Monte Carlo measurement model) compared against the published nested Monte Carlo inventory. A simulation study mimicking the BC data (reported in SI 1, not seen) is cited for Hajek bias and Wald coverage. Convergence of the Monte Carlo was checked graphically.

## Key results (with numbers)
- Largest estimate 119.0 kt/y (Hajek with measurement uncertainty); smallest 107.9 kt/y (IPW, no measurement uncertainty).
- IPW with stage II ignored and measurement uncertainty included is very similar to the nested Monte Carlo result of Johnson et al. [2023].
- IPW with stage II and measurement uncertainty, per stratum (Table 2): population total 113.01 kt/y with total variance 150.08 (variance parts 100.02, 31.24, 1.80 for stages I, II, III and 17.01 for measurement).
- Compressor stations 45.49 kt/y, 40.3% of the total; sweet gas plants 15.2%, wells 13.1%, effluent multi-well gas batteries 13.0%; the remaining strata 18.4%. Top four strata exceed 80% of the total. Lowest non-zero stratum, tank farms and natural gas liquids, 0.03 kt/y.
- Stage I is the largest variance source, then stage II; detection is the smallest at provincial level. Low-emitting strata have relatively more measurement and detection variance.
- Measurement Monte Carlo raises both point estimate and variance relative to the bias-correction factor, attributed to right skew of the true-given-measured distribution.
- Computation: 8000 Monte Carlo iterations versus 10 8 for the nested approach.
- Coverage in simulation (SI 1): 88% for sweet gas plants against nominal 95%, and above 92% for most strata and the provincial total when stage II is accounted for.
- Hajek variance estimates exceeded IPW for the province and for 10 out of 16 strata.
- 17 components were surveyed only once and 208 components have one day with non-zero measurements.
- First quartile of the estimated probability that a second survey day occurs is 1.00.

## Stated limitations
- Only measurable emissions estimated; unmeasurable emissions need other methods
- Stage I and II designs are simplifications: second survey day depended on detections at the site, days cover a short period without seasonal variation, and some remote facilities had zero inclusion probability
- Wald intervals may under-cover with skewed emissions and small stage II and III sample sizes
- Benefit of Hajek over IPW unclear and it distorts variance decomposition
- Sample and population sizes differ from the earlier published analysis

## Stated future work
- Investigate which strata and population features favour the Hajek estimator
- More realistic stage II designs (temporal dependence) and formal pre-planned sampling designs for future surveys
- Use the variance formulas to plan allocation of facilities and days
- Adaptation to other detection technologies given their detection and error functions

## Claims and support
Estimators are approximately unbiased with respect to the three-stage design: argument (design-based theory from Sarndal et al. and Wu and Thompson) | Section 3.2-3.3, SI 1
IPW matches the nested Monte Carlo inventory at much lower computational cost: application | Section 4, Figure 2, Section 5
Variance can be decomposed by stage and stratum to guide design: application | Table 2, Figures 3-4
Wald intervals have adequate coverage for the provincial total: simulation | SI 1 (not seen), Section 5
Hajek estimator improves efficiency: none (data show larger variance than IPW, authors say unclear) | Section 5
Bias-correction factor is insufficient to capture measurement error: argument (right skew) | Section 4
Strata merged to at least 10 units give stable estimates: citation | Kish, Westfall et al. cited in Section 3.4.1

## Reader notes
[reader note] Stage II is modelled as independent SRS of days per component, but all components at a facility are surveyed on the same days. Day-level selection covariances between components of one facility are ignored in the variance (Eq. 6 treats stage II as independent across stage I units), which probably understates variance when emissions are correlated within facility and day.
[reader note] The second survey day was triggered by detections at the site, so d_p is random and informative; the paper only argues that d_p is effectively fixed using a conservative gamma_p that replaces site by facility. Design-unbiasedness in stage II is therefore not established.
[reader note] The three-stage design unbiasedness is relative to a design that the survey did not use: facilities south of the 58th parallel were all surveyed, so stratum nh/Nh is not a random sampling fraction. Treating it as post-stratified SRS leaves coverage bias for the north untested; this is a selection problem (non-probability, frame undercoverage) and the paper offers no sensitivity analysis.
[reader note] Measurement model and detection function are treated as known; estimation error in both (controlled-release fits) is ignored. The detection probability is evaluated at the measured or drawn rate, so IPW weights 1/phi(Y) are nonlinear in Y; the Jensen effect likely explains why Monte Carlo raises the point estimate relative to the factor 0.918, but this is asserted not shown, and the claim that the estimator is unbiased for tau needs phi evaluated at the true rate.
[reader note] Table 1 lists 18 strata and Table 2 reports 16 plus the population row; the two zero strata are omitted and are assigned zero emission with zero variance, a conservative-sounding choice that is actually anti-conservative for variance (a zero-detection stratum with few passes still has uncertainty). Same for components with no detections.
[reader note] The Mixed OG Battery stratum has sample size 16 and population size 16, so stage I variance is zero by the finite population correction, consistent with the 0.00 entry, but stage I variance for strata with tiny n/N subtlety is estimated from as few as 10 facilities; Wald interval with design-based variance from 10 clusters has few degrees of freedom and a t or Satterthwaite reference would be more defensible.
[reader note] Stage-wise shares (Eq. 9-11) use truncation at zero and a residual definition of the stage I term, which biases the shares for small stage II and III samples; and Equation 28 averages variance estimates over Monte Carlo draws but treats stage variance and measurement variance as additive, which holds only by the law of total variance if the draws are independent of the design.
[reader note] Possible text inconsistency: the abstract of the Hajek discussion says the estimator reduces variance in cases with variable sample size, yet Section 5 reports larger variance than IPW; the authors attribute it to an upward bias from the SI simulation, unseen here. Also the Hajek variance requires mean-imputed phi, which is a plug-in not covered by the stated unbiasedness.
[reader note] Known results: the stratified, cluster and Poisson-detection variance structure follows Sarndal, Swensson and Wretman (1992); inverse-probability weighting for detection is Horvitz-Thompson as in Wu and Thompson (2020), and heavy-tailed emissions (two outliers above 200 kg/h) imply the Wald interval is dominated by a few units, as in skewed-population coverage results of Cochran (1977).
