# b4 NOTES (round 4): optimal transport and robust Bayes for list experiments

Folder rules kept: read only round4/ (BRIEF, seed, sandbox, this folder) plus OpenAlex and web search.
No other agent's folder was opened. Nothing was installed.

## ADEMP plan for the simulation s3_coverage.py (written before it ran)

- Idea: b4-RB1. Stamp: see results/ (the s3_coverage run).
- **Aims**: Under no liars, no false confessions and a W1 design-effect budget w (E|Y1-Y0| <= w), does the
  Giacomini-Kitagawa (GK) robust credible region for the prevalence identified set reach 95% frequentist coverage
  of the true identified set when the true list sits on the Blair-Imai boundary (some latent type shares exactly
  0, where the closed-form bounds have kinks)? Does the GK posterior probability that the set is empty ("the
  model needs more design effect than w") act as a valid test? Against the idea: GK coverage >= 0.95 at the
  kinked DGMs, or false-alarm rate <= 0.05.
- **Data-generating mechanisms** (all keep NoLiars and NoFalseConfessions; one DGM per dataset per kind, arm sizes
  as fielded; 31 datasets from listdata.datasets()):
  K (kink): the dataset's Blair-Imai type shares with negative shares set to 0 and renormalised (no design effect;
    zero shares where the plug-in had shares <= 0).
  I (interior): 0.9 x K shares + 0.1 x uniform over the 2(J+1) types (no design effect, no zero shares).
  E (design effect): K's control arm; treated arm (1 - 0.03) q1 + 0.03 x q1 shifted down one item (a deflation
    design effect of W1 at most 0.03; violates no design effect).
  Null for the refutation question: K and I at w = 0 (no design effect, so the set is non-empty by construction).
- **Estimands**: the true identified set [l, u] from the closed form at the DGM's population (q0, q1), budgets
  w in {0, 0.02, 0.05} for K and I and w = 0.05 for E. Exact, not simulated.
- **Methods**: (1) GK robust credible region at 95%, Dirichlet(n + 1/2) posteriors, R = 1000 draws, prior
  conditioned on a non-empty set; (2) the same shortest-region construction on B = 1000 multinomial bootstrap draws
  (percentile analogue); (3) a valid conservative frequentist CI: Bonferroni intervals for the 2J CDF differences
  plus Wilson bounds for the floor and ceiling cells, projected through the closed form (equal level, equal
  assumptions); (4) refutation rule "posterior P(empty) > 0.95" vs the frequentist Bonferroni Blair-Imai test at
  5% (reject if any one-sided type-share bound is < 0 at level 0.05/(2J+2)).
  Hypotheses listed now: H1 GK under-covers at K; H2 GK covers at I; H3 false alarms of the posterior rule
  grow with the number m of zero shares as P(Gamma(m,1) > log 20) (independent-coordinate approximation);
  H4 Bonferroni covers everywhere at a width cost.
- **Performance measures**: coverage of [l, u] (both ends), mean width, false-alarm rate; 200 repetitions per
  dataset and DGM, so 6200 per DGM pooled (Monte Carlo SE about 0.3 points at 0.95; about 1.5 per dataset).
- Real data: all 31 datasets, chosen by listdata.datasets() before any results.

## Held-out question
Every computation keeps NoLiars and NoFalseConfessions whenever the design effect is relaxed. No model here lets
any respondent's sensitive answer differ from the truth (no misclassification, contamination or random answering).
No line was stopped for this reason: neither mechanism led there.

## Literature search (OpenAlex and web, 2026-12-13)
- Lists + transport: OpenAlex `("list experiment" OR "item count technique") AND (Wasserstein OR "optimal transport"
  OR "transport cost")`: 0 hits. Web search: nothing relevant.
- Lists + partial identification / robust Bayes: OpenAlex with "partial identification", "set identified", "robust
  Bayes", "multiple priors", "identified set": 0 hits.
- Bayesian list papers (71 OpenAlex hits for Bayesian/prior/posterior): Lu and Traunmueller 2026 PSRM (informative
  priors, bayeslist), Rendall, Jackson and Handcock 2026 SocArXiv (saturated multinomial and proportional-odds
  models), Hussain et al. 2013 (single-sample ICT). All point-identified: no design effect, no liars. Seed records
  le-W7124448000, le-W7241984361 and le-W2112046477 were read.
- General mechanism papers: Giacomini and Kitagawa 2021 (Econometrica); Moon and Schorfheide 2012; Kitagawa, Montiel
  Olea, Payne and Velez 2020, J. Econometrics 217(1):161-175 (posterior of nondifferentiable functions, coverage
  failure: the closest general result to b4-RB1 headline 1); Gustafson 2015; Ekeland, Galichon and Henry 2010,
  Economic Theory (optimal transport to measure falsifiability of incomplete models: closest to the W1min reading);
  Sommerfeld and Munk 2018 (inference for empirical Wasserstein distances on finite spaces; known from memory, not
  re-checked online).

