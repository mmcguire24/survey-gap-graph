# ADEMP plan (written before simulating)

- Idea id: A2-2 (confidence bounds for breakdown design effects and robust prevalence bounds, NoLiars imposed).
  Stamp: see results/ (sim_breakdown.py).
- **Aims**: at the real lists' sample sizes, how often do the plug-in breakdown value b(c) and plug-in robust
  bounds [L, U](eps) overstate robustness (b-hat > b; [L-hat, U-hat] missing part of the identified set), how
  often is the plug-in set empty, and does band widening hold 95% while the usual repairs (bootstrap percentile,
  Imbens-Manski with bootstrap SEs) do not? Counts against the idea: widen below 0.95 - 2 MCSE in any DGM, or
  the usual repairs at or above 0.95 everywhere (then widening only costs width).
- **Data-generating mechanisms**: the A2-1 populations (N, F2, F5 for each of the 31 datasets), each list's own
  (n0, n1); widen and plugin also at 4x n. N builds in NoDesignEffect, NoLiars, NoFalseConfessions; F2/F5 build
  in NoLiars, NoFalseConfessions and violate NoDesignEffect. Every DGM imposes NoLiars, so these simulations say
  nothing about liars (the analysis assumes NoLiars; the held-out joint relaxation is not touched).
- **Estimands** (exact, reduced-form LP checked against the engine): b(0.10) = smallest design-effect share
  (respondents) at which some model has pi <= 0.10 (inf if none); L, U at eps = eps_min + 0.02 (share of
  respondents); the true prevalence pi.
- **Methods**: plugin; boot_pct (B = 60; 5% quantile for b, 2.5/97.5% for L/U); IM (Imbens-Manski: L-hat -
  1.645 se_boot, U-hat + 1.645 se_boot; b-hat - 1.645 se_boot); widen (simultaneous max-t over (l, u, DiM),
  one-sided for b, joint for [L, U]). Hypotheses: H1 P(b-hat > b) >= 0.4; H2 plug-in set covers [L, U] in
  under half the samples; H3 widen >= 0.95 everywhere; H4 boot/IM below 0.95 - 2 MCSE in some DGM;
  H5 plug-in set empty in more than 5% of samples at eps = eps_min + 0.02 on some DGM.
- **Performance**: coverage with MCSE; mean LCB/UCB; width ratio to plug-in; empty-set rate. R = 300 (MCSE
  0.013 at 0.95) because each bootstrap rep needs 3 LPs x B; widen/plugin at 4x n use R = 300 too.
- **Real data**: the 31 datasets; claims pi > 0.10 and pi > 0.05 where the plug-in L(eps_min-hat) exceeds c;
  plug-in b-hat vs widen LCB; plug-in bounds vs widen CI at eps = 0.02 and 0.05.
