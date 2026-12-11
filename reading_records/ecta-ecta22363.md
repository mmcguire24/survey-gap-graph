---
paper_id: ecta-ecta22363
doi: 10.3982/ecta22363
title: Screening Property Rights for Innovation
authors: ["William Matcham", "Mark Schankerman"]
journal: Econometrica
date: 2026 (online)
source_url: https://researchonline.lse.ac.uk/id/eprint/137489/8/ecta70069.pdf
source_version: repository copy, CC BY (index lists it as submittedVersion; the file header says published version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Online Supplemental Appendix and printed Appendices A-G (Propositions 1 and 2, Tables A.1-A.7, Figures A.1-A.3) are not in the text file", "Figures 1-3 are not visible (only captions)", "Table III standard-error column header appears as S.E. (x10^-3); scale could not be checked against the appendix"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How effective is U.S. Patent Office screening of patent claims, what do examiner intrinsic motivation and multiround negotiation contribute, and what would reforms (round caps, fees, removal of credits or intrinsic motivation) do to screening errors and total social cost?

## Setup and estimand
A dynamic game between an applicant and an examiner. Each application has independent claims with a true distance to prior art D* and a true value v*. The applicant pads claims by a factor p, which raises value and lowers distance. The examiner sees only an error-ridden assessment of padded distance and may grant or reject each round. The applicant narrows or abandons. Estimands: a patentability threshold tau on the distance scale, structural parameters (narrowing, intrinsic motivation, delay cost, obsolescence), type 1 errors (granting invalid claims) and type 2 errors (abandoning valid claims), and net social cost per annual cohort under counterfactual rules.

## Data
(1) USPTO granted patent claims full text, over 105 million claims, grants 1976-2020, public. (2) Round-by-round prosecution decisions from PatEx and the Office Action Research Dataset, applications 2011-2013, about 55 million claim-round decisions on 20 million claims, public. Technology center 1600 is excluded from the distance analysis. (3) Renewal rates for the 2011 grant cohort and USPTO fee schedules, public. (4) AIPLA 2017 and 2019 economic survey quantiles of attorney fees, published aggregate tables. (5) Examiner seniority panel (Frakes and Wasserman) and unpublished examiner credit adjustments obtained from the Patent Office, restricted. Claim distance is a derived variable from a Paragraph Vector (doc2vec) embedding of claim text.

## Methods
Claim distance: 300-dimensional paragraph vectors, angular distance to the nearest previously granted claim. Threshold estimator: for each examiner take the minimum padded distance of granted claims, then take the maximum across examiners (Proposition 2 gives consistency conditions). Model solved by backward induction after deriving weak-separability conditions (Proposition 1) so the examiner needs no belief updating. Estimation by simulated method of moments with a diagonal weight matrix and 46 selected moments. Identification is assessed with the Andrews-Gentzkow-Shapiro sensitivity matrix. Bootstrap standard errors. Counterfactual simulations. Social cost: deadweight loss from Arrow royalties, litigation cost, an ex ante development model for type 2 cost, and prosecution cost.

## Assumptions (as stated or clearly required)
- Examiner assignment within technology area is quasi-random
- Examiner assessment error is multiplicative, normal, common across claims in a patent, constant over rounds and independent of true distance and padding
- Error mean and variance tied to intrinsic motivation theta (mean 1 + 1/theta, variance sigma^2/theta)
- At least one examiner has sufficiently high intrinsic motivation so that the max-of-min threshold estimator is consistent
- Weak separability of narrowed value and distance in narrowing, constant narrowing per round, applicants pad all claims proportionally
- True distance and true value are independent; distance is Beta, log value normal
- The claim distance measure is a valid signal of padded distance to prior art
- Courts are perfect, the current threshold is socially optimal, structural parameters stay fixed under counterfactual reforms

## Evaluation design
External validation of the distance metric against PTAB challenges and National Inventors Hall of Fame patents (no ground truth available). Model fit on moments used and on moments held out of estimation. Robustness to alternative functional forms, threshold construction, round-varying narrowing, intrinsic-motivation cost forms, delay costs and seniority-specific error variance. Counterfactual experiments with bootstrapped intervals. Sensitivity of social cost to the patent premium and externality ratio.

## Key results (with numbers)
- Threshold estimates across technology centers range from 0.47 to 0.49 on the [0, 1] distance scale.
- Table III: per-round narrowing eta 0.36; initial distance Beta parameters 3.88 and 7.01; pre-grant obsolescence 0.17; post-grant obsolescence 0.04; junior and senior intrinsic motivation log-means 4.02 and 2.61; sigma theta 1.00; delay cost 1.29.
- 81% of claims initially lie below the threshold; padding raises claim value by about 20% on average.
- Table IV baseline: 12.61 percent of granted patents have some invalid claim (type 1), 31.31 percent of abandoned applications have some valid claim (type 2); about 6% of all granted claims are invalid and 16% of abandoned claims are valid.
- One-round cap: not apply 65.92, type 1 4.19, type 2 75.67. Intrinsic motivation cut to 5%: type 1 91.88, type 2 7.84.
- Table V social cost in billions of 2023 USD: baseline 3.01 + 0.25 + 12.11 = 15.38 with interval [15.25, 15.43]; one round 9.76 [9.38, 10.15]; 5% intrinsic motivation 26.91 [25.87, 27.80]; credit cut alone 14.66.
- A lower patent premium of 2.5% raises the total to $18.20bn.
- Validation (Table II): claims below threshold 19.09 percent for PTAB-challenged versus 8.67 for non-PTAB; claims three SD above threshold 42.80 percent for NIHF versus 0.01 for non-NIHF.
- Median junior examiner is four times more motivated than median senior; coefficient of variation of intrinsic motivation 131%.

## Stated limitations
- Distance metric may contain NLP measurement error and cannot be validated against ground truth
- Nonparametric or point identification of the model cannot be proved; only local sensitivity is shown
- Functional-form choices cannot be grounded in external data on true distance, true value and padding
- Counterfactuals hold structural parameters fixed (narrowing, obsolescence), which may change under reform
- Social cost assumes the current patentability threshold is optimal
- Results are specific to U.S. institutions
- Weighting matrix is diagonal, not optimal, for lack of application-level fighting-cost data

## Stated future work
- Econometric methods that account for algorithmic (AI-generated) measurement error
- Updated NLP distance measures
- Estimating the socially optimal patentability standard
- Estimating models for other patent offices and for research funders such as NIH and NSF
- Endogenizing parameters now treated as fixed under reforms

## Claims and support
Screening is moderately effective (13% of grants have an invalid claim, 16% of abandoned claims valid) | application | Section 5.2 and Table IV
Threshold estimator is consistent | proof | Proposition 2, Appendix C.2 (not read)
Weak separability is necessary and sufficient to avoid examiner beliefs | proof | Proposition 1, Appendix C.1 (not read)
Distance measure is an informative signal | application | Table II and Figure 3, PTAB and NIHF comparisons
Examiners have large, heterogeneous intrinsic motivation, juniors higher than seniors | application | Table III, SMM estimates
Round caps cut social cost by up to 37% | simulation | Tables IV and V
Removing intrinsic motivation raises type 1 error sevenfold and total cost by 75% | simulation | Tables IV and V
Credits have little effect when motivation is high; extrinsic and intrinsic are substitutes | simulation | Section 6, Table IV
Total social cost is $15.38bn, about 5% of business R&D | simulation | Table V, depends on calibrated Psi, lambda and rho ratio
Identification of parameters | argument | local sensitivity matrix, no global proof

## Reader notes
[reader note] The threshold estimator (max over examiners of the minimum granted distance) is an extreme-order statistic. With a noisy NLP distance, finite examiners and left-tailed errors it is biased and sensitive to a single outlying claim; the 1st-percentile robustness check helps but no sampling distribution is given. Everything downstream (the 81% invalid, type 1 and type 2 rates, all social costs) is conditional on this single number, and its uncertainty appears not to enter the reported intervals.
[reader note] Standard errors in Table III are labelled x10^-3 and described as negligible, yet some are large relative to estimates (for example pre-grant obsolescence 0.17 with S.E. 0.10 on that scale). Bootstrapped intervals appear to treat the distance variable, the externally estimated renewal-model moments and the threshold as fixed data. This is the generated-regressor problem for NLP-derived variables (cf. the Battaglia et al. reference the paper cites), so coverage is likely overstated.
[reader note] The claim that the first-round external moments are matched closely and the 46-moment SMM uses a diagonal weight matrix and not the efficient one; no J-type overidentification test is reported, though moments far outnumber parameters.
[reader note] Mean number of rounds is 2.17 in Table I (data) and 2.08 in the text and Table IV baseline (simulated); this probably reflects the six-round truncation but is not reconciled. The text says 16% of abandoned claims are valid but also 31% of abandonments contain a valid claim; these are consistent only because they are claim-level versus application-level shares.
[reader note] Examiner error mean 1 + 1/theta and variance sigma^2/theta tie the error distribution to motivation by assumption, so the finding that motivation drives screening quality partly reflects that restriction. When sigma_eps is allowed to differ by seniority the junior-error ordering of variance reverses (0.23 versus 0.09), a sign that theta and error parameters are only weakly separated.
[reader note] Validation by PTAB and NIHF patents is ranking-type validation (stochastic dominance), not calibration of the absolute level; the model needs the level of distance at the threshold. The battery example shows the metric is nearly blind to numerical scope changes. The independence of true distance and value is untestable.
[reader note] Counterfactual intervals are conditional on structural parameters staying fixed; the authors admit narrowing and obsolescence would likely respond. Social cost totals hinge on prosecution cost (12.11 of 15.38), which is mostly attorney fees calibrated from a published AIPLA survey (aggregate quantiles), not on screening errors per se.
[reader note] The max-of-min estimator and thresholds by technology center (0.47 to 0.49) being similar is reassuring but is also what a common measurement artefact would produce.
