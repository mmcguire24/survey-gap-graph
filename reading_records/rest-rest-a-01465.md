---
paper_id: rest-rest-a-01465
doi: 10.1162/rest_a_01465
title: A Nearly Similar Powerful Test for Mediation
authors: ["Kees Jan van Garderen", "Noud van Giersbergen"]
journal: Review of Economics and Statistics
date: 2026-11-19
source_url: https://arxiv.org/pdf/2012.11342
source_version: arXiv preprint (v2, October 2021 version, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-11 (only axis labels extracted)", "Figure 10 three-dimensional boundary not visible", "some equations garbled by extraction (Appendix A.2, Lemma 2 typo area)", "online appendix of Alan et al. (2018) and Bollen-Stine data not seen"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a test of the no-mediation null H0: theta1*theta2 = 0 be built that is similar (constant rejection probability on the null) or nearly so, keeps correct size, and is far more powerful than Sobel/Wald and the likelihood-ratio (min-t) test, especially near the origin?

## Setup and estimand
Triangular linear model Y = tau X + theta2 M + u, M = theta1 X + v with independent normal errors, M treated as exogenous. Target is the indirect effect theta1*theta2 (equal to tau* minus tau). Tests use only the two OLS t-statistics, reduced by sufficiency and invariance (sign changes, permutations) to the ordered absolute pair (|T|(1), |T|(2)). The critical region is |T|(1) > g(|T|(2)) for a weakly increasing cadlag boundary g. Extension to K parameters H0: theta1...thetaK = 0.

## Data
Mainly numerical integration under the model, no sample data. Application 1: Alan et al. (2018) Turkish data, about 4,000 third and fourth grade students and 145 teachers, teacher gender attitudes as X, student gender role beliefs as M, verbal test score as Y, girls; public (online appendix of that paper). Application 2: union sentiment among southern nonunion textile workers (Bollen and Stine 1990), 100 observations selected from the original 173; published data, public.

## Methods
Distribution of the ordered absolute t-statistics via the permanent formula (Vaughan-Venables) giving a noncentral chi-based density; rejection probability reduced to a one-dimensional integral and computed by adaptive Gauss-Kronrod quadrature in Julia. Constructive proof of existence and uniqueness of an exactly similar step-function boundary using completeness of the normal. Varying g-method: linear spline boundary, minimise squared deviation of null rejection probabilities from 0.05 on a grid subject to size. Power envelope for near-similar tests by integer programming (Gurobi) over a grid of squares of the sample space, then choose g to minimise the distance to this envelope. Three-dimensional extension by weighting the LR boundary and the two-dimensional boundary.

## Assumptions (as stated or clearly required)
- Independent normal errors u and v, independent of each other (M exogenous)
- T is N(mu, I_K) with known covariance (Assumption 1); asymptotic normality of t-statistics suffices
- Boundary g weakly increasing, cadlag, critical region simply connected
- Level alpha = 0.05 throughout for the numerical optimal test
- Controls and confounders are partialled out beforehand

## Evaluation design
Analytical comparison of null rejection probability and power of Wald/Sobel, LR and g-tests over the noncentrality parameter; comparison with a numerically computed power envelope for near-similar tests and for nonsimilar tests; two empirical illustrations.

## Key results (with numbers)
- Theorem 2: a similar boundary exists if and only if 1/alpha is an integer (or alpha = 0), and is then unique; for alpha = 0.05 it rejects whenever both t-statistics are below 0.0627 in absolute value (but non-zero); 0.1257 and 0.0125 for alpha = 0.10 and 0.01.
- Wald asymptotic law is chi-square(1) if one parameter is zero and one quarter of chi-square(1) at the origin; LR null rejection probability ranges from 0.05 down to 0.0025 at the origin; LR critical value 1.217 for 5% at the origin gives size above 20%; Wald critical value 0.96 gives size above 30%.
- New test: lowest null rejection probability rises from 0.25% to 4.999%; null rejection probability within 10^-5 of 5% (between 0.049999 and 0.05); power within 0.00614 of the near-similar envelope upper bound; nonsimilar envelope exceeds by at most 2% points at power around 40%. Power up to almost 5% points above LR/Sobel near the origin.
- Theorem 3: Sobel/Wald and LR tests are inadmissible (critical regions strictly nested).
- Application 1 (1-year exposure): t1 = 2.052, t2 = -1.941, g(2.05) = 1.9175 < 1.941 so reject; g(2.052) = 1.9195; LR and the simulation method of Alan et al. do not reject.
- Application 2: i1 = alpha32*beta13: 1.838 > 1.770 = g(1.902) reject (Sobel t 1.322); i2: 2.709 > 1.960 reject (Sobel 2.532); i3 (three-dimensional): 1.902 < 1.960 no rejection.
- Three-dimensional test: maximum deviation of NRP from 5% is 0.13% points, never above 5%; naive reuse of the 2-D boundary gives maximum NRP of 7.2%; BCa bootstrap size up to 8% at n = 100.

## Stated limitations
- Exact similar test has objectionable critical region (rejects near the origin, alternates near the diagonal)
- Optimal test rejection is not monotone in t1, t2
- Three-dimensional solution is approximate; dimensional coherence is hard to impose; curse of dimensionality for K larger
- Power envelope is an upper bound on a grid, not exact
- Numerical results only for alpha = 0.05

## Stated future work
- Apply the varying g-method to other testing problems with nuisance parameters
- Multivariate extensions beyond three dimensions

## Claims and support
A similar mediation test exists iff 1/alpha is an integer, and is unique | proof | Appendix C
Sobel/Wald and LR tests are inadmissible | proof | Theorem 3 (given the numerical size of the g-test)
New g-test has null rejection probability within 10^-5 of 5% for all mu | simulation | numerical integration, Figure 8 (a grid of points only)
New test power is within 0.00614 of the envelope, hence near-optimal | application | numerical optimisation, Section 4
Bootstrap tests of mediation are invalid or oversized | citation | cited companion paper and an unreported simulation (BCa size 8% at n = 100)
New test finds mediation where LR and Alan et al. do not | application | Sections 5 and 7
The test is justified asymptotically under weak conditions and other estimators | argument | stated in text, no proof given

## Reader notes
[reader note] The guarantee is for known covariance and normal T. In finite samples the t-statistics are Student, not normal; the critical-value 1.96 limit and the step near 2.1 imply some size distortion at small n, which is not examined. A simulation over n and error distributions is needed.
[reader note] Size is verified on a grid of mu (0 to 7.5 in steps of 0.1, per Appendix D) plus 76 points for the basic algorithm; the sup over all mu is not certified. Interval-arithmetic or monotonicity bounds could certify it.
[reader note] The critical region is non-monotone, so one can reject at (t1,t2) yet accept at a larger pair; this conflicts with the usual p-value interpretation and rejects the null where both t-statistics are small (non-zero but below 0.1 is excluded, so the region is narrow). No p-value or confidence-set inversion is offered.
[reader note] Three mediation channels are tested in Section 7 with no multiplicity adjustment, and the 100 of 173 observations were a selection with no stated rule; the 1-year result in Section 5 is chosen among three exposure groups and the other groups are not tested with the g-test. Only the 1-year borderline result (t2 = -1.941 vs g = 1.9175) changes conclusion, so the gain is small in magnitude.
[reader note] Lemma 2 prints mu1^2 twice in the exponent (mu1^2 + mu1^2), where mu1^2 + mu2^2 is intended; Table 2 labels the last row as theta1*theta1. Both are typographical but affect reproducibility checks.
[reader note] Consistent with Perlman and Wu (1999) and with Berger (1989) style non-monotone similar regions; the near-similar test is akin to Moreira-style conditional tests but with a fixed boundary, comparable in spirit to the Andrews-Moreira-Stock treatment of nuisance-parameter-at-boundary problems. The single-parameter exogeneity of M is the identification step; an unmeasured confounder of M and Y (Imai-style sensitivity) invalidates it and is not addressed.
[reader note] Wald asymptotics at the origin (one quarter of chi-square(1)) are from Glonek (1993); the comparison of oversized bootstraps follows Drton-type singularity arguments, not tested here.
