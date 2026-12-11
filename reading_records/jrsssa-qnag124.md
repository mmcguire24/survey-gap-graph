---
paper_id: jrsssa-qnag124
doi: 10.1093/jrsssa/qnag124
title: Are new parties shut out of the UK House of Commons?
authors: ["Guy P. Nason"]
journal: JRSS A
date: 2026-11-17
source_url: https://arxiv.org/pdf/2610.28866
source_version: arXiv preprint, submitted version v2 (CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (only axis labels extracted; Figures 1 to 8 not seen)", "supplementary material (extra plots without the Speaker)", "party-by-election seat data and the R code (Zenodo), not inspected", "Good-Turing input counts are not described in the text, so the exact computation of p0 could not be checked"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Are new parties shut out of the UK House of Commons, as a party manifesto claimed, even though recent Commons seat distributions are far from a two-party split? Is the rate of entry of new parties declining, and how do party lifetime, persistence and two-party dominance fit together?

## Setup and estimand
A new party is a party name winning seats at a General Election for the first time since 1929; mergers, splits and rebrands with a new name count as new, independents are not a party, and the Speaker is treated as a party in some analyses and not in others. Estimands: the mean number of new parties per election as a function of election number, the probability that a new party appears (Good-Turing p0), the survival function of party lifetime measured in numbers of elections, a persistence proportion per party, and seat-concentration indices D(y) and Tp(y).

## Data
Seats won by party at the 25 UK General Elections since 1929, collated from Rallings and Thrasher (2012) and BBC and Wikipedia pages. 50 parties for the lifetime analysis. By-elections excluded. Public; data and R code deposited on Zenodo.

## Methods
Poisson goodness-of-fit chi-square test and an overdispersion test; Friedman supersmoother; negative binomial regression of the yearly count on election number with log link; inversion of the fitted model to find the election at which P(N>0) reaches a chosen level; cumulative expected counts; Good-Turing estimate of the probability of an unseen party (edgeR goodTuring); Kaplan-Meier survival estimates with right-censoring at 2024; descriptive persistence plot; Spearman rank correlation between the Gaines-Taagepera Tp index and the non-top-two seat share D(y).

## Assumptions (as stated or clearly required)
- Party identity is given by name, so names are accurately and consistently recorded
- Good-Turing: the set of possible parties is infinite
- Negative binomial mean is log-linear in election number, with independent counts across elections
- Parties that lose all seats at an election are treated as ceased, although they could return
- Independent MPs form a single non-party category; the Speaker is excluded or included as a party

## Evaluation design
Descriptive and regression analysis of one complete historical series, with diagnostic residual plots (Pearson, deviance, autocorrelation) and a quasi-Poisson cross-check. No simulation and no out-of-sample validation.

## Key results (with numbers)
- Counts of new parties over the 25 elections: 7 elections with 0, 7 with 1, 4 with 2, 4 with 3, 1 with 4 and 2 with 5; the empirical mean is 1.64
- Chi-square test does not reject Poisson (p-value of 0.256), while the dispersiontest rejects equidispersion (p-value of 2.2e-16); the Pearson dispersion measure is 1.21, read as mild overdispersion
- Negative binomial fit: intercept 1.196 (SE 0.319), slope -0.0541 (SE 0.0245, p-value 2.27%), theta 19.72 (SE 79.84)
- Fitted mean 2.97 in 1931 (interval [1.72,5.12]) and 0.855 in 2024 (interval [0.409,1.79])
- Model-based P(at least one new party)=1/2 at election number 28.55, around 2042; 0.2 around 2147
- Table 4 cumulative expected new parties: 0.8 for 1 election, 3.6 for 5, 6.4 for 10, 8.5 for 15, 10.1 for 20, 11.4 for 50
- Good-Turing p0 with the Speaker: 30% in 1931, 7.9% in 2019, 8.2% in 2024; without the Speaker 33.3%, 8.6% and 9.0%; overall range 5% to 30%, recent about 8% to 10%
- Kaplan-Meier: median lifetime two elections; P(survive more than one election) 62%; more than five 34.2%; more than 14 26.5%; no difference between Speaker and no-Speaker curves exceeds 1.7%
- Spearman correlation of Tp and D is 0.85 (p-value 2.1e-6); D is lowest in 1970 (0.021) and highest in 2024 (0.182)
- 15 parties in the Commons in 2024; two new parties in 2024, one in 2015, 2017 and 2019 combined

## Stated limitations
- By-elections are ignored, so some breakthroughs (for example the SNP in 1945) are missed
- Parties that return after a gap are treated as ceased, so lifetimes are understated
- Causality of the decline (persistent incumbents versus donation rules or media) is not identified
- Arbitrary definitions of party, independent, Speaker, alliance; single-MP Northern Irish parties may be near-duplicates
- Long-range extrapolation (2147) is speculative; persistence plot has an acknowledged built-in bias

## Stated future work
- Include by-elections
- Multistate survival model for party transitions (has seats, merged, split, ceased) with covariates
- Go back before the formation of the Labour Party

## Claims and support
- Number of new parties elected has declined over the last century | application | negative binomial regression, supersmoother, Figure 2, Table 3
- Probability of a new party is now about 8% | application | Good-Turing estimate, Figure 3
- Probability of at least one new party reaches 50% around 2042 | application | inversion of the fitted negative binomial model, Equation 4
- The decline is paradoxically compatible with the most multiparty Commons in a century | argument | Section 6 and D(y), Figure 8
- Median party lifetime is two elections | application | Kaplan-Meier, Table 6
- Persistence of small parties has increased over time | none | visual reading of Figure 6
- Proportional representation should now be considered | none | policy opinion in the conclusions

## Reader notes
[reader note] The headline probabilities disagree. The fitted model implies P(N>0) of about 0.57 at 2024 (derived by me from Table 3: 1-(theta/(theta+0.855))^theta), and 0.5 at election 28.55, whereas the Good-Turing p0 is about 8% to 10% for the same period. Both are called the probability of a new party. They estimate different things (chance that at least one new party wins a seat at the next election versus the chance that the next party-seat observation is an unseen type), and the text does not reconcile them.
[reader note] Good-Turing p0 is the singleton count divided by the total number of tokens. If tokens are cumulative party appearances, the denominator grows with time, so a decline in p0 is partly mechanical and is not independent evidence of a declining entry rate. The exchangeable-sampling assumption behind Good-Turing (Good 1953) is also not credible for a series with party mergers, trends and a fixed 1929 start.
[reader note] Table 4 appears internally inconsistent: summing the fitted means exp(1.196-0.0541 i) for i=26,...,75 gives about 14.4 (my computation) for 50 elections, not 11.4, while the entries for 1, 5, 10, 15 and 20 elections reproduce. Table 4 is also based on a model whose theta has SE 79.84 (estimate 19.72), so the NB dispersion is essentially unidentified. Parameter uncertainty is not propagated into the 2042 and 2147 dates.
[reader note] The chi-square test (p-value 0.256) and the overdispersion test (p-value 2.2e-16) disagree strongly, and a p-value of 2.2e-16 is implausible with 25 counts and a Pearson dispersion of 1.21. The marginal test also ignores the declining mean: overdispersion in the marginal counts can be produced by the trend itself. The chi-square test on 6 cells with expected counts below 5 is also unreliable.
[reader note] Section 2.5 indexes elections i=2,...,25 (24 observations, 1931 onward) while Table 2 reports 25 elections and Figure 2 caption refers to 1929 intervals; the text puts the 1929 election in Table 2 though only parties after 1929 are new. The 'first fifty years (1931-1981)' and 'last fifty years (1974-2024)' windows overlap. Slope p-value 2.27% is a single test chosen after seeing the plot; no comparison with a changepoint or non-monotone alternative (the 1950s-60s dip) is made, and the log-linear form forces a monotone decline that the Section 5 quadratic pattern suggests may not hold.
[reader note] Kaplan-Meier assumes non-informative censoring; treating every party that loses all seats as ceased converts re-entrants (Liberal, Ulster Unionist) into events, and lifetimes counted in elections make parties formed late nearly all censored. Fifty parties include independents-style groupings, and the survival curves lump the Speaker and 'Independent' as parties. Standard errors are not adjusted for these definitional choices.
[reader note] Persistence proportions (Figure 6) are mechanically near one for recent births with few elections, as the author notes, so the claim that persistence rose over time is not supported by that plot. A cohort-wise or left-truncation-aware estimator is needed.
[reader note] Section 5 cites a correlation between Tp and D; D(y) is built from seat shares but described as vote shares in places, and the 'GT13' rescaling uses a regression of Tp on D, which makes the correlation plot circular. The party-of-government pattern is read from six elections without any test.
[reader note] Entry counts depend on the new-party definition (rebrand as new, split with old name as not new). A sensitivity analysis over definitions (for example treating Brexit Party to Reform UK as old) is natural and absent.
