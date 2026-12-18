# d1 proofs (round 6)

Assumptions kept everywhere: no design effect (the masking variable has the same law in every arm) and truthful
answers (no liars, no false confessions): respondents follow the channel as designed. Nothing here relaxes either.

Notation. Hidden trait T in {0,1}, prevalence pi = P(T=1). A *channel* is a pair Q = (Q0, Q1) of laws on a finite
output set Y: Q_t is the law of the answer given T = t. r = e^{-eps}. (x)_+ = max(x, 0).

**Definition (one-sided holder privacy).** Q is one-sided (eps, delta)-private if Q1(S) <= e^eps Q0(S) + delta for
every S subset of Y. Equivalently delta_Q(eps) := sum_y (Q1(y) - e^eps Q0(y))_+ <= delta (the max over S is attained at
S = {y : Q1(y) > e^eps Q0(y)}). Non-holders are not protected.

**The extremal channel M_{eps,delta}.** Outputs {a, b, c}:
M0 = (1 - (1-delta) r, (1-delta) r, 0),  M1 = (0, 1-delta, delta).
a reveals a non-holder, c reveals a holder, b has likelihood ratio e^eps. At delta = 0 this is Mangat's (1994) design
with p = e^{-eps} (holders always give the masked answer; non-holders give it with probability r).

## Proposition 1 (frontier; known at delta = 0)
For eps >= 0, delta in [0,1]: Q is one-sided (eps,delta)-private iff Q0 = M0 W and Q1 = M1 W for a Markov kernel W
from {a,b,c} to Y (a garbling of M).

Proof. (if) Q1(S) = (1-delta) W(b,S) + delta W(c,S) and (1-delta) W(b,S) = e^eps (1-delta) r W(b,S) <= e^eps Q0(S);
W(c,S) <= 1. (only if) Let m(y) = min(Q1(y), e^eps Q0(y)); then Q1 = m + e with e = (Q1 - e^eps Q0)_+, sum e = delta_Q <= delta,
sum m = 1 - delta_Q >= 1 - delta. Put kappa = (1-delta)/sum m <= 1 (if sum m = 0 then delta_Q = delta = 1 and W(c,.) = Q1,
W(a,.) = Q0 works). Define W(b,.) = m / sum m, W(c,.) = (Q1 - kappa m)/delta (any law if delta = 0; then kappa m = Q1),
W(a,.) = (Q0 - kappa r m)/(1 - (1-delta) r) (any law if the denominator is 0, which forces Q0 = Q1). Each is >= 0 because
kappa m <= m <= Q1 and kappa r m <= r m <= Q0; each sums to 1 by direct addition; and M1 W = kappa m + (Q1 - kappa m) = Q1,
M0 W = (1-(1-delta) r) W(a,.) + (1-delta) r m/sum m = Q0 - kappa r m + kappa r m = Q0. QED.

Corollary 1. (i) For any number n of i.i.d. respondents, any covariates Z with T | Z arbitrary, any loss and any
estimand that is a function of the law of (Z, T), the M-design is at least as good as any one-sided (eps,delta)-private
design (the analyst can simulate the other design's data from M's data with W: Blackwell sufficiency, made explicit).
(ii) Fisher information about pi (data processing): I_Q(pi) <= I*(pi; eps, delta) where
I*(pi) = delta/pi + (1-delta)(1-r)^2/(pi + (1-pi) r) + (1 - (1-delta) r)/(1-pi).
Expansions: I*(pi) = delta/pi + (1-delta)(e^eps - 2) + 1 + O(pi); at delta = 0, I*(0) = e^eps - 1.

