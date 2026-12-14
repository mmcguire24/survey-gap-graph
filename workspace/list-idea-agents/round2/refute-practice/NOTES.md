# Refute-practice (round 2): F5-3 and F2T-A

Code: code/r_bcm.py, code/r_subgroup.py (numpy/scipy only, written from scratch, no shared code with the claim agents
or the engine). Run: python3 -I code/<file>.py. MC numbers carry their own SEs; LP numbers are population plug-ins.

## F5-3 (BCM 2020, Eq. 2 is a fixed-sample variance): HOLDS WITH CAVEATS

Source check (authors' PDF and supplementary materials on alexandercoppock.com, read as data):
- Main text: "Consider a study of N subjects"; Eq. 1 = V(D_i)/(N-1) (direct question, "the sample mean ... by standard
  formulas"); Eq. 2 = [pi*(1-pi*) + 4V(Y0) + 4cov]/(N-1). No sampling model and no estimand are stated.
- Supplement derives Eq. 2 from Gerber and Green (2012) Eq. 3.4, "complete random assignment", with Y(1)=Y(0)+D*.
  GG 3.4 is the exact randomization variance for the N subjects in hand (sample average). So Eq. 2 is the SATE-type
  variance; Eq. 1 is a sampling variance (a fixed sample asked directly has no variance). The mix is confirmed.
- Errata (15 items) do not touch Eqs. 1-2; item 10 restates the RMSE crossing at 5.57 pts (N=1000), which matches Eq. 2.
- Neither paper nor supplement mentions finite-sample vs superpopulation, S_tau^2 or sampling of subjects.
  Not found in a short search as a published critique.

Is the fix right? Yes. Under iid sampling + complete randomization, Var = [2pi(1-pi) + 4V + 4cov]/N
(= Eq. 2 + V(D*)/N, the variance of the sample prevalence). Sanity case V(Y0)=0: the list uses only the treated half,
so its variance must be 2x the direct question's; Eq. 2 says 1.04x. There is no coherent estimand on which 14 is right:
on the sample estimand the direct question has zero variance (ratio infinite); on the population estimand it is 15.

Monte Carlo with a population built to BCM's exact moments (V=0.75, cov=0.025, pi*=0.5, N=2000, 20,000 reps):
fixed sample SE 4.07 (+-0.02; Eq. 2 4.09), fresh samples 4.28 (+-0.02; corrected 4.24).

Caveats:
1. The agent's numbers 15.3 and 30,700 come from its own simulated population (V(Y0) above 0.75). On BCM's inputs
   the ratio is 15.0 and the sample size 30,000 (BCM: 13.97 -> "14", 28,000). Report 15 / 30,000.
2. Size: +7% variance, +3.6% SE in BCM's example. RMSE-indifferent bias shifts 7.89->8.19 (N=500), 5.57->5.79 (N=1000),
   3.94->4.09 (N=2000) points. A rounding-scale change to a rule of thumb, not a reversal. It grows for the
   low-variance designs BCM recommend: ratio understated 1.29x at V=0.15, 1.56x at V=0.10/cov=-0.05 (Glynn-type),
   2x as 4V+4cov -> 0. That is where it matters.
3. Mechanism is textbook (Neyman; Imbens and Rubin ch. 6; GG ch. 3 notes 3.4 is for the subjects in the experiment).
   The contribution is the application, a one-paragraph note/erratum, not a methods paper.

## F2T-A (population eps budget -> subgroup bound at eps/s): HOLDS (math) but largely ALREADY KNOWN in mechanism, and
## the anti-conservativeness headline is a constructed case

- Formula: the agent's precise statement is eps_g = (eps - sum_{h!=g} s_h eps_min_h)/s_g (capped at 1), which already
  handles other cells' minimum needs; "eps/s" is the special case eps_min_h = 0. Independent LP check
  (r_subgroup.py, 40 random 2-3 cell designs with deflation/inflation, 3 eps levels): 594/594 bounds equal, max diff
  4e-16. Sharp: cells are separable LPs joined by one linear budget, feasible sets nested in the cell budget, so all
  slack goes to g. The agent's own 12/12 check is not in any saved script (make_ideas.py only states it).
- Limit: the formula is for an eps-only global budget (no liars or a local liar cap). With the global liar budget the
  agent uses for London/KCG97 (delta relative to pooled prevalence) cells couple through pi_h too; not covered by the
  formula and not checked by anyone.
- Simulation [0.10, 0.18] vs truth 0.30: the DGP puts a ~24% design effect inside the 12% cell, then assumes 2.9% inside
  that cell. Exclusion of the truth is guaranteed by construction. It illustrates, it does not test.
- Straw man? Mostly. Published list methods set no eps at all (Blair-Imai subgroup ML assumes eps=0 in every cell, where
  local = global). A population eps budget exists only in this project's own bounds framework. The risk is real only
  for a user who calibrates eps on pooled data (pooled validation, pooled eps_min) and plugs it into subgroup bounds.
  Real data give no evidence of concentration: London cell biases are noise-consistent (p 0.38; cells n 170-700).
- Prior work: a population-wide misreporting budget with conditional estimands, errors free to concentrate in one group,
  is the Kreider and Pepper (2007) setup (bound on overall accurate-reporting rate v; conditional employment rates);
  the in-group rate up to (1-v)/s is implicit there, not stated. Horowitz-Manski 1995 (WP version) bounds only the
  marginal error rate. Hatz and Randahl 2024 say pooled diagnostics miss within-subgroup violations and recommend
  running them per subgroup, by simulation, without bounds. The 1/s arithmetic for list experiments: not found in a short search.

Verdicts: F5-3 holds with caveats (numbers 15.0/30,000; small for BCM's example, up to 2x for low-variance designs;
mechanism textbook). F2T-A holds as math; practical claim is a calibration warning within our own framework, mechanism
known from Kreider-Pepper-type global error budgets; demote to a remark.
