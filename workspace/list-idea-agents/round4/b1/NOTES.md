# b1 notes (round 4): shape constraints and algebraic structure of the control count; tensor / latent-class identifiability

Assigned mechanisms: (1) the control count as a sum of J binary items (Poisson-binomial laws, log-concavity,
Newton's inequalities, total positivity); (2) algebraic statistics / tensor identifiability (Kruskal,
Allman-Matias-Rhodes) for multiple lists.

Everything below is computed by the scripts in `scripts/`, each run inside `runstamp.Run` with root `results/`.
Runs cited:
- `results/20261213T200617932973Z-4ae6aa5a/` privacy_newton.py (theorem check, frontiers, audit, size check)
- `results/20261213T202658200085Z-6cdd713b/` frontier_cost.py (independence cost on the frontier)
- `results/20261213T202714086074Z-3f917898/` frontier_gridcheck.py (grid check of the SLSQP frontier, J = 4)
- `results/20261213T204938588811Z-13ca526d/` shape_tests.py (cone and Poisson-binomial tests, bootstrap B = 99, null rate)
- `results/20261213T205953223507Z-61b5c54c/` shape_holm.py (chi2_J-bound p-values, Holm over 28 arms)
- A first shape_tests.py run (B = 199, two null draws per arm) was killed after 40 minutes for speed and its empty
  run folder removed; the settings were reduced (B = 99, one null draw per arm, B = 49 for nulls) and rerun.
- `results/20261213T201940288370Z-bc5fbfec/` double_list_ident.py (double-list identification)

Counting convention: a control-arm property is counted over distinct control arms. `listdata.datasets()` has 31
datasets; KCG97_1/2, MPY14_1/2 and AALL1/2 share a control arm, so there are 28 distinct control arms (the first
key of each is used). Treated-arm counts are over the 31 datasets.

## Literature search (closest work found)

Searched OpenAlex (keyword and semantic) and the web for: list experiment / item count technique with Poisson
binomial, log-concave, Newton's inequalities, real-rooted, item independence, latent class, Kruskal, mixture of
binomials, privacy of the control count, negatively correlated control items.
- Imai (2011, JASA) and Blair and Imai (2012, Political Analysis): control count modelled as binomial (binomial
  logistic regression) given covariates and the trait; beta-binomial "if overdispersion is a concern due to possible
  positive correlation among control items"; for the modified design the exact likelihood is Poisson-binomial
  ("the sum of independent, but heterogeneous, Bernoulli random variables"), with "variance no greater than that
  of the Binomial". They criticise Corstange's LISTIT for assuming conditional independence of items. No test of
  the binomial or beta-binomial shape; no mention of underdispersion; no privacy analysis of the control count.
- Corstange (2009, Political Analysis), LISTIT: items independent given covariates, item probabilities from a
  direct-question control sample.
- Glynn (2013, POQ): choose negatively correlated control items to cut variance and ceiling/floor effects. This is
  the design practice idea B1-PRIV formalises: independence provably cannot deliver it.
- Privacy of list answers is measured in the item-count literature (seed LE.priv3.posterior_privacy_known) and the
  geometric control distribution is the unconstrained optimum (seed LE.priv3.geometric_optimum). I found no paper
  that bounds privacy for lists of independent items or uses Newton's inequalities / real-rootedness for lists.