Known: at delta = 0 this is Theorem 2 of Acharya, Bonawitz, Kairouz, Ramage and Sun (2020, context-aware LDP) with
eps_{1,2} = infinity (Mangat's design is optimal for every utility obeying data processing). The delta > 0 version is the
one-sided analogue of the canonical-mechanism characterisation in Kairouz, Oh and Viswanath (2015, composition paper).
The constructive W above is a direct proof.

## Proposition 2 (where known-device lists sit)
List channel L_f (control count X ~ f on {0..J}, known f, Y = X + T): Q0 = f on {0..J+1} (f(J+1) = 0), Q1(y) = f(y-1).
Its likelihood ratio at y is L(y) = f(y-1)/f(y). delta_f(eps) = sum_y (f(y-1) - e^eps f(y))_+.

Claim. For eps > 0, L_f is Blackwell-equivalent to M_{eps, delta_f(eps)} iff on every maximal run {s..t} of consecutive
support points of f, f(y) is proportional to e^{-eps (y-s)} (piecewise truncated geometric with ratio r). Then
delta_f(eps) = sum over runs of f(t_run). In particular a list with interval support is on the frontier at some
(eps, delta < 1) iff f is truncated geometric, and then delta = f(top). Every other f is a strict garbling of the M at its
own (eps, delta_f(eps)) for every eps.

Proof. Two finite binary experiments are Blackwell-equivalent iff each is a garbling of the other. (if) Every y with
positive mass has L(y) in {0, e^eps, inf}: the run bottoms give 0, run interiors e^eps, the point above each run top inf.
Merge outputs by likelihood-ratio class: this is a deterministic garbling L_f -> (3 outputs), and the merged channel is
M_{eps,delta} because the class masses are Q1(inf) = sum f(t_run) = delta, Q1(e^eps) = 1 - delta and
Q0(e^eps) = r Q1(e^eps) (L constant on the class), Q0(0) = 1 - (1-delta) r. Conversely split each M-output into the
points of its class in proportion to Q0 (class 0), Q1 (class inf), Q0 = r Q1 (class e^eps): a garbling M -> L_f.
(only if) Equivalent binary experiments have the same ROC curve (the curve is a Blackwell invariant, Blackwell 1953).
M's ROC is piecewise linear with slopes only in {inf, e^eps, 0}; L_f's ROC has one segment of slope L(y) and positive
length for each class of points with positive mass. So every L(y) lies in {0, e^eps, inf}; inside a run both
f(y-1), f(y) > 0 so L(y) = e^eps, i.e. f(y) = r f(y-1). Strictness: for a garbling Q = M W, I_Q(pi) = sum_y
Q0(y) phi(L_Q(y)) (+ the revealing term), with phi(l) = (l-1)^2/((1-pi) + pi l) strictly convex, and L_Q(y) a
Q0-weighted average of M's likelihood ratios over the outputs merged into y; Jensen's gap is zero only if no y mixes
two classes, which is the equivalence condition. (Checked: 0 of 450 random f equivalent; info ratio median 0.72.)

Known: the geometric shape is already the exposure optimum among lists in this project (LE.priv3.geometric_optimum);
Proposition 2 adds that the known-f geometric list is not just least-exposed but Blackwell-equal to the universal
optimum at its own (eps, delta), so every gap between a list and randomized response at equal one-sided privacy is due to
the shape of f or to f being unknown.

## Theorem 3 (calibration sandwich)
Class (calibrated masking designs). Finite noise set X_ (m >= 2 points) and output set Y; known kernels K0, K1 from X_ to
Y; unknown noise law G in the open simplex on X_, otherwise unrestricted. Each respondent has X ~ G and T ~ Bern(pi),
**X independent of T**. A fraction lam of respondents (treated arm) report Y ~ K_T(. | X); the rest (calibration arm)
report X. (List experiment: X = control count, K0(x) = x, K1(x) = x+1, calibration arm = control group. Mangat's or the
unrelated-question design with an innocuous item of unknown prevalence asked directly to a second sample: X = innocuous
answer.) Write A = (1-pi) K0 + pi K1 (a |Y| x m stochastic matrix), g = A G (treated-arm law), d = (K1 - K0) G = dg/dpi,
(A'a)(x) = E[a(Y) | X = x] in the treated arm, and
I_known(pi) = sum_y d(y)^2/g(y) (Fisher information per respondent when G is known and everyone is treated),
I_unk(pi, lam) = efficient information per respondent for pi in the two-arm model with G unknown.

Claims, for every design in the class, every pi in (0,1) and lam in (0,1):
(i) I_unk(pi, lam) = max_a (a'd)^2 / ( Var_g(a)/lam + Var_G(A'a)/(1-lam) ).
(ii) Var_g(a) = Var_G(A'a) + E_G Var(a(Y) | X) >= Var_G(A'a).
(iii) I_unk(pi, lam) <= lam I_known(pi);  I_unk(pi, 1/2) >= I_known(pi)/4; so
     I_known/4 <= sup_lam I_unk = max_a (a'd)^2/(sd_g(a) + sd_G(A'a))^2 <= I_known.
(iv) Both constants are sharp: 1/4 is approached as pi -> 0 by every design with deterministic K0 and K1 G << K0 G
     (e.g. the OR design below, ratio exactly 1/(1 + sqrt((1-pi) theta/q))^2); 1 is approached as pi -> 0 by every list
     with f(J) > 0.
(v) Corollary: a truncated-geometric list analysed by maximum likelihood (f unknown, independence used) has
     I*(pi; eps, delta)/4 <= sup_lam I_unk(pi) <= I*(pi; eps, delta) at its own eps = -log r, delta = f(J); any list
     has sup_lam I_unk <= I_known <= I*(pi; eps, delta_f(eps)) for every eps.

