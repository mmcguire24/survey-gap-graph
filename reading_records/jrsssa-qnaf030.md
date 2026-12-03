---
paper_id: jrsssa-qnaf030
doi: 10.1093/jrsssa/qnaf030
title: Real-time modelling of the SARS-CoV-2 pandemic in England 2020–2023: a challenging data integration
authors: ["Paul J Birrell", "Joshua Blake", "Joel Kandiah", "Angelos Alexopoulos", "Edwin van Leeuwen", "Koen Pouwels", "Sanmitra Ghosh", "Colin Starr", "Ann Sarah Walker", "Thomas House", "Nigel Gay", "Thomas Finnie", "Nick Gent", "Andre Charlett", "Daniela De Angelis"]
journal: JRSS A
date: 2026-04
source_url: https://ora.ox.ac.uk/objects/uuid:1918cbbf-7e10-454b-87ce-9cb77011fccc/files/sgb19f809w
source_version: author accepted manuscript, institutional repository, CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-7 (only captions and text descriptions seen)", "Online Appendix sections A-E (model equations, MRP prevalence model, MCMC details, regional and deaths-vs-admissions comparisons) not in the text file", "some equations garbled by extraction (Eq. 3 logit formula, Eqs. 6-9)", "Table 1 prior values partly extracted without column alignment"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How can a single Bayesian transmission model for England be kept running in real time over three pandemic years by adding data streams (deaths, hospital admissions, serology, vaccination, and survey-based prevalence), and what do its outputs say about severity, reproduction numbers and vaccine impact? A secondary question is how much the large household survey prevalence stream matters to the estimates and to their timeliness.

## Setup and estimand
Age (8 groups) by region (7 NHS regions) deterministic compartmental model (S, two E, two I, R split into R+ and R-, later stratified by vaccine dose and with waning states W and WS), run on a 0.5 day grid. Latent targets: daily infections, PCR-positive prevalence, time-varying infection-hospitalisation/fatality ratios, effective reproduction numbers by region, immunity profile and reinfection share, and counterfactual infections and admissions averted by vaccination. Transmission intensity follows a region-specific log random walk.

## Data
- ONS COVID-19 Infection Survey (CIS): randomly selected private households, RT-PCR testing, recruited 26th April 2020 to 31st January 2022 with follow-up to March 2023; raw data only inside the ONS secure environment, so the model uses daily age-by-region MRP posterior means of PCR-positive counts with posterior SDs (aggregate only)
- UKHSA line list of deaths within 60 days of a positive PCR test (restricted)
- NHS Blood and Transplant serology: 13,478 samples (EuroImmun, 26th March to 21st May 2020) and 216,243 samples (Roche-N, 25th November 2020 to 17th March 2023), dated 25 days after sampling (restricted)
- National Immunisation Management Service vaccination counts by age, region, dose and vaccine type, dated 21 days after dose (restricted)
- NHS SitRep admissions (from 19th March 2020) joined to SUS hospital data up to 5th May 2021 (restricted)
- Google mobility, UK Time Use Survey and DfE school attendance for contact matrices (public or licensed)
- Code is public on GitLab; data available only on request to UKHSA

## Methods
Bayesian evidence synthesis. Prevalence enters via a Bayesian melding likelihood: the log of the modelled PCR-positive count is compared with the log-count MRP estimate treated as normal with the attached SD, using estimates only every 14 days because of strong autocorrelation. Serology uses sensitivity and specificity Beta priors; deaths or admissions are negative binomial with a convolution of infections and a severity ratio that has changepoints about every 100 days and logistic transitions over thirty days. Vaccination is leaky, with efficacy against infection and against severe disease piecewise constant by variant era and mRNA versus non-mRNA weighted by cumulative doses. Reproduction numbers come from the dominant eigenvalue of a next-generation matrix and are decomposed into versions without susceptible depletion and without contact change. Inference by an adapted Adaptive Metropolis with Global Scaling sampler over 692 parameters by March 31st 2023, with global parameters updated as one block and regional blocks in parallel.

