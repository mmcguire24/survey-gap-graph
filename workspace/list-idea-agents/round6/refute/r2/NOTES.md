# r2 refuter notes (round 6): D3-IC1 and d4-1

## Known-answer tests (work/kat.py, run 20261218T183634622329Z-154361e1)
- Blair-Imai: type_ranges(d, blair_imai()) equals blair_imai_shares(d) on the 17 datasets the model fits (max diff 1.5e-16).
  14 datasets are refuted by the data (infeasible LP), as expected.
- RIS16 is 'no'-coded. The engine counts equal the hand-mirrored raw counts, and DiM(RIS16)+DiM(RIS16_yes)=1.000.
- Li 2019 validate: bounds/validate.py and m15_summary.csv are not in the sandbox, so not run. Neither idea uses them.
- BCM 2020 Table 4: not used by either idea.

## D3-IC1 (misreporting of the sensitive item only; no design effect added anywhere)
Implications tested: if Theorem 1 holds, then (a) no design has D+<=theta and Var below the bound; (b) Binomial(N-1,pi)
has a linear posterior; (c) the real-data D+ values follow from the stored counts.
- Proof checked line by line.
  - L1: Cov(E[T|R],R)=Cov(T,R). Correct.
  - L2 within a block: k in supp(R)\supp(C) has mu=1. Correct.
  - L2 across blocks: the lowest point of a block has mu=0, because d-1 is not in supp(C). Correct under independence.
  - L3: symmetrisation. Correct.
  - Equality: a gap contradicts affine slope theta>0; a bounded interval gives N=1/theta; the ratio recursion gives Binomial(N-1,pi). Correct.
  - Edge cases: theta>=1 (bound <=0; point mass attains it at theta=1), J=1 (D+=1/2), non-integer 1/theta (no equality), pi near 0 or 1 (bound tends to 0). Correct.
- Checks: d3's random test evaluates the bound at theta=D+(q), the strongest case, so it really tests the statement.
  My constrained minimisation (poor optimiser, no counterexample) and exact rational perturbations of the binomial
  (none keep D+<=1/N, consistent with uniqueness) found nothing.
- Corrections:
  1. Equality fixes only the count law. Binomial sums arise from non-exchangeable dependent items too, e.g. two
     items with marginals p+d and p-d and P(both)=p^2.
  2. Corollary 3 (C correlated with T) needs an off-path belief convention. Counterexample in work/d3_check.py;
     it holds if the off-path belief is 0 or every holder deviation is on path. d3's check used full-support random
     joints, so it never met the off-path case.
  3. why_it_matters factor: at equal total n with equal arms it is 4/theta - 2, not 2/theta - 1 (that is per arm).
- Real data (work/d3_check.py): reproduced median D+ 0.498 and ratio 2.42 (1.55-4.94); 21 of 31 at the ceiling.
  No empty control cells; smoothing changes nothing. The bootstrap is wide in small lists. The ratio is >=1 by Corollary 2.
- Equilibrium (work/d3_eq.py): 17 of 18 reproduced with 20 random starts each, one fixed point each. Toy calibration.
- Size: proposition, borderline theorem. The IC condition is Blume-Lai-Lim 2019 with an adjacent lie; the bound is a
  covariance-Lipschitz inequality; the new parts are the equality case and the 1/(J+1) floor. One web search found
  no equilibrium analysis of list experiments (not exhaustive).

## d4-1 (T1 and T2: no liars, no false confessions; T2 relaxes only the intervention moving controls)
- T1 (work/d4_check.py): an independent type-share parametrisation with constrained Fisher information gives
  CR = VarQ1/pi11 + VarQ0/pi01 at 800 random interior points (max relative error 3.6e-9).
  - Covered: A2 as equal means and as equal C-marginals; very unequal arm variances; skewed type distributions; control share x0.05 and x20.
  - Not relied on: equal variances or a specific type distribution.
  - Relied on: A2 and interior points.
  - Sanity: without A2 the bound is 2x larger, so the check can fail.
- Sample factor: reproduced (balanced 3.50, 2.95-3.86; Neyman 3.48, 2.85-3.86). Pure arithmetic (1+s0/s1)^2 < 4.
  This is the textbook interaction-contrast penalty (4 at equal SDs) with zero baseline correlation (Frison-Pocock).
- T2: algebra for lambda*, R* and the threshold re-derived and correct; a dense lambda grid never beats the closed form.
  - Flaw: part (i) "bounded-bias linear estimators are exactly tau_lambda" is false in the bounded parameter space.
    All linear estimators have bounded bias there, and shrinkage beats the closed form by 0.22% at b=0 (negligible).
    The claim is right for unrestricted (mu0, p). The 21-of-21 brute force did not test (i).
  - "The usual design is the crossed interaction" rests on 2 practice sources.
- Monte Carlo agrees with the closed-form SD and power. Not re-simulated (usage).
- Size: proposition. T1 is essentially known (zero-correlation baseline / factorised likelihood with a known nuisance);
  T2 is a direct application of bias-aware minimax (Donoho, Armstrong-Kolesar) plus Neyman allocation.

## Held-out rule
No model or computation here combines a design effect with misreporting.
