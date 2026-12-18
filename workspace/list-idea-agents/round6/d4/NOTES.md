# d4 NOTES (round 6, angle: sensitive outcomes in randomized trials)

## Step 1 (setup, 2026-12-18)
Crossed design: intervention T in {0,1} x list arm Z in {0,1}. Y = C(t) + Z*S(t) under no design effect / no liars.
Held-out care: idea relaxes ONE of (a) T moving the control items (a design effect, per brief) with no liars and
no false confessions, or (b) liars with no design effect of either kind (C same in all four cells). Never both.

Candidate direction (main): the control-list arms (Z=0) carry zero information about the ATE on S when T does not
touch the control items; their only value is insurance against T moving the control items. Plan:
 1. efficiency: locally saturated model => efficient influence function of tau ignores Z=0 data.
 2. minimax-linear design over allocations and estimators U - lambda*D with |beta| <= b: closed form + threshold.
 3. liars (no design effect): both estimators have identical bias; control arms protect against nothing there.
 4. boundary of the class: points where a Blair-Imai inequality binds (control arm may then add information).
Possible idea 2: heterogeneity by the latent control count (needs control arms) - within-stratum Frechet bounds.

## Step 2: home-field / practice search (done)
- Practice: list outcome in an RCT is analysed as the T x list-arm interaction of a crossed 2x2 (Peterman et al.
  2019 Zambia Child Grant cRCT, IPV list: "effect given by the coefficient on the interaction", null and possibly
  underpowered; World Bank Development Impact blog "list experiments bleg": blocking list arm on intervention,
  "a difference-in-difference rather than a single difference", "more demanding from a power perspective").
  DIME wiki: notes the RCT treatment "may affect the response distributions"; no treated-list-only design.
- Glynn 2013 (POQ) gives prevalence sample-size formulas; Aronow-Coppock-Crawford-Green 2015 combine list + DQ;
  neither treats the trial ATE design.
- Home field: (i) McKenzie 2012 (J Dev Econ) and Frison & Pocock 1992: baseline-adjusted (ANCOVA) vs DiD vs
  post-only; DiD beats post-only only when the baseline correlation exceeds 1/2; with correlation 0 DiD doubles
  the variance. The control-list arm is a "baseline" taken on other people (correlation 0 under individual
  randomization). (ii) Bias-aware minimax linear estimation with a bounded nuisance: Donoho 1994 (linear minimax
  within 1.25 of minimax), Armstrong & Kolesar (2018 Econometrica; 2020/2021 bias-aware CIs). (iii) Negative-control
  outcomes (Lipsitch et al. 2010) - the control-list count is a negative-control outcome for T. (iv) Nondifferential
  outcome misclassification preserves the null (Bross 1954).

## Step 3: results and proofs

Notation. Respondents i.i.d.; T and Z randomized independently of potential outcomes; cell shares pi_tz.
Y = reported count. Q_t = law of Y | T=t, Z=1 (treated list); P_t = law of Y | T=t, Z=0 (control list).
A1 (no list design effect): Y(t,z) = C(t) + z*S(t).   A3: no liars, no false confessions (S reported truthfully).
A2 (intervention does not move the control items on average): E C(1) = E C(0). [per-person C(1)=C(0) implies it]
tau = E S(1) - E S(0).  sigma_tz = SD(Y | T=t, Z=z).  A = sigma_11 + sigma_01, B = sigma_10 + sigma_00.

Lemma 1 (one arm). Given laws P (of C) and Q (of C+S) on {0..J} and {0..J+1}, a joint law of (C,S) exists iff
a_y := F_P(y) - F_Q(y) >= 0 and b_y := F_Q(y) - F_P(y-1) >= 0 for all y, and then it is unique with
P(C=y,S=1)=a_y, P(C=y,S=0)=b_y.  Proof: F_Q(y) = sum_{k<=y} b_k + sum_{k<=y-1} a_k = F_P(y) - a_y, since
a_k + b_k = p_k. So a_y = F_P(y)-F_Q(y), b_y = p_y - a_y = F_Q(y) - F_P(y-1); the joint exists iff these are >= 0.
(This is the Blair-Imai 2012 / Imai 2011 type-share identity.)
Lemma 2 (two intervention arms). (Q1,Q0,P1,P0) arise from some population satisfying A1,A3 iff Lemma 1's
inequalities hold for (P_t,Q_t), t=0,1. Proof: necessity per arm; sufficiency: build (C(t),S(t)) per arm from
Lemma 1 and couple the arms arbitrarily (e.g. independently) - potential outcomes across arms are never jointly
observed. Under per-person C(1)=C(0) add P1=P0 and glue conditionally on C (S(0) indep S(1) given C).
Under A2 alone add mean(P1)=mean(P0).