## Proofs (b4-OT1)
Notation: F0, F1 are the CDFs of the control and treated counts; G is the treated arm's control-count law.
1. Box lemma. With w = 0, the treated count is T = Y1 + Z, so Y1 <= T <= Y1 + 1 and F1(y) <= F_G(y) <= F1(y+1).
   Conversely, if the box holds, the quantile coupling of (G, q1) has 0 <= T - Y1 <= 1; set Z = T - Y1. Couple Y0
   with Y1 in any way that has marginals (q0, G), glue it to (Y1, Z) conditionally on Y1, and the result is a
   type distribution. pi = E T - E Y1 = q1(J+1) + sum_{y<J}(F_G(y) - F1(y)).
2. On the integers, min over couplings of E|Y1 - Y0| = sum_y |F0(y) - F_G(y)|, attained by the quantile
   coupling. So an individual-level budget E|Y1-Y0| <= w has the same identified set as a distributional one.
3. Knapsack: maximise sum_y F(y) over F(y) in [F1(y), F1(y+1)] with sum_y |F(y) - F0(y)| <= w. The cheapest point
   is c = clip(F0, box) at cost V_dn + V_up. Moving a coordinate further costs one unit per unit and changes the
   objective by one unit, until the box binds. This gives Theorem 1. The transport form follows from
   (F0 - F1) + 2 (F1 - F0)_+ = |F0 - F1|, and the corresponding identity for F1(y+1). Geodesic reading:
   W1(q0, q0+1) = 1, and q1 has no design effect iff W1(q0, q1) + W1(q1, q0+1) = 1, with W1(q0, q1) = pi.
4. One-item moves: each mover crosses exactly one CDF boundary, so P(move) = E|move| >= W1, and the quantile
   coupling attains it when F0(y-1) <= F_G(y) <= F0(y+1). The cost sandwich for k^p, p >= 1, is in ideas.json.
Every closed form was checked against the engine LP (s1, s6).

## Runs (results/<stamp>/, each with manifest.json)
- s1_transport_bounds.py  20261213T200318520104Z-ecb8ec52  W1 / mean / TV / one-item / k^p on 31 datasets
- s2_robust_bayes_real.py 20261213T200640250410Z-ab02cb91  GK on 31 datasets plus 155 placebo splits
- s3_coverage.py          20261213T200735093077Z-005986cf  coverage and false-alarm simulation (ADEMP above)
- s4_transparent_prior.py 20261213T201012903831Z-14c0275f  limiting posterior under a uniform prior on G
- s5_placebo_ratio.py     20261213T201114359657Z-beaffab7  TV / one-item width ratio on placebo splits
- s6_random_check.py      20261213T201150372721Z-1c5c5025  closed forms vs LP on 400 random instances
- s7_bi_test_real.py      20261213T201210450560Z-44e83cb9  Bonferroni type-share test, real and placebo data
Helpers: otlib.py (closed forms, TransportBudget and MaxDisplacement assumptions), bayeslib.py, s3_helpers.py (a
verbatim copy of bi_test_rejects). Early checks were also run ad hoc with python -c; every reported number comes
from a stamped run.

## What I tried and dropped
- W1 bounds strictly tighter than mean-cap bounds: false on Blair-Imai-consistent data (proved equal). Kept as a
  negative headline: a transport budget buys nothing for prevalence over a mean cap unless the data violate the
  inequalities.
- TV + one-item moves always equal W1(eps): false in general (26 of 96 feasible random instances differ). True
  on all 31 datasets at the slacks used.
- Costs k^p with p >= 1 tighter than W1: not on these data (equal on 31 of 31).
- GK posterior-mean set lying inside the plug-in set (Jensen): true for the lower end only; the upper end moves
  out because of the Dirichlet(1/2) prior and conditioning on a non-empty set. Not a headline.
- Gustafson-style prior-driven narrowing: a uniform prior on G within the W1 set gives a 95% interval of 85-90%
  of the set's width at J = 3-4 (s4). Too small to headline; it is reported in the RB1 statement.
- The I ("interior") DGM is not far from the kinks: its smallest type shares, 0.1/(2(J+1)), are about one SE
  from 0. That is why GK coverage there is 0.92-0.94 and not 0.95.

## Caveats for refuters
- The Bonferroni type-share test is our own simple test, not the Blair-Imai 2012 R implementation (round 3
  showed that rebuilding that one is error-prone). We claim nothing about the published test.
- s3_helpers.bi_test_rejects can take sqrt of a tiny negative variance when a CDF equals 1 in floating point
  (RuntimeWarning). The comparison is then False (no rejection). That term is a type share of exactly 0 in a
  cell with no variance, so the effect is negligible.
- GK region: shortest interval found by an 80-point grid over the lower end. This is an approximation, but it
  is the same for the bootstrap region, and the two agree to about 0.005.
- Not needed but missing: nothing.
- The manifests hash each script, not otlib.py. Functions were only appended to otlib.py after s1 ran
  (w1_dist, w1_bounds_transport, vec_bounds, box_knapsack_bounds), so re-running s1 gives the same numbers.
