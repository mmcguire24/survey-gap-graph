# d3 NOTES (round 6, angle: strategic respondents)

## Step 0. Reading done
BRIEF.md, seed/mechanisms_map.json (d3), briefs/idea_agent.md, headline_schema.json, lint_ideas.py,
known_results.json (privacy items LE.priv1-5, LE.priv3.*, LE.r4.*), earlier_ideas.json (titles only).
Relevant earlier work in seed: PRIV1 (privacy-monotone liars, lying rates ordered by disclosure risk under
truthful posteriors), PRIV3 (pure-eps impossible for bounded lists; geometric control distribution is the
privacy optimum), B1-PRIV/LE.r4 (independent items -> privacy floor). None of them is an incentive-compatibility
(equilibrium) analysis, as far as the titles and plain statements show.

## Held-out rule: how this angle is kept inside it
Respondents may misreport ONLY their answer to the sensitive item. Control items are answered truthfully and
identically in both arms (no design effect, no strategic control answering). Nothing below allows a design
effect. A first version of the model let non-holders shade their control count down in the treatment arm to lower
the posterior; that is arm-dependent control answering (a design effect together with strategic answering) and
was DROPPED before any computation (stopped here: "strategic control answering" line).

## Model
T in {0,1} sensitive trait, P(T=1)=pi in (0,1). Control count C on {0,1,2,...}, pmf q, finite variance,
independent of T (dependence handled in Corollary 3). Treatment-arm report R = C + S, S in {0,1} the respondent's
chosen answer to the sensitive item. Researcher's posterior mu(r) = P(T=1 | R=r, treatment arm).
Utility: -kappa*1{S != T} - lambda*mu(R), kappa, lambda > 0; theta = kappa/lambda ("lie aversion relative to
privacy concern"). Under the truthful profile S=T, mu_T(r) = pi q(r-1) / (pi q(r-1) + (1-pi) q(r)).
The only deviation open to a holder at c is r=c (omit the item); to a non-holder at c, r=c+1 (false confession).
Both land on the equilibrium path whenever q(c)>0, so no off-path beliefs are needed.
Truthful is an equilibrium for every respondent iff
  D+(q) := max_{c: q(c)>0} [mu_T(c+1) - mu_T(c)] <= theta   (holders)  and
  D-(q) := max_{c: q(c)>0} [mu_T(c) - mu_T(c+1)] <= theta   (non-holders).
(Heterogeneous theta: "every respondent truthful" means theta_min = ess inf theta.)

## Theorem 1 (IC-variance frontier). If every holder answering truthfully is an equilibrium at lie aversion
theta (i.e. D+(q) <= theta), then
      Var(C) >= pi(1-pi)(1-theta)/theta.
Equality holds iff 1/theta = N is an integer and C - a ~ Binomial(N-1, pi) for some integer a >= 0
(N-1 i.i.d. control items, each with prevalence exactly pi, so the sensitive item is exchangeable with them).
Then mu_T(r) = (r-a)/N on the whole support. The same bound and equality case hold for full IC (D+ and D-).

Proof.
L1 (covariance identity). mu_T(R) = E[T|R], so Cov(mu_T(R), R) = Cov(T, R) = Var(T) + Cov(T, C) = pi(1-pi).
L2 (one-sided Lipschitz). For r > r' in supp(R): mu_T(r) - mu_T(r') <= theta (r - r').
  supp(R) = supp(C) U (supp(C)+1) is a union of blocks of consecutive integers. Within a block, every consecutive
  pair (k, k+1) has either k in supp(C) (then the increment is <= theta by IC) or k not in supp(C); in the latter
  case k is reached only by holders, so mu_T(k) = 1 and the increment mu_T(k+1) - 1 <= 0. Telescoping gives the
  claim inside a block. If r and r' are in different blocks, let d be the lowest point of r's block. d-1 is not in
  supp(R), so d-1 not in supp(C), so d is reached only by non-holders: mu_T(d) = 0. Then
  mu_T(r) - mu_T(r') <= mu_T(r) - mu_T(d) <= theta (r - d) <= theta (r - r'), using mu_T(r') >= 0.
L3 (symmetrisation). With R' an independent copy of R, Cov(f(R), R) = (1/2) E[(f(R) - f(R'))(R - R')].
  By L2, (mu_T(R) - mu_T(R'))(R - R') <= theta (R - R')^2 for every pair (the case R < R' by symmetry).
  Hence pi(1-pi) = Cov(mu_T(R), R) <= theta * (1/2) E(R - R')^2 = theta Var(R) = theta (Var(C) + pi(1-pi)).
  Rearranging gives the bound. (If theta >= 1 the bound is <= 0 and trivial; increments never exceed 1.)
Equality. Equality in L3 needs (mu(r) - mu(r'))(r - r') = theta (r - r')^2 for all r, r' in supp(R), i.e. mu_T is
  affine with slope theta on supp(R). Let a = min supp(R) = min supp(C); a is reached only by non-holders, so
  mu_T(a) = 0 and mu_T(r) = theta (r - a). A gap in supp(R) would force a drop to 0 (proof of L2), so supp(R) is an
  interval; mu_T <= 1 forces it to be bounded, and its top point b = max supp(C) + 1 is reached only by holders,
  so mu_T(b) = 1, i.e. theta (b - a) = 1: N = 1/theta = b - a is an integer and supp(C) = {a, ..., a+N-1}.
  Solving mu_T(r) = (r-a)/N for the likelihood ratio, q(r-1)/q(r) = (r-a) / (rho (N - r + a)), rho = pi/(1-pi),
  gives q(a+k) proportional to C(N-1, k) rho^k, i.e. C - a ~ Binomial(N-1, pi). Conversely, for that design
  R - a ~ Binomial(N, pi) with the N items exchangeable, so P(T=1 | R=r) = (r-a)/N and the bound is attained.
  The binomial design also has D- = 0 (mu_T increasing), so it is fully IC; full IC implies D+ <= theta, so the
  bound holds for full IC too. QED.

Corollary 2 (finite lists). For q supported in {0,...,J}: D+(q) >= 1/(J+1), with equality iff C ~ Binomial(J, pi).
  Proof: mu_T(min supp C) = 0 and mu_T(max supp C + 1) = 1 are at most J+1 steps apart, and downward steps
  only add to what the upward steps must climb; equality needs J+1 equal steps of 1/(J+1), i.e. mu_T(r) = r/(J+1),
  which is the equality case of Theorem 1 with N = J+1, a = 0. So a J-item list can keep every holder truthful
  only if theta >= 1/(J+1), and only the exchangeable design reaches that.
Corollary 3 (control items correlated with T). Same proof, L1 becomes Cov(T,R) = pi(1-pi) + Cov(T,C):
  pi(1-pi) + Cov(T,C) <= theta (Var(C) + pi(1-pi) + 2 Cov(T,C)).
Corollary 4 (privacy-optimal design is far from IC). For the geometric design (the pure-privacy optimum, PRIV3),
  mu_T(r) = m for all r >= 1 and mu_T(0) = 0; E mu_T(R) = pi forces m > pi, so D+ = m > pi: the geometric design
  is never truthful-IC for theta <= pi, whatever its variance. Conversely the IC-optimal binomial design has
  mu_T(J+1) = 1 (no pure privacy). Privacy (max posterior) and incentive compatibility (max posterior STEP) are
  different functionals, and their optima are opposite designs.
Remark (non-linear privacy cost g(mu)). If cost is lambda*g(mu) with g increasing and g' >= gamma > 0, IC gives
  mu increments <= theta/gamma and Theorem 1 holds with theta/gamma. With g convex and g'(0)=0 the bound weakens.

What I could not finish: the exact frontier when 1/theta is not an integer (bound not attained; numerical
minimum reported in results), and the joint frontier with a max-posterior (pure privacy) constraint as well.

## Step 1. Computational check (results/20261218T182547029292Z-e02ae856/check_ic.json, scripts/check_ic.py)
- Exact rational arithmetic, N = 1..8 x pi in {1/10,1/3,1/2,7/9} (32 cases): binomial design has mu_T(r) = r/N
  exactly, Var(C) equals the bound exactly, D- <= 0. All 32 ok.
- 20,720 random designs (Dirichlet on {0..J}, J=1..14, a third with random support gaps; Poisson, negative
  binomial, geometric on {0..399}, pi in {.05,.2,.5,.8}): 0 violations of Theorem 1, 0 of Corollary 2; min slack 0
  (degenerate point-mass designs, D+=1, bound 0).
- Corollary 3 (C correlated with T): 5,000 random joint designs, 0 violations.
- Corollary 2 by direct minimisation of D+ (Nelder-Mead, 6 starts): reaches 1/(J+1) with TV to Binomial(J,pi)
  ~0 for J=1,2 and most pi; for J>=3 at small pi it stalls in local minima above the bound (the max is non-smooth);
  the exact binomial attains the bound, so these are optimiser failures, not counterexamples.
- Corollary 4: geometric design's D+ is 1.9x (Var 0.5) to 7x (Var 4) the frontier value at equal Var(C)
  (pi .05-.4).

## Step 2. Home field (searched 2026-12-18)
- Blume, Lai and Lim 2019, Games and Economic Behavior 113:356-380, "Eliciting private information with noise:
  the case of randomized response": respondents trade truth-telling preference against the posterior; truthful
  RR equilibria exist iff the posterior gap between the two answers is at most the relative truth preference
  (|mu(y) - mu(n)| <= rho); they design RR by maximal mutual information, not variance; no list experiments.
- Fisher and Flannery 2023, Review of Economic Design 27:635-667, "Designing randomized response surveys to
  support honest answers to stigmatizing questions": honesty set defined by posterior stigma gap a(N,p) <= lambda;
  interviewer picks noise and sample size within the honesty set. No list experiments.
- Chen, Chong, Kash, Moran, Vadhan (EC 2013 / ACM TEC 2016) "Truthful mechanisms for agents that value privacy":
  privacy cost bounded by a multiple of the log-likelihood-ratio effect of the report; DP mechanisms truthful.
- Nissim, Orlandi, Smorodinsky 2012 "Privacy-aware mechanism design" (EC; arXiv 1111.3350); Ghosh-Roth 2011
  (selling privacy at auction, cost eps*v); Xiao 2013 (privacy cost = mutual information). Lanke 1976 /
  Leysieffer-Warner 1976 jeopardy (max posterior) in RR.
- No game-theoretic / honest-equilibrium analysis of list experiments found (one search; not exhaustive).
So: the IC condition itself (posterior gap <= lie aversion) is the RR honest-equilibrium condition of Blume-Lai-Lim
and Fisher-Flannery carried to a count output where only the adjacent report is a feasible lie. What is not there:
the variance frontier over all count designs, the exchangeable-binomial equality case, the 1/(J+1) floor, and the
opposition to the privacy-optimal (geometric) design. The covariance-Lipschitz step (Cov(f(R),R) <= L Var R) is an
elementary inequality, so the theorem's proof is short; its size is in the class it covers.

## Step 3. Real-data audit and equilibrium computation (scripts/audit_eq.py, run 20261218T182659645940Z-fd9298cb)
- 31 of 31 datasets (listdata.datasets(), engine coordinate), pi = DiM clipped to [0.01,0.99] (clipped in 2):
  median D+ = 0.50, 2.4x the 1/(J+1) floor (range 1.5x-4.9x); largest step at the ceiling in 21 of 31; D+ >= 0.5
  in 15 of 31. Point estimates (control-arm empirical q has sampling noise; empty cells create gaps that put
  posterior 1 at the next count). Design property only; no prevalence is estimated under relaxed assumptions.
- Equilibrium with heterogeneous theta ~ U(0,tmax), non-holders held truthful (NoFalseConfessions), controls
  truthful (NoDesignEffect): fixed point a(c) = F(mu_a(c+1) - mu_a(c)) by damped iteration from 3 starts, all
  converge to the same point (residual < 1e-11). Binomial(J,pi) induces less lying than the geometric design with
  the same Var(C) in 17 of 18 configurations (exception pi=0.4, J=3, tmax=0.25: 0.571 vs 0.559). Lie shares are
  large in this toy calibration (13-57% of holders); the theta distribution is an assumption, not data.
- Uniqueness of the equilibrium is not proved (only 3 starts agree).

## Step 4. ideas.json written (D3-IC1, size_claim theorem); lint 0 errors.
Second idea not pursued (usage); the equilibrium-consistent identified-set idea is recorded under leads.
Held-out rule: no model here contains a design effect; misreporting is only of the sensitive item.
