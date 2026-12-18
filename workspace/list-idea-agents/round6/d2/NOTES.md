# d2 NOTES (round 6) - counts over random subsets of K sensitive items

## Step 1 (setup)
Angle d2: each respondent reports a count over a randomly assigned subset A of K sensitive items plus J control
items (controls in every arm, no design effect, no liars, no false confessions throughout; held-out question not
touched: no misreporting model anywhere).

Key reformulation (worked out before any computation):
- Let Y = control count (0..J, arbitrary joint law with Z in {0,1}^K), T_A = Y + sum_{k in A} Z_k.
- Joint PGF Phi(t0,t) = E[t0^Y prod t_k^{Z_k}]. Arm A reveals s -> Phi(1 + s*v_A), v_A = e0 + 1_A.
- Centred expansion: Phi(1+w) = sum_{r,B} c_{B,r} w0^r w^B with c_{B,r} = E[C(Y,r) Z_B].
  So E[C(T_A,n)] = sum_{B subset A, |B| <= n <= |B|+J} c_{B,n-|B|}  ("level n").
- Levels decouple: level n data = values on F of the multilinear polynomial
  phi_n(x) = sum_{n-J <= |B| <= n} c_{B,n-|B|} x^B at the points 1_A, A in F.
- mu_B = P(all items in B held) = c_{B,0}, the top-degree coefficient of phi_{|B|}.
- So identification of mu_B <=> the x^B coefficient of a multilinear polynomial with monomial degrees in the
  window [|B|-J, |B|] is determined by its values on F (Boolean-cube interpolation problem).
Conjecture C1: mu_B identified iff there is D disjoint from B with D u A' in F for every A' subset B with
|B \ A'| <= J + |D|  ("a truncated B-cube above D"; D's items act as extra controls).
Sufficiency proved (Mobius/finite-difference functional). Necessity: to check by enumeration, then prove.

## Step 2 (enumeration of C1) - C1 REFUTED as an iff
scripts/enum_c1.py, results/ (see stamps in ideas.json) /enum_c1.json. C1 agrees with exact identification in every family for
b = |B| = K and b = K-1 (K<=4), but fails for small b: e.g. K=3, J=0, B={0}, F={{0,1},{2},{1,2}}:
E[T_01]-E[T_12]+E[T_2] = mu_0 (signed combination of arms, not a subcube). So the general criterion is the
rank condition; the clean iff survives for the top cell B=[K] (indicator polynomial argument).

## Step 3 (minimum designs for the whole joint law of Z) - scripts/min_full_joint.py
Exhaustive K<=4, J=0..K. Minimum number of arms M(K,J):
 K=1: 1,2 | K=2: 2,3,4 | K=3: 3,6,7,8 | K=4: 6,10,14,15,16  (J = 0,1,...,K)
= the sum of the J+1 largest (consecutive middle) binomial coefficients C(K,i): Erdos's bound for families with
no chain of length J+2. Every identifying family contains U_J = {A: |A| >= K-J} (Hamming ball around [K]).
Minimal examples = the top J+1 sets of each chain of a symmetric chain decomposition (checked by eye for K=4).
Proof of the lower bound (see Proof section): "top coefficients identified at every level" forces the
evaluation map to be injective on the whole window space V_n at every level (downward induction on kernels).