- Teicher (1963) binomial-mixture identifiability (J >= 2r - 1), Kruskal (1977), Allman, Matias and Rhodes (2009,
  Ann. Stat.) latent-structure identifiability: no application to list counts found. le-W2061295882 (seed record)
  names double-list ML "where each respondent has two control counts that share the latent trait" without
  derivation. Round 1 DES2 (title only: "Double list experiment under design effects and liars, with the
  within-person joint counts") and round 2 F2T-D (double list with randomized order) are the nearest earlier ideas
  to B1-DBL; I could not read their content.
- Poisson-binomial characterisation (a pmf on 0..J is the law of a sum of J independent Bernoullis iff its
  generating polynomial has only real, non-positive roots) and Newton's inequalities are classical
  (Newton; Hardy-Littlewood-Polya; Pitman 1997 J. Comb. Theory A; Liggett 1997 ultra-log-concavity).

## Idea B1-PRIV: Newton's inequalities bound the privacy of independent-item lists

Definition. For a control-count law q on {0..J}, r_y = q(y-1)/q(y), y = 1..J, and eps_int(q) = max_y |log r_y|.
If the trait Z is independent of the control count and nobody misreports or shifts (the textbook case), a treated
respondent reporting y in 1..J moves the odds of Z = 1 by exactly r_y; counts 0 and J+1 reveal fully, with
probability q(0) (non-holders) and q(J) (holders). Let delta = max(q(0), q(J)).

Theorem 1. If the J control items are independent within respondents (q is Poisson-binomial; more generally if q is
ultra-log-concave of order J), then eps_int(q) >= log J, with equality iff q = Binomial(J, 1/2).
Proof. ULC of order J is (q_y / C(J,y))^2 >= (q_{y-1}/C(J,y-1)) (q_{y+1}/C(J,y+1)) for 1 <= y <= J-1 (Newton's
inequalities for the elementary symmetric means of the odds p_j/(1-p_j); real-rootedness implies them). Rearranged:
r_{y+1} / r_y >= C(J,y)^2 / (C(J,y-1) C(J,y+1)) = (y+1)(J-y+1) / (y (J-y)). The product over y = 1..J-1 telescopes to
J * J, so r_J / r_1 >= J^2, i.e. log r_J - log r_1 >= 2 log J, hence max(|log r_1|, |log r_J|) >= log J. If some
p_j is 0 or 1 a cell of q in 0..J is zero and eps_int is infinite. Equality forces every Newton inequality to be
tight (q proportional to C(J,y) rho^y, a binomial) and r_1 = 1/J, r_J = J (rho = 1), i.e. Binomial(J, 1/2). QED.
Checked numerically on 7 x 100,000 random Poisson-binomial laws, J = 2..8: smallest eps_int / log J = 1.0034.

Corollary (frontier). eps_PB(delta) = log J for delta >= 2^-J; for smaller delta it rises. Computed frontiers
(all laws: LP + bisection; Poisson-binomial: multistart SLSQP, upper bound, confirmed by a 2.79M-point grid for J = 4,
which never went below SLSQP):
- J = 3: no cost of independence for delta <= 1/8. Proof: the unconstrained optimum is (delta, x, x, delta), x = 1/2 -
  delta; its polynomial is (1 + s)(delta + (x - delta) s + delta s^2), real-rooted iff x >= 3 delta iff delta <= 1/8.
  Above 1/8 independence costs up to log 3 (at delta = 0.3 dependent items reach eps = 0, independent ones log 3).
- J = 4: independence costs 0.33 to 0.66 nats (odds factor 1.39 to 1.94) at every delta in [0.001, 1/16];
  J = 5: 0.38 to 0.65 nats (1.47 to 1.91) on [0.001, 1/32].
So "use negatively correlated items" (Glynn 2013) is not just a variance device: for J >= 4 it is necessary for the
privacy frontier, and for J = 3 it matters only when the design tolerates delta > 1/8.

Audit (28 control arms, bootstrap 2000, rule: 95th percentile of eps_int - eps_PB(delta) below 0): 5 of 28 arms
(AALL1, AMJ14_2, BIL14, FGMR16_2, RTF10) lie where no list of independent items can be; 8 of 28 at the point
estimate. All five have delta >= 2^-J, so their threshold is log J from Theorem 1, not a numerical frontier. Size
check: 200 draws per arm from the Poisson-binomial law on the frontier at the arm's delta: largest rejection rate 1%,
mean 0.18% (the rule is conservative). The audit is design-based: it uses only the control arm, so no list
assumption (design effect, liars) enters. What it shows: those designs' items are dependent within respondent. Those
five lists bought interior privacy by putting 22-36% of control mass at 0 or J; at their delta a dependent design
could reach eps = 0 (eps_all = 0 for all five except BIL14, 0.26).

## Idea B1-SHAPE: control-arm shape tests of control-item models

Lemma 2 (binomial cone). If Y | W ~ Binomial(J, g(W)) for any respondent characteristic W (covariates, the trait,
a latent class, a beta-distributed propensity), the control-arm law is a mixture of Binomial(J, p), i.e. lies in the
convex hull of the binomial curve (the Hausdorff moment cone of order J: m_k = E C(Y,k) / C(J,k) must be moments of a
law on [0,1]). In particular Var(Y) = J E[g(1-g)] + J^2 Var g = mu(1 - mu/J) + J(J-1) Var g >= mu(1 - mu/J): no such
model can be underdispersed relative to the binomial. This covers Imai's binomial and binomial-logistic ML (any
covariates, with the trait) and the beta-binomial ML. The test needs only the control arm, which no design effect or
misreport touches.
Lemma 3 (Poisson-binomial). Population-level independence of the J items (no mixing) puts q in the real-rooted set.
Mixtures of Poisson-binomials (independence given covariates, as in LISTIT) are unrestricted, because point masses
are degenerate Poisson-binomials; so Lemma 3 tests only the no-mixing model.
Fitting: the MLE over the cone is computed over mixtures of K = 3 binomials. When the empirical law is outside the
cone its projection lies on the cone's boundary, and boundary points of the moment space of order J have a unique
canonical representation of index below (J+2)/2 (Karlin and Studden 1966), i.e. at most 3 atoms for J <= 4. For an
interior point a 3-atom fit may be slightly short of exact, which can only raise the LR; in practice the K = 3 fit
matched or beat a 401-point grid NPMLE on all 28 arms (LR differences <= 0.4) and gave LR = 0 on the in-cone arms.

