# Refuter r1, round 6: d1-1, d1-2, D2-1

## Known-answer tests (work/kat.py, stamp 20261218T183641444392Z-9b909ede)
- Blair-Imai: type_ranges(d, blair_imai()) = blair_imai_shares(d) on 17 feasible datasets (max diff 1.5e-16); 14 refuted
  datasets each have a negative closed-form share. Pass.
- Coding: RIS16 (no-coded) + RIS16_yes difference in means in engine coordinates sum to 1.0. Pass.
- Li 2019 check not run: bounds/validate.py and m15_summary.csv are not in round6/sandbox. BCM Table 4 not used by any target.
Superseded runs: 2f76c0f7 (kat first draft), f9e1487f (d1_check with a bug in my gapped-f generator: the second run
was not geometric; fixed), 949af773 (d2_check first run; same numbers, json print error).

## d1-1 (Props 1-2)
Steps checked by hand: Prop 1 "only if" construction (nonnegativity: kappa m <= m <= Q1 and r m <= Q0; rows sum to 1;
M W = Q), edge cases eps=0 (forces Q0=Q1 when delta=0), delta=0, delta=1, sum m=0. Fisher information I* re-derived
output by output. Prop 2: likelihood-ratio classes; converse via the ROC invariant; strictness: (u,v) ->
(v-u)^2/((1-pi)u+pi v) is 1-homogeneous with strictly convex phi whose recession slope is 1/pi, so merging an
infinite-ratio output is also strict (closes their unfinished step (a)).
Implications tested: if Prop 1, then the constructive W is a valid kernel and M W = Q exactly (3000/3000, fractions);
if Prop 2, geometric and gapped piecewise-geometric lists have info exactly I* (300/300, 245/245) and others strictly
less (299/299). Boundary: J=0 is geometric with delta=1, so proof.md's "(eps, delta<1) iff geometric" needs J>=1.
Size: known (Prop 1; Acharya et al. 2020, one-sided analogue of KOV / f-DP) + short corollary (Prop 2) -> proposition.

## d1-2 (Theorem 3)
Steps checked: projection formula (nuisance tangent with sum h = 0), weak/strong duality (first-order condition gives
a* = rho/g, ratio = Q(h*)), law of total variance needs X independent of T (stated), (iii) both bounds, (iv) the
deterministic-K0 argument (|a(y)-a(y')| <= 2 max|a - E a|, min g >= (1-pi)c0), the f(J)>0 argument (the open simplex
already forces f(J)>0). Everything holds. Boundary G (empty cells) is outside the class, as they say.
Tests: independent primal solver (work/d1_check.py), 4000 random designs incl. deterministic K0 and pi to 1e-5: min
ratio at lam=1/2 0.2500000004, never above lam. Lists J=1..9, r up to 1.5, pi up to 1-1e-6: min 0.250002. OR closed form
exact in sympy. Their check_sandwich.py re-run in a copy reproduces every number (stamp ba083467).
Headline issues: H3 compares ML (uses independence) with DiM (does not), so the comparator is not at equal slack; my
exact n Var(DiM) 4.99 agrees with their MC 4.60 +- 0.33. H4 is a ratio to I_known, so its comparator is not 'none'.
Size: Cauchy-Schwarz + law of total variance after a standard projection; the OR case is Moors 1971 -> proposition.
The independence of control count and trait is a strong modelling assumption (needed for every constant here).

## D2-1
Steps checked: Lemma 1 (tensor basis), Lemma 2 (Vandermonde; C(Y,r)=0 for r>J), Theorem 1 (kernel/row space; level 0
injective when F is nonempty), Corollary 2 both directions (Mobius sum (1-1)^{K-|C|}; witness psi has degrees |A0|..K
inside [K-J,K]), Theorem 3 kernel descent (valid; levels n>K handled), the bound as a dimension count.
Break attempts: (a) exhaustive families: rank criterion = Hamming-ball rule 1344/1344 (K<=3, exact) and
327675/327675 (K=4). (b) Boundary laws: the necessity is generic, not pointwise. K=2, J=2 without the control-only
arm: Y=0 a.s. -> P(both) point identified 0.06; no joint holders -> [0,0]; full support -> [0.045, 0.13]. So the
headline 'identified iff' must say 'for every law'. (c) "a functional ... iff row space" holds for linear functionals
only. (d) Conjecture 4 extended to K=9, 10 with an independent chain build and mod-p ranks: holds; it is stated
checkably (explicit family, explicit rank condition). (e) LP headline reproduced from a copy and independently.
Erdos bound: only the number is Erdos's; the proof is a rank count, which is correct.
Size: proposition (standard identification criterion, Mobius inversion, dimension count) + an open conjecture.
Held-out rule: nothing here relaxes design effect or truthful answering; none of my checks do either.
