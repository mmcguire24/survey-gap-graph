---
paper_id: jrsssa-qnae137
doi: 10.1093/jrsssa/qnae137
title: On the convergence of credit risk in current consumer automobile loans
authors: ["Jackson P. Lautier", "Vladimir Pozdnyakov", "Jun Yan"]
journal: JRSS A
date: 2026-01
source_url: https://arxiv.org/pdf/2211.09176
source_version: arXiv preprint v3 (submitted version, 10 Jan 2024), CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Online Appendix E (proofs of Proposition 1 and Lemma 1), Online Appendix F (simulation study), Online Appendix G (replication code) and Online Appendix H are cited but not in the text file", "figures (hazard plots, Figures 1-10, B1, C1, D1) are not readable; only captions and axis labels were seen", "Table 3 columns are partly garbled in extraction (empty cells not distinguishable from missing columns)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do the conditional (given survival) default hazards of consumer auto loans in different credit risk bands become statistically indistinguishable as the loans age, and what does this imply for borrower refinancing and lender returns?

## Setup and estimand
Loans are sampled from public auto-loan asset-backed securities (ABS) pools. Each loan is observed only if it survives into the trust (random left truncation) and until the trust stops reporting (right censoring), in discrete monthly time. Target: the cause-specific hazard of default (and of prepayment) at each loan age, by APR-defined risk band, and the earliest age at which two bands' default hazards cannot be told apart (the 'point of credit risk convergence').

## Data
Loan-level monthly performance data from SEC EDGAR (Reg AB II), public. 2017 issuance: CarMax 2017-2, Ally 2017-3, Santander Drive 2017-2 (SDART), Drive 2017-1; 58,118 filtered used-car loans with 72 or 73 month terms (DRIVE 28,920; SDART 20,192; CARMX 6,835; AART 2,171). 2019 issuance of the same four issuers: 65,802 loans. New-car subsample of the 2017 pool: 16,412 loans. Risk bands defined by origination APR: 0-5% super-prime, 5-10% prime, 10-15% near-prime, 15-20% subprime, 20%+ deep subprime. Also Manheim Used Auto Price Index (monthly, $000).

## Methods
Discrete-time competing-risks (default vs prepayment) multistate formulation. Estimator (5): number of loans ending in cause i at age x divided by number of loans at risk at age x (a risk-set ratio, equal to Huang and Wang 1995). Proposition 1 states consistency, asymptotic normality and asymptotic independence across ages; Lemma 1 gives log-scale confidence intervals inside (0,1). Test (6): at each age, if 95% confidence intervals of two bands overlap, fail to reject equality and read this as convergence. Convergence age is the earlier of two consecutive overlapping months after age 10, or the first age where both hazards are consistently zero. Downstream: one-month expected present value model for lender risk-adjusted return (7) with a recovery curve (loess then gamma-kernel fit); counterfactual refinance savings at the average APR of a superior band after convergence; descriptive loan-to-value by age using 31% annual depreciation.

## Assumptions (as stated or clearly required)
- Loan time-to-event X is independent of the truncation time Y (when the ABS starts paying); argued to be reasonable because securitisation timing reflects financing needs
- Censoring time is Y plus a constant, so independent of X given Y independence
- Loans are independent draws within a band (no pool, servicer or calendar-time clustering)
- APR at origination is a valid proxy for borrower risk band (lender scoring model treated as accurate)
- Hazard at a given loan age is comparable across loans that entered different pools at different calendar times
- Loans with missing final status were dropped at random (2,630 loans)

## Evaluation design
Application to public ABS data with three sensitivity checks: 2019 issuance (closer to COVID shock), new-car loans only (also removes most CarMax loans), and halved collateral depreciation (16% instead of 31%) for the LTV check. A simulation study is mentioned in Online Appendix F (not seen). No simulation of the size or power of the overlap rule is reported in the main text.

## Key results (with numbers)
- Convergence of subprime and prime default hazards first appears around loan age 42 and is consistent by about age 50 (Figure 3).
- Table 2, 2017 issuance, convergence ages: deep subprime with subprime 36, near-prime 50, prime 50, super-prime 52; subprime with near-prime 23, prime 42, super-prime 48; near-prime with prime 13, super-prime 34.
- Table 2, 2019 issuance: deep subprime with subprime 31, near-prime 51, prime 58, super-prime 58; subprime with near-prime 23, prime 25, super-prime 42; near-prime with prime 15, super-prime 15.
- Default shares in Table 1: deep subprime 11,210 (52%), subprime 7,900 (37%), near-prime 1,422 (21%), prime 624 (10%), super-prime 92 (4%) of 21,248 (37%) total defaults.
- LTV stays above 100% until age 60 even for super-prime; riskier bands largely 150-200% or more.
- Expected annualised risk-adjusted lender return about 7.5% for four bands early, about 2.5% for super-prime; deep subprime from about 5% to nearly 15% late.
- Potential savings reported: abstract $1,153-$2,327; text says deep subprime monthly $11-63 and total $193-1,153; subprime monthly $22-61 and total $299-1,616; near-prime monthly $13-56 and total $160-2,206; prime monthly $18-39 and total $261-2,327.
- Prepayment hazards differ little by risk band and rise after the first economic impact payment and with the Manheim index.