## Assumptions (as stated or clearly required)
- Leaky vaccine protection; infectiousness and infection duration independent of vaccination status; vaccination probability independent of disease state and infection status
- Fixed distribution of time from infection to hospitalisation over the whole period
- Static population: no ageing or non-COVID mortality
- Contact matrices fixed before the March 2020 lockdown
- Vaccination does not change transmissibility given infection
- CIS MRP estimates are unbiased for population PCR positivity and can be treated as independent normal data every 14 days
- Blood donor serology is informative about infection after accounting for assay sensitivity and specificity
- Immune-to-susceptible transfer after Omicron is set ad hoc (waning time temporarily five days)

## Evaluation design
Descriptive reconstruction of the epidemic and goodness-of-fit plots for admissions, prevalence and serology in two regions (East of England and North West). Counterfactual simulation from posterior samples with vaccine efficacies set to zero. Sensitivity analysis at three analysis dates (end of March 2021, 2022, 2023) times three prevalence data levels (full, last 8 weeks removed, none), with the full 2023 run as gold standard and peak size and timing compared for each variant wave. No simulation with known truth and no formal out-of-sample forecast evaluation is reported.

## Key results (with numbers)
- Cumulative infections to 31st March 2023 in England: 109.6 (109.1–110.2) million, attack rate 98.6%(98.5%–98.7%)
- 49.7% (49.4% – 49.9%) of all infections are re-infections; the re-infection share reaches 96.0% (95.5%–96.5%) on 2023-03-31 (Table 3)
- 25.8M (25.6M–25.9M) cumulative infections by 1st December 2021; Omicron variants responsible for 76.5% (76.4%–76.6%) of all infections
- Severity ratio Delta / Alpha: 1.8 (1.7–1.9) under 45, 3.2 (3.0–3.4) for 45-64, 2.4 (2.2–2.6) for 65-74, 2.0 (1.9–2.1) for 75 and over; Omicron / Delta: 0.41 (0.39–0.42), 0.14 (0.13–0.15), 0.21 (0.20–0.22), 0.28 (0.27–0.29)
- March 2020 lockdown cut regional R from the range 3.4 to 5.4 down to the range 0.38 to 0.96 in early April
- Posterior mean duration of PCR positivity 11.10 (11.03, 11.16) days
- By 1st October, 2021, 25.5M (25.3M–25.7M) infections had been prevented by vaccination (the admissions figure is printed as (–))
- Assumed waning duration dw = 534 days before Omicron, set temporarily to dw = 5 days at Omicron, giving a mean protection duration of dw = 117 days
- Sensitivity: with no prevalence data the peak sizes differ considerably between years; the Omicron BA2 admissions peak is dated 01/04/22 in the gold standard, 07/04/22 in the 2022 analysis, 09/04/22 with eight weeks of prevalence removed and 11/04/22 with none
- Never-infected susceptible share of 5-14 year olds on 31 March 2023 is 0.0076% (95% credible interval (CrI), 0.0060%– 0.0097%)

## Stated limitations
- Contact patterns were changing before the lockdown but were only modified from the lockdown onwards
- Static population without ageing or non-COVID mortality, which pushes infections to younger ages and overstates reinfection
- Fixed infection-to-hospitalisation delay despite changing testing policy and variants
- No effect of vaccination on transmissibility; Omicron immunity loss imposed ad hoc
- IHR may be affected by changing hospital testing practice; blood donor serology may not represent population strata
- The sensitivity analysis is an initial attempt; misspecification of the MRP prevalence model was not studied

## Stated future work
- In-depth studies of the value of each data stream for nowcasting, projections and identifiability
- Study of misspecification of the MRP prevalence model, e.g. stratifying by vaccination status
- Include demography, finer spatial resolution and time-varying parameters
- Online inference methods to keep real-time delivery feasible as complexity grows

