# ADEMP plans (written before any simulation; c4, round 5, 2026-12-13)

All DGMs keep no liars and no false confessions (truthful sensitive answer on a treated list) and no within-list
design effect for a list answered without prior exposure. Only cross-list spillover is relaxed. No misreporting
model is ever combined with spillover.

## c4-1 Factorial joint prevalence under one-directional spillover
- Aims: does the 2x2 interaction contrast of the product Y_A*Y_B estimate the joint prevalence p_AB without bias when
  list A is answered first and A's treatment shifts B's control count additively (not depending on B's arm)? Does the
  interaction contrast of Y_B have nominal size when spillover is additive and power when it interacts with B's arm?
  Does the covariance-form estimator (centre Y_A at its treated-arm mean) remove the bias of interaction spillover that
  is mean-independent of Y_A? Against the idea: bias or under-coverage under D1; size far from 5% under D0/D1.
- DGMs (n = 1000 and 2000; J_A = 4, J_B = 3; p_A = 0.10, p_B = 0.12, p_AB = 0.06; control items independent Bernoulli,
  c_B correlated with s_A through a shared latent):
  D0 null: no spillover.
  D1 additive: c_B(1,z_B) = max(c_B - 1, 0) for holders of A and for 30% of non-holders (trait-correlated), any z_B.
  D2 interaction correlated with Y_A: Delta = -1 for respondents with z_A = z_B = 1 whose A count is >= 3 (share eps).
  D3 interaction mean-independent of Y_A: Delta = -1 for a random 8% (independent of everything).
  D4 two-directional additive (lists on one screen): A's controls shifted by B's treatment as well (product bias E[dA dB]).
  Builds in: no liars, no false confessions, no within-list design effect when unexposed; D0 also builds in no spillover.
- Estimands: p_AB = 0.06 exactly (population), E[Delta], main spillover m; bias formulas E[(c_A+s_A)Delta] computed exactly
  by enumeration on the population.
- Methods: (M1) standard interaction contrast of Y_A*Y_B (r3 estimator); (M2) covariance-form estimator
  IC[(Y_A - mean_{z_A=1}Y_A) Y_B]; (M3) interaction t-test of Y_B (test of E[Delta]=0); (M4) main-spillover t-test.
  Wald CIs with cell-wise (delta-method) variances. Hypotheses listed now: H1 M1 unbiased under D1; H2 M1 biased under
  D2 by E[Y_A Delta]; H3 M2 unbiased under D3; H4 M3 size 5% under D0,D1; H5 M3 power under D2,D3; H6 M1 biased under D4
  by E[dA dB]. Identification side: LP sharp bounds on p_AB under budgets (general vs interaction-only vs additive),
  sign breakdown eps*.
- Performance: bias, empirical SE, 95% coverage, rejection rate; 4000 reps per DGM (MC SE of coverage ~0.0035).
- Real data: ACCG main and replication waves (respondent files, not listdata), all 10 list pairs, chosen before looking.

## c4-2 Assignment correlation and order under one-directional spillover
- Aims: verify DiM_k = p_k + sum_{j before k} rho_jk * mean(sigma_jk) (assignment correlation rho), so independent draws
  give unbiased DiM and one shared draw gives bias; check that the AMJ order contrasts have nominal size when spillover is
  zero and power at plausible spillover; compare the first-position estimator (one draw + order randomization) with the
  independent-draw DiM at equal n. Against the idea: bias under independent draws, or size distortion.
- DGMs: K = 4 lists, J = 4, prevalences (0.05, 0.10, 0.20, 0) like AMJ, n = 3000; assignment: one draw (AMJ pattern),
  independent draws, partially correlated (rho = 0.5); order: AMJ block order (1234 / 3412). Spillover: none (null);
  additive one-directional sigma_jk = -0.05..+0.10 heterogeneous. Builds in: no liars, no false confessions, no within-list
  design effect; spillover additive and one-directional.
- Estimands: p_k exactly; spillover contrasts exactly.
- Methods: pooled DiM; first-position DiM; order-contrast tests; hypotheses listed now: H1 bias formula; H2 independent
  draws unbiased; H3 order-contrast size and power; H4 variance ratio first-position vs independent-draw DiM ~ K/blocks.
- Performance: bias, RMSE, coverage, rejection; 4000 reps.
- Real data: AMJ wave 2 (respondent file, unweighted primary, weighted secondary), all 8 list-by-order DiMs and 4 contrasts,
  chosen before looking; ACCG direct-block order effect on control-arm counts (10 lists x waves).
