---
paper_id: jssam-smae041
doi: 10.1093/jssam/smae041
title: "Inferring a Population Composition From Survey Data With Nonignorable Nonresponse: Borrowing Information From External Sources"
authors: [Veronica Ballerini, Brunero Liseo]
journal: JSSAM
date: 2025 (vol 13, issue 2, pp. 241-260)
source_url: https://arxiv.org/html/2210.08346v2
source_version: arXiv v2; the published JSSAM version may differ
read_method: web fetch returning a detailed summary of the full text (about 98% of the page covered)
read_date: 2026-11-30
record_version: 1
gaps_in_reading: [online supplement (multivariate FNCH details), some table column headings unclear, last ~2% of the HTML page]
---

## Research question
Estimate the employed / unemployed composition of Italian Master's-level graduates one year after graduation, by gender and degree program, from the AlmaLaurea survey, allowing response to depend on employment status. Of interest is whether nonresponse is ignorable, i.e. w = 1, where w is the response odds ratio for employed versus unemployed graduates. The authors expect w > 1 in most groups.

## Setup and estimand
- Groups j = employed (e) and unemployed (u), with population sizes M_e, M_u and total N.
- Estimands: the group sizes / composition (employment rate) per gender and program, and the odds ratio w.

## Data
- **AlmaLaurea 2012 survey (2011 graduate cohort):** n = 53,015 respondents. Access: aggregate counts in the paper; microdata held by the AlmaLaurea consortium.
- **ISTAT (national statistical institute) sample:** 2,717 graduates from a roughly 3.5% simple random sample of the 2011 census, linked to administrative employment records. Access: aggregate only.
- **Students' National Register:** N = 87,649 graduates in 2011. Access: aggregate administrative totals.
- Bachelor's programs excluded; degree classes reduced from 309 to 213 and grouped into programs. A table gives employment shares by gender and program; the totals reconcile with n, the ISTAT sample size and N.
- **Simulation (Appendix B):** N = 10,000, C = 5 groups, 100 replicates.

## Methods
- **Capture model:** survey counts are binomial in each group with capture probabilities zeta_e and zeta_u; the ISTAT counts likewise.
- Conditional on the sample total, the employed count follows a univariate Fisher noncentral hypergeometric (FNCH) distribution with parameters (M_e, N, n, w), where w = [zeta_e / (1 - zeta_e)] / [zeta_u / (1 - zeta_u)].
- The FNCH probability function has a normalizing sum over its support; the authors note this makes the likelihood costly as N grows.
- The ISTAT sample is treated as simple random (w = 1), so its step reduces to an ordinary hypergeometric model.
- **Three-step Bayesian procedure:**
  1. M_e given N uniform on its feasible range; N from a left-truncated Poisson centred on the register total.
  2. (M_e, N) bivariate Normal centred on the step-1 posterior; log w ~ N(0, tau) with tau = 1 by default.
  3. Years 2012-2020: log w uses a Normal approximation to the step-2 posterior; N fixed at the register value each year.
- **Computation:** Metropolis-within-Gibbs. Each full conditional is univariate FNCH, so several groups are handled one component at a time (Appendix A). An ABC-Gibbs variant (Clarte et al. 2021) uses group summaries y_c / n with thresholds at the 2nd percentile of simulated distances.

## Assumptions (as stated or clearly required)
- Response depends on employment status only (MNAR in the outcome class), with the same capture probability for everyone within a group.
- No misreporting (no social desirability bias).
- ISTAT sample is a simple random sample; only simple random designs are handled.
- External total N is informative and essentially known; without real prior information on N or M the model is not identified (stated, no formal proof).
- Response bias w constant over 2012-2020.
- w independent of group sizes (argued as sensible, not tested).
- Emigration negligible; time lags handled by an 18-month rule.

## Evaluation design
- Application to 2011-cohort data, then 2012-2020 using step 3.
- Prior sensitivity: tau = 3, 4, 5; quartile-based time priors (alpha = 0.25, 0.75).
- Simulation (Appendix B) comparing MCMC and ABC-Gibbs coverage.

## Key results (with numbers)
- Step 2 (tau = 1): most programs have w > 1. Examples: Architecture and Engineering about 3.72 (female) and 2.91 (male); Medicine about 2.34 and 1.54. Law and Legal Sciences is below 1 (about 0.64 and 0.37), which the authors attribute to the unpaid practicum.
- Step 3: raw AlmaLaurea employment rates are generally above the adjusted rates, so ignoring MNAR biases employment upward. Only Agriculture and Forestry has credible intervals covering the raw rates in every year.
- Sensitivity: tau = 3-5 gives similar results except where sources conflict (females in Communication and Political Science, males in Industrial Engineering). Quartile time priors give similar intervals.
- MCMC convergence degrades under wide priors when sources conflict.
- Simulation: coverage of 95% HPD intervals for N is 0.92 (MCMC) and 0.99 (ABC); for M_c, 0.98-1.00 (MCMC) and 1.00 (ABC).

## Stated limitations
- Identification depends on the external register total and on the ISTAT sample being simple random.
- Homogeneous capture probabilities within groups; constant response bias over time; no social desirability bias; negligible emigration.
- Partly subjective prior elicitation.
- Only simple random sampling; the ISTAT sample is aggregated and small (3.5% of the census).
- Results can be unstable under prior-data conflict.

## Stated future work
Covariate-dependent w; use of historical data; complex survey designs (through a sampling layer or known correction factors to w); reparametrizing in terms of zeta; other applications such as electoral surveys; multivariate FNCH for compositional data.

## Claims and support
- FNCH is a natural, under-used model for biased-sampling survey problems | argument | introduction
- A Bayesian framework is the most natural approach to data integration | argument | introduction
- Ignoring nonresponse overestimates employment rates | application (this case only) | results
- Constant bias over time and independence of w from group sizes are reasonable | argument | model section
- ABC-Gibbs is more efficient; MCMC better captures posterior tails | simulation (100 replicates) | Appendix B
- The Law program's w < 1 reflects the unpaid practicum | argument | results
- The multivariate extension works in general | none in main text (supplement) | discussion

## Reader notes
- [reader note] No formal test of H0: w = 1 is reported, only posterior summaries.
- [reader note] The tail-coverage interpretation does not match the simulation table: ABC shows higher coverage for N than MCMC.
- [reader note] A results table lists values such as w of about 27 for one female group that look inconsistent with the raw shares; the posterior is not a direct transform of those shares, so this needs checking against the supplement.