Proof. (i) Primal. The parameter is (pi, G); scores per respondent are, with R the arm indicator,
s_pi = R d(Y)/g(Y) and, for a direction h with sum h = 0, s_h = R (A h)(Y)/g(Y) + (1-R) h(X)/G(X). (If g(y) = 0 then
K0 G(y) = K1 G(y) = 0, so d(y) = 0 and A(y, x) = 0 for every x since G > 0: such y drop out.) The efficient information
is the squared distance from s_pi to the nuisance tangent space:
I_unk = min_h Q(h),  Q(h) = lam sum_y (d - A h)^2/g + (1-lam) sum_x h^2/G.
Weak duality: for any a and any h with sum h = 0, a'd = a'(d - Ah) + (A'a)'h. Both d - Ah and h sum to 0, so
a may be centred under g in the first term and A'a under G in the second; Cauchy-Schwarz gives
|a'd| <= sd_g(a) ||d - Ah||_g + sd_G(A'a) ||h||_G <= sqrt(Var_g(a)/lam + Var_G(A'a)/(1-lam)) sqrt(Q(h)),
with ||v||_p^2 = sum v^2/p. Strong duality: at the minimiser h*, with rho = d - A h*, the first-order condition is
lam A'(rho/g) = (1-lam) h*/G + c 1 for a Lagrange constant c. Take a* = rho/g. Then sum rho = 0, so
Var_g(a*) = sum rho^2/g; A'a* = ((1-lam)/lam) h*/G + c/lam, so Var_G(A'a*) = ((1-lam)/lam)^2 sum h*^2/G;
a*'d = sum rho^2/g + (A'a*)'h* = sum rho^2/g + ((1-lam)/lam) sum h*^2/G = Q(h*)/lam. The denominator is
Q(h*)/lam^2, so the ratio equals Q(h*). QED (i). The same argument with lam = 1 and no nuisance gives
I_known = max_a (a'd)^2/Var_g(a) = sum d^2/g.
(ii) In the treated arm Y | X ~ (1-pi) K0(.|X) + pi K1(.|X) because X is independent of T; so E[a(Y)|X] = (A'a)(X)
and the law of total variance gives (ii).
(iii) For a fixed a the denominator is >= Var_g(a)/lam, giving the first inequality. At lam = 1/2 the denominator is
2 Var_g(a) + 2 Var_G(A'a) <= 4 Var_g(a) by (ii); take a = d/g (the known-device optimum): I_unk(pi, 1/2) >= I_known/4.
min over lam of V1/lam + V2/(1-lam) is (sqrt V1 + sqrt V2)^2, and sup over lam commutes with max over a.
(iv) OR design: X = W ~ Bern(theta), K0 = identity, K1 sends both points to 1, so Y = W or T, q = theta + pi(1-theta).
The treated and calibration arms are two binomials with pi = (q - theta)/(1 - theta); the delta method gives
n Var = ((1-pi)/(1-theta)) (q/lam + (1-pi) theta/(1-lam)), so sup_lam I_unk = (1-theta)/((1-pi)(sqrt q + sqrt((1-pi)theta))^2),
I_known = (1-theta)/((1-pi) q) (= I*(pi; -log theta, 0): the known-device OR design is Mangat's design), ratio
1/(1 + sqrt((1-pi) theta/q))^2 -> 1/4 as pi -> 0. General deterministic-K0, delta = 0 case: with K0 deterministic,
Var(a(Y) | X) = pi(1-pi)((K1 a)(X) - a(K0 X))^2 when K1 is deterministic too, and <= E[(a(Y) - a(K0 X))^2 | X] <= pi * 4 max_y (a(y) - E_g a)^2 in general;
since K1 G << K0 G every output in the support has g(y) >= (1-pi) c_0 with c_0 = min over the support of K0 G > 0, so
max_y (a - E_g a)^2 <= Var_g(a)/((1-pi) c_0). Hence E_G Var(a(Y)|X) <= C pi Var_g(a) with C = 4/((1-pi) c_0) for EVERY a,
so Var_G(A'a) >= (1 - C pi) Var_g(a) and sup_lam I_unk <= I_known/(1 + sqrt(1 - C pi))^2 -> I_known/4. Upper constant: for a list with f(J) > 0 take a = 1{y = J+1}: a'd = f(J), Var_g(a) = pi f(J)(1 - pi f(J)),
A'a = pi 1{x = J}, Var_G(A'a) = pi^2 f(J)(1 - f(J)), so I_unk(pi, lam) >= lam f(J)/pi (1 + O(pi)), while
I_known = f(J)/pi + O(1). Hence sup_lam I_unk/I_known >= lam - o(1) for every lam < 1.
(v) Proposition 2 gives I_known = I* for the geometric list; combine with (iii) and Proposition 1.

Remark (what independence buys; not part of the theorem). If the control count and the trait may be dependent (joint law
of (X,T) unrestricted), the observable pair (f, g) is locally saturated: u(y) = P(X=y, T=1) = sum_{z<=y}(f(z) - g(z)) is
determined by (f,g), and pi = sum u = E_g Y - E_f X. So the difference in means is the only regular estimator, with
information 1/(Var_g(Y)/lam + Var_f(X)/(1-lam)), bounded as pi -> 0, while I_known >= f(J)/pi -> infinity. So without
independence no constant-factor guarantee holds (grid minimum of DiM/I_known 0.0054). With independence ML recovers at
least a quarter of the known-device information (MC: n Var(ML) 2.77 +- 0.20 vs 1/I_unk 2.61 at pi = 0.2, J = 4).

Steps not finished: (a) the strictness claim in Proposition 2 is argued by Jensen, not written out for the revealing term;
(b) Theorem 3 needs G in the open simplex (interior); at the boundary (some f(x) = 0) the tangent set is a cone and (i)
becomes an inequality (I_unk can only be larger). (c) Finite X_ and Y only.