Theorem 1 (the control-list arms carry zero information about tau). Under A1, A2, A3, at every point of the model
where all type shares a_y, b_y of both arms are strictly positive (interior), for any allocation with
pi_11, pi_01 > 0, the information bound for tau is
     V*(pi) = Var_Q1(Y)/pi_11 + Var_Q0(Y)/pi_01        (per respondent; divide by n),
which does not depend on pi_10, pi_00 (and holds with pi_10 = pi_00 = 0). The difference of treated-list means
Ybar_11 - Ybar_01 attains it. Hence, at a fixed total n, every design with control-list share pi_0 > 0 is
strictly less efficient for tau than the design that gives every respondent the treated list, and the best
crossed design needs (A+B)^2/A^2 times the sample of the best treated-list-only design (Neyman allocations);
balanced vs balanced: 2*(1 + (s10^2+s00^2)/(s11^2+s01^2)).
Proof. Under A2, tau = (mean Q1 - mean P1) - (mean Q0 - mean P0) = mean Q1 - mean Q0 on the model. By Lemma 2 at
an interior point all inequalities are strict, so a neighbourhood of (Q1,Q0) in the product of simplices is in
the model for any fixed admissible (P1,P0); the model is locally the product {Q1 free} x {Q0 free} x {P-model}
where the P-model is the full simplex pair (no A2 restriction needed at the level of laws), P1=P0, or the
equal-means set - in every case a restriction on (P1,P0) only. Data from the four cells are independent given
the cell counts and the log-likelihood is additive across cells, so the Fisher information is block diagonal
with blocks (Q1), (Q0), (P1,P0). The functional tau = mean Q1 - mean Q0 has zero derivative in the P-block.
For a block-diagonal information I = diag(I_Q, I_P) and gradient g = (g_Q, 0), g' I^{-1} g = g_Q' I_Q^{-1} g_Q,
which involves only the Q-blocks: for a multinomial with cell probabilities Q_t observed with n*pi_t1 draws, the
bound for its mean is Var_Qt(Y)/(n pi_t1). Summing the independent blocks gives V*. The finite-support
multinomial model is the nonparametric model, so this is also the semiparametric bound; Ybar_11 - Ybar_01 is the
(regular, asymptotically linear) plug-in with that variance. For the allocation claim: with pi_0 = pi_10+pi_00,
min over pi_11+pi_01 = 1-pi_0 of V* is (s11+s01)^2/(1-pi_0) by Cauchy-Schwarz, increasing in pi_0. The crossed
interaction estimator's variance at its own Neyman allocation is (A+B)^2 (Cauchy-Schwarz over four cells), and it
is efficient for tau only in the model without A2 (where tau needs the P-block). QED.
Remark (boundary; NOT proved): where some a_y or b_y = 0 the local model is a convex cone, not a neighbourhood;
constrained estimators (e.g. ML) can then borrow from the control-list arms (non-regular gains). The linear span
of the tangent cone is still the full space, so the bound for regular estimators should be unchanged, but I have
not written out that argument; the computational check below only covers interior points (and probes near-
boundary points numerically).

Theorem 2 (what the control-list arms buy: minimax design when the intervention may move the control items).
Relax A2 only (keep A1 and A3: no list design effect, no liars, no false confessions): beta := E C(1) - E C(0),
known bound |beta| <= b. (By A1 beta is the same in both list arms.)
(i) The linear estimators sum c_tz Ybar_tz whose bias is bounded over the model are exactly
    tau_lambda = (Ybar_11 - Ybar_01) - lambda (Ybar_10 - Ybar_00),  bias = (1-lambda) beta.
