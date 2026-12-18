# Re-run A (round 6): claims C1-C6

Rule kept: no model here relaxes design effect or truthfulness (no liars, no false confessions); nothing touches the held-out question.
Own code only; claim scripts and round6/refute/ not opened before my numbers were in.

## C1 (D2-1 H1 boundary) - confirmed
scripts/c1_lp.py -> c1_out.json. LP over all laws of (Y,Z1,Z2) on {0,1,2}x{0,1}^2 matching the count laws of arms {1},{2},{1,2}.
Endpoints certified exactly (rationalized primal feasible + dual feasible, equal objective).
- Y=0 a.s., Z1~B(.3), Z2~B(.2) independent: [3/50, 3/50] (point). Reason: T_1<=1 forces Y<=1 and Y=1 => Z=0, so T_{12}=2 only at Y=0, Z=(1,1).
- Y~Bin(2,.5) independent, same Z: [9/200, 13/100] = [0.045, 0.13].
- Y=0, no joint holders (I used P(1,0)=.3, P(0,1)=.2; marginals not stated): [0, 0].

## C2 (D2-1 H2 tightness) - confirmed up to K=10
scripts/c2_scd.py -> c2_out_K10.json. SCD built by bracket matching (member = ')', non-member = '('), checked to be a partition
of 2^[K] into nested chains of consecutive sizes i..K-i. F = top J+1 sets of every chain. For K=1..10, J=0..K-1 (55 cases):
|F| = M(K,J) (sum of J+1 largest binomials) and E_n(F) has full column rank mod p=2^31-1 at every n=1..K (so full rank over Q).
Extended: K=11 and K=12 (all J=0..K-1) also hold (c2_out.json, 78 cases in total).

## C3 (D2-1 Cor 2, rank criterion vs Hamming ball) - confirmed, exact
scripts/c3_rank.py -> c3_out_rank.json (criterion a, all K<=4) and c3_out_direct.json (both criteria, all K<=4).
(a) e_[K] in rowspace E_K(F), window [max(0,K-J),K]; (b) direct: target functional in rowspace of the linear map law -> arm count
laws (no use of Lemma 2). Exact integer ranks (flint fmpz_mat). Agreement with U_J subset F: K<=3, J=0..K+1: 1344/1344 (both);
K=4, J=0..4: 327675/327675 (both). Same counts as claimed; my K=4 ranks are exact, not float.

## C4 (d1-2 Thm 3 random designs) - confirmed
scripts/c4c5_info.py -> c4c5_out.json. I_unk = Schur complement of the two-arm Fisher matrix in (pi, G_1..G_{m-1}) at 50 digits
(independent of the duality formula). 4000 random designs (dense, deterministic, list incl. geometric, OR), pi log-uniform in
[1e-7, .99], lam uniform (.02,.98); 3967 informative. min I_unk(.5)/I_known = 0.250000000680 (deterministic design, pi 1.4e-7);
max I_unk(lam)/(lam I_known) = 1.0 to 15 digits (deterministic design). None below 1/4, none above 1. The min's exact digits depend on
the random draw; afterwards I looked at the refuter's generator (fixed sweeps incl. pi=1e-6 and pi near 1, plus random designs),
which explains the different 10th digit. Substance (lower constant 1/4 approached, never crossed; upper 1 attained) confirmed.

## C5 (d1-2 H3 numbers) - confirmed, exact
J=4, f = (16,8,4,2,1)/31, pi=1/5, lam=1/2: n Var(DiM) = Var_g(Y)/lam + Var_f(X)/(1-lam) = 119888/24025 = 4.99014;
I_unk = 472225/1232312, 1/I_unk = 2.60959; I_known = 75/62. (E_g Y - E_f X = 1/5 checked.)

## C6 (d1-1 Prop 2 at J=0) - confirmed
f = point mass at 0, J=0: Q0 = (1,0), Q1 = (0,1); delta_f(eps) = 1 for every eps (symbolic; also max over answer sets).
So the delta<1 clause indeed needs J>=1 (a J=0 list reveals every holder).