Inference: the bootstrap p-values (B = 99) cannot pass Holm at 28 tests (smallest p = 0.01), so the headline counts
use the bound p = P(chi2_J >= LR): for any q* in the model set, LR(set) <= LR({q*}) -> chi2_J, so it is
asymptotically conservative for both (convex and nonconvex) sets.

Results (28 distinct control arms; shape_holm run):
- Binomial cone rejected (Holm): 12 of 28: ACCG15_1, ACCG15_2, ACCG15_3, AMJ14_2, CRAN_mexico, Coppock17, Eady17
  (LR 818, n = 11,242), GLYNN13 (LR 149), IPG15, LPS16_1 (LR 115), MGJ15_1 (LR 134), MGJ15_2. Unadjusted bootstrap
  p <= 0.05: 19 of 28. Variance-ratio 95% CI entirely below 1 (pointwise): 11 of 28. AMJ14_2 is overdispersed yet out
  of the cone (higher-order moment conditions).
- Population-level item independence (Poisson-binomial) rejected (Holm): 14 of 28: AALL1, ACCG15_1, ACCG15_5,
  AMJ14_1, AMJ14_2, BIL14, Eady17, FGMR16_1, FGMR16_2, GKMON12, KCG97_1, LPS16_1, MGJ15_2, RTF10. Unadjusted: 20 of 28.
- At least one rejected (Holm): 21 of 28; both: 5 (ACCG15_1, AMJ14_2, Eady17, LPS16_1, MGJ15_2); neither: 7
  (ACCG15_4, CRAN_mis, GKN15, HM09, LPS16_2, MPY14_1, RIS16).
- Treated arms, independence of all J+1 items (Holm over 31): 21 of 31 rejected.
- Null check (one draw per arm from its fitted null law): Holm rejections 0 of 28 for both tests; unadjusted at 0.05,
  cone 1 of 28 (chi2 bound) or 2 of 28 (bootstrap p, B = 49), PB 0 of 28.
Reading: the binomial-type control models used by list ML estimators (binomial, binomial-logistic with any
covariates, beta-binomial) are contradicted by the control arm of 12 lists, mostly the underdispersed ones that
follow Glynn's negatively-correlated-items advice; population-level independence fails mostly in overdispersed lists
(mixing over respondents). Mixtures of Poisson-binomials (independence given covariates, LISTIT) are not testable
this way. I did not quantify the consequence for ML prevalence estimates (I would first have to reproduce a
published ML estimate; listed as a lead).

## Idea B1-DBL: the double list identifies the trait x both control counts table