Proof: E Ybar_tz = mu_t + z p_t (mu_t = E C(t), p_t = E S(t)). E sum c Ybar = p1 c11 + p0 c01 + mu1(c11+c10)
+ mu0(c01+c00). Recovering p1-p0 for all p's forces c11=1, c01=-1; writing mu1 = mu0 + beta, the mu0 coefficient
(c10+c00) must be 0 (mu0 unrestricted), leaving bias beta(1+c10); set lambda = -c10.
(ii) Worst-case MSE over |beta|<=b and over allocations (treating the cell SDs as fixed):
    min_pi max_beta MSE = min_lambda (1-lambda)^2 b^2 + (A + |lambda| B)^2 / n,
with Neyman allocation pi_11:pi_01:pi_10:pi_00 = s11 : s01 : lambda s10 : lambda s00.
The minimizer is lambda* = max(0, (b^2 - AB/n)/(b^2 + B^2/n)) < 1, and the minimax risk is
    R* = b^2 + A^2/n                              if b^2 <= AB/n  (drop the control-list arms entirely),
    R* = (A+B)^2 b^2 / (n b^2 + B^2)               if b^2 >  AB/n.
So the control-list arms should be fielded iff b > sqrt(AB/n), and the standard full interaction (lambda=1,
risk (A+B)^2/n) is never minimax for finite b; its excess risk factor is 1 + B^2/(n b^2) above the threshold
and (A+B)^2/(n b^2 + A^2) below it.
Proof: for fixed lambda, max over beta puts |beta|=b; min over pi of sum w_k^2/pi_k with weights
(s11, s01, |lambda| s10, |lambda| s00) is (sum w_k)^2 (Cauchy-Schwarz, equality at pi_k prop. to w_k). lambda<0
is dominated by -lambda... (|lambda| enters variance; (1-lambda)^2 > (1-|lambda|)^2), lambda>1 is dominated by
lambda=1 (larger variance, larger |1-lambda|). On [0,1], g(lambda) = (1-lambda)^2 b^2 + (A+lambda B)^2/n is
strictly convex; g'(lambda)=0 gives lambda*; g'(0) = 2(AB/n - b^2) >= 0 iff b^2 <= AB/n, then lambda*=0.
With u = 1-lambda, g = u^2 b^2 + (A+B-uB)^2/n, minimized at u* = B(A+B)/(n b^2 + B^2), value
(A+B)^2 b^2/(n b^2 + B^2). QED.
Remarks: (a) In a Gaussian limit this is a one-dimensional bounded-nuisance problem; by Donoho (1994) the linear
minimax risk is within a factor 1.25 of the minimax risk over all estimators, so (ii) is near-optimal over all
estimators (not only linear ones). (b) If the intervention moves the control items for at most a share eps of
respondents by at most J items each, b = eps*J. (c) Cluster trials (T by cluster, Z within cluster): with b=0
the optimal lambda is the regression coefficient of the cluster's treated-list mean on its control-list mean
(ANCOVA logic, McKenzie 2012): lambda* = Cov/Var of cluster means, which is >0 when control counts share a
cluster component; so in cluster trials the control-list arms regain value through the between-cluster variance
of C. Only derived, not checked.

Corollary 3 (liars; no design effect of either kind). Under A1 and per-person C(1)=C(0) with any reporting
rule S*_t in {0,1} (liars and false confessions allowed): E[interaction] = E[treated-list difference] =
E S*(1) - E S*(0). The control-list arms remove none of the misreporting bias (proof: substitute
Y = C + z S*_t; C cancels in both). Held-out check: design effect kept at zero throughout; this corollary relaxes
only no-liars.

## Step 4: Theorem 1 check (done)
scripts/check_thm1.py, results/<stamp>/thm1_check.json: exact sympy CR bound equals Var_Q1/pi11 + Var_Q0/pi01 and
is free of pi10, pi00 at 3 rational interior points (J=1,2,2); numeric (finite-difference info) 300 random cases
J=1..6 incl. near-boundary type shares 1e-4: max relative error 2.4e-6 (control-arm share scaled x0.1, x1, x10).

## ADEMP plan for Theorem 2 / design comparison (written before simulating)
- Aims: do the closed forms (lambda*, R*, threshold sqrt(AB/n)) match brute-force minimax over allocation x lambda;
  does the treated-list-only estimator keep nominal size under the null tau=0 with beta=0, and how badly does it
  fail when the intervention moves the control items (beta != 0)? Counting against: brute force beating closed
  form; size off nominal at beta=0; minimax design worse than the standard 2x2 at some |beta|<=b.