## Claims and support
- Inclusion of prevalence data is necessary for stable estimation of infection peaks | simulation | Section 4.1, Figure 7, one analysis per cell, no replication
- Omicron waves were driven by immune escape rather than higher transmissibility | argument | decomposition RW and RB in Section 3.2, conditional on the assumed waning transfer rate
- Vaccination prevented 25.5M infections by 1st October 2021 | application | counterfactual with efficacies set to zero, assumes no behavioural or policy response
- Model fits admissions, prevalence and serology well | application | Figure 5 for two regions, graphical only
- Delta more severe than Alpha, Omicron less severe than Delta | application | Table 4
- Adaptive MCMC reaches convergence on 692 parameters | citation | Andrieu and Thoms 2008 and the Online Appendix, no diagnostics in main text
- The CIS estimates correct for non-representative participation | citation | Pouwels et al. 2021 MRP, Appendix C

## Reader notes
- [reader note] The CIS MRP posterior means are used as data in a melding likelihood with independent normal errors every 14 days. The MRP estimates are smoothed over time and share a common prior across regions and ages, so the independence assumption and the use of only the posterior SD understate dependence; interval coverage of downstream credible intervals is not checked. The very narrow intervals in Tables 2 and 3 (for example 0.0% to 0.0% for the proportion of re-infections on 2020-03-23) suggest the model is conditional on fixed structural choices and does not carry model uncertainty.
- [reader note] Text inconsistency: Section 1 refers to a Section with the label '??' for the sensitivity analysis. The sensitivity analysis lists peaks for 'wild-type, Alpha, Beta, Omicron BA1 and Omicron BA2' but then discusses the Delta wave; Beta looks like a slip. The vaccination impact line prints '(–)' for admissions prevented. Lockdown dates have wrong ordinals ('23 th', '2 th').
- [reader note] The attack rate of 98.6% sits oddly with the claim that 96.0% (Table 3) of the latest infections are reinfections while overall 49.7% are; these are compatible only because of heavy Omicron reinfection, and both depend on the ad hoc dw choice of 5 days. Waning durations 534 and 117 days are fixed from external studies (85% and 19% protection over six months), not estimated, so the reinfection count is largely assumption-driven. Structural identifiability of waning versus transmissibility from prevalence and admissions is not shown.
- [reader note] The Omicron conclusion that RW drops and increase in incidence is driven by boosted susceptibility is explicitly conditional on an assumed transfer rate; the authors admit a lower value could lessen the drop. This is a sensitivity analysis worth running (TEST.sensitivity).
- [reader note] The prevalence sensitivity study has one run per cell (three dates by three data levels) and uses the 2023 full run as a gold standard that shares the same model and priors, so it measures agreement rather than accuracy; also the 2021 runs use deaths and the EuroImmun serology, so data level is confounded with data composition. No Monte Carlo error or replicate epidemics are used. A simulation with known truth is the natural design.
- [reader note] Serology: the stated bias of blood donor samples (not under-18s or over-70s; vaccinated-leaning donors) is discussed only qualitatively. Rogan-Gladen style corrections with the Beta sensitivity/specificity priors given in Table 1 could bound the infected fraction. Observed seropositivity lying outside predictive intervals in 2021 is read as donor selection, but model misspecification of waning antibody is an alternative explanation.
- [reader note] No goodness-of-fit statistic or posterior predictive p-value is given (Figure 5 is graphical, two of seven regions in the main text), and no out-of-sample nowcast scoring, although the model is positioned as a real-time forecaster. MCMC convergence diagnostics for 692 parameters are not in the main text.
- [reader note] Counterfactual vaccine impact assumes no behavioural or policy response; the authors stopped reporting it in 2021 for that reason, but the final text still quotes it to October 2021 without a sensitivity range for efficacy values, which were fixed from surveillance reports.