Theorem 4. Double list, every respondent answers lists A and B, group 1 has the sensitive item in A, group 2 in B,
both lists satisfy no design effect, no liars, no false confessions. Then the full joint law of (Z, C_A, C_B) is
point identified, and the only testable restrictions (beyond normalisation) are that T_A + C_B in group 1 and
C_A + T_B in group 2 have the same law: J_A + J_B + 1 equalities.
Proof (constructive). Write u(a,b) = P(Z=1, C_A=a, C_B=b), v(a,b) = P(Z=0, ...). Group 1: M1(t,b) = v(t,b) +
u(t-1,b); group 2: M2(a,t) = v(a,t) + u(a,t-1). Substituting v from M1 into M2: u(a,t-1) = u(a-1,t) + M2(a,t) -
M1(a,t) (a = 0..J_A, t = 1..J_B, u(-1,.) = 0), and u(a,J_B) = M2(a,J_B+1). This determines u row by row; then
v(t,b) = M1(t,b) - u(t-1,b). The remaining equations are linear in the data and span exactly the contrasts
P1(T_A + C_B = s) - P2(C_A + T_B = s), s = 0..J_A+J_B+1 (one of them, equal totals, is automatic). Verified by rank
and left-null-space computation and by exact recovery from random laws for all J_A, J_B in 1..6 (max error 7e-17).
A single list identifies only P(C_A = a, Z = z) (Blair-Imai); the pairing within respondents is what identifies the
three-way table.
Why it matters for the tensor mechanism: latent-class (Kruskal / Allman-Matias-Rhodes) treatments of several lists
rest on local independence C_A independent of C_B given Z. Theorem 4 makes that assumption testable from a double
list ((J_A)(J_B) restrictions per trait value) under the standard assumptions alone. No double-list counts are in
sandbox/bounds/data/lists.json, so there is no real-data check (the records mention double lists in
le-W2779002779 and le-W1539027214 but give no joint tables).

## Lines tried and dropped

1. Full independence of all J+1 treated items with a design effect: under item independence in both arms the
   treated polynomial is real-rooted and the prevalence is one of its J+1 "root probabilities", whatever the design
   effect. Dropped as an idea: the treated arms reject independence (shape_tests run), and the model assumes the
   trait independent of the control items. Kept as a remark.
2. Functional-form identification under Imai's binomial model: with J >= 3 the binomial-mixture structure
   (Teicher 1963: mixtures of r binomials identifiable iff J >= 2r - 1) identifies the prevalence from the control
   arm alone. STOPPED: a prevalence identified from the control arm alone is untouched by anything that happens in
   the treated arm, so following it leads straight to prevalence with the design effect and the no-liars
   assumption relaxed together, the held-out question. I did not compute it or any liar or design-effect
   estimate from it. (The binomial model is refuted by its own control arms in many datasets anyway, B1-SHAPE.)
3. Kruskal / Allman-Matias-Rhodes for three or more lists: with local independence across lists given Z, Kruskal's
   condition (k_A + k_B + k_C >= 2r + 2, r = 2) holds generically and identifies the per-list count laws given Z and
   P(Z = 1). Under the standard assumptions all of that is already identified by randomisation (Blair-Imai), so the
   tensor argument adds nothing there; its only use would be to replace randomisation-based assumptions, i.e. to
   identify prevalence with misreporting or design effects relaxed, which again leads to the held-out question.
   STOPPED. What survives is B1-DBL (testing the local-independence premise).
4. Shape constraints (Poisson-binomial or log-concave conditional laws) added to the design-effect LP: nonconvex;
   not pursued once the shape tests showed the population-level shapes are refuted in most arms, so tightening
   bounds with them would rest on assumptions the data reject. Not computed.
5. Real-rootedness of the point estimate as a test: dropped in favour of LR tests (point estimates are complex-rooted
   in 26 of 28 control arms, but e.g. GLYNN13 fits a Poisson-binomial with LR 1.1).

## Things I would need that are not here
Item-level marginals of control items (direct-question control samples, as in Corstange's design) would let the
Poisson-binomial root multiset be checked against observed item prevalences. Joint double-list tables would let
Theorem 4's restriction and the local-independence test run on data.

Note on reproducibility: `scripts/shapes.py` (helper module) gained `binmix_mle` after the privacy_newton run; the
functions that run used (pb_pmf, eps_int) are unchanged. Runstamp hashes only the main script.