- DGMs (all satisfy A1 and A3 by construction: no list design effect, no liars, no false confessions):
  J=4 controls, C ~ Binomial(4, 0.4) (+ shift), S(t) ~ Bern(p_t), C indep S. n = 2000.
  G0 null: p0=p1=0.2, beta=0.  G1: p0=0.2, p1=0.3, beta=0.  G2 (violates A2): p0=p1=0.2, intervention adds one
  control item for share eps of respondents (beta = eps), eps in {0.05, 0.1, 0.2}.  G3: p1=0.3 with eps=0.1.
- Estimands: tau = p1 - p0 (exact).
- Methods: M1 standard balanced 2x2 interaction (Wald SE); M2 treated-list-only balanced difference (Wald SE);
  M3 minimax design for b = 0.1 (lambda*, Neyman allocation) with bias-unaware Wald SE (reported for MSE only).
  Hypotheses tried listed in ideas.json ademp.methods.
- Performance: bias, SD, RMSE, rejection of tau=0 at 5% (two-sided); 4000 reps (MCSE of a 5% rate ~0.0035).
- Real data: all 31 datasets in listdata.datasets(); per dataset the treated and control arm SDs stand in for
  the trial's arms (same SDs in both intervention arms); report sample-size ratio of standard 2x2 to
  treated-list-only (balanced vs balanced, Neyman vs Neyman) and threshold b* at n=2000. Chosen before looking.

## Step 5: Theorem 2 + Monte Carlo + real data (done)
scripts/check_thm2.py, results/20261218T182737905820Z-6fbed6ed/thm2_check.json.
- Closed form vs random-search brute force (4000 allocations x 401 lambdas + treated-only designs), 21 cases
  (3 SD sets x 7 values of b incl. 0 and the threshold): brute force never beats the closed form (max gap +0.97%,
  search error). Excess risk of the standard full interaction: 2.7-4.0 at b=0, 1.6-2.0 at the threshold,
  1.05-1.24 at b=0.1, ~1.0 at b=1 (n=2000).
- MC (n=2000, 4000 reps, J=4): G0 null: sizes 0.052 (2x2), 0.051 (treated-only), 0.051 (minimax b=.1); SDs
  0.091 / 0.047 / 0.076. G1 tau=.1: power 0.20 / 0.55 / 0.27. G2 (intervention adds one control item for share
  eps): treated-only bias = eps exactly (0.05/0.10/0.20), size 0.18/0.55/0.99; 2x2 unbiased; minimax (b=.1) bias
  0.019/0.033/0.069, RMSE 0.079/0.084 (< 2x2's 0.091/0.094) inside the bound, 0.106 > 0.094 outside (eps=.2>b).
  Its bias-unaware Wald size rises to 0.071 at beta=b: inference needs bias-aware (Armstrong-Kolesar) intervals.
- Real data, 31 of 31 datasets (treated/control-arm SDs standing in for both intervention arms): standard
  balanced 2x2 needs 2.95-3.86 (median 3.50) times the sample of the balanced treated-list-only design for the same
  variance of tau; Neyman vs Neyman 2.85-3.86 (median 3.48). Threshold b* at n=2000: 0.036-0.067 items (median
  0.042): if the intervention can be ruled out from moving the mean control count by more than ~0.04 items, the
  control-list arms should not be fielded at all for the ATE.

## Size, honestly
Both results are proved for the whole class (any J, any interior point, any allocation; any linear estimator with
bounded bias). But each is a short corollary of known pieces: T1 = block-diagonal information + the type-share
identity (Imai 2011/Blair-Imai 2012); T2 = bias-aware linear minimax with one bounded nuisance (Donoho 1994,
Armstrong-Kolesar) plus Cauchy-Schwarz allocation. Labelled "proposition". Practical size is large (~3.5x sample).

## Dropped / not pursued
- Idea 2 candidate (effect heterogeneity by the latent control count; conditional Frechet bounds within C strata,
  which DO need the control-list arms): a direct application of Heckman-Smith-Clements 1997 / Fan-Park 2010 with a
  latent covariate whose joint law is identified; left as a lead, not written up (usage).
- Cluster-trial ANCOVA lambda (remark c): derived only.
- Liars: Corollary 3 only (design effect zero throughout). No model with both relaxed was considered. Held-out
  rule not approached.

## Step 6: ideas.json written (d4-1), lint 0 errors 0 warnings expected; finished.