## Stated limitations
- Asymptotic intervals can be unreliable with few defaults, so the new-car convergence matrix was not reported (super-prime new-car sample 739)
- COVID-19 filtering may contribute to convergence, only partly explained by it
- Hazards cannot be recovered for the full loan term because of truncation and censoring; reliable range about 5 to 60 months, reported 10 to 55
- Refinance savings assume no upfront charge and ignore frictions; the full-lifetime expected return is deferred to an online appendix
- Extension to other debt classes needs more study

## Stated future work
- Apply to other consumer, corporate and sovereign debt
- Test adjustable-payment loan products and regulator-mandated re-underwriting
- Use estimates as a benchmark to calibrate economic models

## Claims and support
Estimator (5) is consistent, asymptotically normal, with independent components across ages | proof | Appendix A statement; proof in Online Appendix E (not seen)
Overlap of confidence intervals identifies the age at which risk bands have converged | argument | Section 3.1, no size or power analysis
All current risk bands converge to super-prime-like hazards before term | application | Table 2, Figures 3, B1
Convergence is not solely due to COVID-19 | application | Section 3.3, 2019 issuance comparison, argument by timing
Convergence cannot be explained by loan-to-value optionality | application | Figure 9, depreciation taken from Storchmann 2004
Borrowers in non-super-prime bands forgo credit-based refinance savings | application | Table 3, counterfactual calculation, no behavioural model
Near-prime and prime borrowers are less efficient than deep subprime and subprime | application | Table 3 total savings comparison
Prepayment is driven by stimulus payments and used-car prices rather than updated risk | argument | Figure 10 visual overlay, no test
Lender profits are back-loaded | application | Figure 8, expected present value model with estimated recovery

## Reader notes
[reader note] The decision rule treats failure to reject equality as evidence of convergence. Absence of evidence is not equivalence. Risk sets shrink with age and defaults become rare, so interval widths grow and overlap becomes more likely for purely mechanical reasons, which biases the rule toward declaring convergence. An equivalence (TOST) test on the hazard difference or ratio with a stated margin is the appropriate form (Schuirmann 1987; Wellek 2010).
[reader note] Comparing two 95% intervals for overlap is not a level 5% test of equality; for equal standard errors, non-overlap corresponds to a much stricter nominal level (Schenker and Gentleman 2001), so the rule is conservative against finding a difference. Together with the previous point, the false-convergence rate is uncontrolled.
[reader note] No multiplicity control: tests are run at every age (about 45 ages) for ten band pairs, and convergence is declared on two consecutive overlaps, with a threshold chosen by the authors. Dependence across ages is asserted away by asymptotic independence.
[reader note] Loan age is confounded with calendar time and cohort: every loan in a pool is exposed to the same March 2020 shock at a different age. The age-period-cohort problem is not addressed; the 2019 comparison shows convergence ages move by up to 25 months for some pairs (for example subprime and prime 42 versus 25), which is not small. Survivors by age 40 are a selected group after the shock.
[reader note] The independence of X (loan lifetime) and Y (entry into the trust) is justified informally. Loans must be current to be securitised and sponsors choose which loans to include, so dependence between entry and later performance is plausible; no sensitivity analysis is given. Dropping 2,630 loans with a missing final balance (4.3%) is also an untested missing-at-random step.
[reader note] Risk bands are defined by origination APR, which includes margin and cost-of-capital components and is set by issuer; bond and band are heavily confounded (DRIVE supplies 65% of deep subprime, CARMX 60% of prime). Band comparisons are partly issuer comparisons, and no pool effect or clustering of standard errors is used.
[reader note] Reporting inconsistencies: the Figure 9 text and caption say 51,118 loans while the sample is 58,118; the Figure 3 caption says 58,188; the introduction gives monthly savings of $11-61 and total $193-1,616 whereas Section 4.2 gives $11-63 and $193-1,153 for deep subprime, and the abstract's $1,153-$2,327 is a different range again; text says near-prime borrowers should refinance after 15 months and prime after 12 months, while Table 2 (2017) shows 13 and 10; the 'over 140,000 loans from three samples' overlaps because the new-car sample is drawn from the 2017 pool; the text states deep subprime and prime borrowers are more efficient where it means deep subprime and subprime; Table 3 Savings columns are interpreted in text without stating which transition matrix (2017 or 2019) generates which entries.
[reader note] Table 3 savings are deterministic counterfactuals with no interval; sampling variability of the convergence age (a data-dependent stopping rule) is not propagated. Savings ignore that the same loan with a lower refinance rate would need new collateral appraisal, as the authors note.
[reader note] Derived by the reader, not in the paper: the estimator (5) is the discrete-time Kaplan-Meier hazard conditional on the risk set, so under independent truncation Lemma 1 is the delta-method interval for a binomial proportion on the log scale. Under left truncation the risk set at young ages is small and its composition changes with calendar time.