## Step 4 (tightness check) - scripts/scd_check.py, results/ (see stamps in ideas.json) /scd_check.json
F_J^GK = top J+1 sets of every Greene-Kleitman symmetric chain = {A: every suffix of A's 0/1 string has
(#non-members - #members) <= J}. For K=1..8, J=0..K-1 (36 cases): |F_J^GK| = M(K,J) and the evaluation map is
injective at every level (full column rank certified mod p = 2^61-1, which implies rational full rank).
So the lower bound M(K,J) is attained for K<=8; general K is a CONJECTURE (no proof yet).

Exploration (not reported; /tmp script): truncating F_J^GK to |A|>=t, window [a,min(K,a+J)] is injective iff
a <= K-t-J or a >= t (K<=6, all J,t,a). Candidate induction hypothesis for a tightness proof (split on the first
coordinate: F^GK(K) = {A: A minus {1} in F^GK(K-1), K-2|A| <= J}). Not finished; tightness stays a conjecture.

## PROOFS (Idea D2-1)
Model M(K,J): Z in {0,1}^K sensitive, J binary controls with total Y in {0..J}; joint law P of (Y,Z) arbitrary.
Design: family F of subsets of [K]; arm A assigned at random, independent of (Y,Z); respondent reports
T_A = Y + sum_{k in A} Z_k (no design effect: Y the same in every arm; no liars, no false confessions).
Data: law of T_A for each A in F. mu_B = P(Z_k=1 for all k in B).

Lemma 1 (reparametrisation). c_{B,r} = E[C(Y,r) Z^B], B subset [K], 0<=r<=J. The functions C(y,r) z^B form a
basis of functions on {0..J}x{0,1}^K (tensor product of the triangular basis C(y,r) and the monomial basis z^B),
so c = M p with M square invertible. Full-support p are interior points of the simplex, so every c' close to
c(p) with c'_{empty,0}=1 is c of a valid law.

Lemma 2 (level decomposition). E[C(T_A,n)] = sum over B subset A with max(0,n-J)<=|B|<=n of c_{B,n-|B|}.
Proof: Vandermonde C(Y+S,n) = sum_r C(Y,r) C(S,n-r); for binary Z, C(S_A,m) = sum_{B subset A,|B|=m} Z^B;
C(Y,r)=0 for r>J. The law of the bounded integer T_A is equivalent to its factorial moments (triangular map).
So the data are exactly the values phi_n(1_A), A in F, n>=0, of phi_n(x) = sum_{n-J<=|B|<=n} c_{B,n-|B|} x^B,
and each c_{B,r} sits in exactly one level n=|B|+r. Write E_n(F) for the evaluation matrix (rows A in F,
columns window-n monomials B, entry 1[B subset A]); V_n = its column space index set.

Theorem 1 (characterisation). A linear functional theta = sum_n <l_n, c^(n)> is identified for every P iff
l_n is in rowspace E_n(F) for every n; if not, at every full-support P the identified set of theta contains an
open interval. Proof: data fix c up to h in (+)_n ker E_n(F) (level 0 is fixed when F is nonempty); by Lemma 1
c+eps*h is feasible for small eps at full-support P; theta is constant on c + ker iff l is orthogonal to ker
iff l is in the rowspace. Every functional of the law of Z is a combination of mu_B = c_{B,0}.

Corollary 2 (the K-way cell; Hamming ball). mu_[K] is identified iff U_J = {A: |A| >= K-J} is a subset of F.
If so, mu_[K] = sum_{A in U_J} (-1)^{K-|A|} E[C(T_A,K)].
(<=) apply lambda = sum_{A in U_J} (-1)^{K-|A|} delta_A to phi_K (window [K-J,K]):
sum_C c_C sum_{A: C subset A, |A|>=K-J} (-1)^{K-|A|} = sum_C c_C (1-1)^{K-|C|} = c_[K], since |C|>=K-J makes the
size restriction automatic. (=>) If A0 in U_J is not in F, psi(x) = prod_{k in A0} x_k prod_{k notin A0}(1-x_k)
has monomials of degrees |A0|..K, inside the window [K-J,K]; it vanishes on every point but 1_{A0}, hence on F,
and its x^[K] coefficient is (-1)^{K-|A0|} != 0. So e_[K] is not orthogonal to ker E_K(F).
In particular J >= K forces the complete factorial (all 2^K arms, the control-only arm included).

Theorem 3 (whole joint law: characterisation and lower bound). The law of Z is identified iff E_n(F) has full
column rank for every n in 1..K; then the whole joint law of (Y,Z) is identified too, and
|F| >= M(K,J) := max_n sum_{i=n-J}^{n} C(K,i) = sum of the J+1 largest binomial coefficients C(K,.).
Proof. Let N_n = ker E_n(F). Identification of all mu_B with |B|=n means every h in N_n has zero degree-n
part, so its monomials have degrees in [n-J, n-1], a subset of the window of level n-1; h still vanishes on F,
so h in N_{n-1}. Repeating, h in N_{n-j} with degrees in [n-J, n-j]; after J+1 steps (or on reaching level 0,
where N_0 = 0 because F is nonempty) the degree range is empty, so h = 0. Levels n > K have no degree-n
monomials, so N_n is inside N_{n-1} directly. Hence every E_n(F) is injective (so all c, i.e. the law of
(Y,Z), are identified) and |F| >= dim V_n = sum_{i=max(0,n-J)}^{min(n,K)} C(K,i) for every n; the maximum over n
is the sum of the J+1 middle binomial coefficients (unimodality). The converse is immediate.
Note M(K,J) is Erdos's 1945 bound for families with no chain of J+2 sets.

Conjecture 4 (tightness). F_J^GK (top J+1 sets of each Greene-Kleitman symmetric chain) has M(K,J) members and
identifies the law of Z. Verified K<=8, all J (36 cases), exact certificate; exhaustive minimality K<=4.
Could not finish a general proof (see exploration note above).

## Step 5 (exact checks) - scripts/verify_exact.py, results/ (see stamps in ideas.json) /verify_exact.json
Lemma 2 holds exactly (rational arithmetic) for 5 random full-support laws (K,J) in {(2,1),(2,3),(3,2),(3,3),(4,2)}.
Corollary 2 estimator sum_{A in U_J} (-1)^{K-|A|} E[C(T_A,K)] equals mu_[K] exactly in all 5.
Necessity: 6 explicit pairs (P,Q) of valid laws (K,J,missing arm) = (2,2,{}),(2,2,{1}),(3,3,{}),(3,3,{2}),
(3,1,{1,2}),(4,4,{}): Q agrees with P on every arm except the missing one, and mu_[K] differs.

## Step 6 (sharp intervals, K=2) - scripts/lp_width.py, results/ (see stamps in ideas.json) /lp_width.json
LP over all joint laws of (Y,Z) matching the arm laws. Truth P(Z1=Z2=1) = .06 (independent base) / .16 (dependent).
Full 2x2 factorial (control, +1, +2, +both): point at every J=1..4. Drop the control-only arm: point at J=1
(U_1 = {+1,+2,+both}), interval for J>=2, e.g. J=3 independent base [0.030, 0.165]. Dropping +1 or +2 or +both:
interval at every J. Exactly as Corollary 2 predicts.

## Step 7 (write-up)
Run stamps: enum_c1 20261218T180914461459Z-1e6f717d; min_full_joint 20261218T181232140220Z-5808bab2;
scd_check 20261218T181449287737Z-da951580; verify_exact 20261218T181804480346Z-6681fdff;
lp_width 20261218T181823146449Z-93c3ba32. ideas.json (D2-1) lints with 0 errors.
Closest known work: Ghorbani-Khosrovshahi-Maysoori-Mohammad-Noori, Inclusion matrices and chains (arXiv 0709.3144)
and Frankl's full-rank sets (likely cover the J=0 tightness case); Erdos 1945 k-Sperner bound (the number M(K,J));
Imai 2011 (K=1 case); quantitative group testing (individual recovery, no dependent nuisance).
Held-out rule: nothing here relaxes the no-design-effect or no-liars assumptions; no misreporting model used.
Not done: general proof of tightness (Conjecture 4); efficiency and privacy leads; real-data illustration (none
needed for an identification result; the fielded multi-item studies were not examined).
