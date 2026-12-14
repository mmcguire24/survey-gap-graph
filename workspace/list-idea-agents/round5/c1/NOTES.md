# c1 NOTES (round 5, angle: formal tests with proper inference, one assumption at a time)

Read: BRIEF.md, pipeline/briefs/idea_agent.md, headline_schema.json, templates/ademp_plan.md,
seed/mechanisms_map.json (round5_angles.c1), seed/known_results.json, seed/earlier_ideas.json, seed/data/DATA.md,
seed/records/le-W2954474928, le-W3156234285, le-W7124448000 (the records that mention Aronow et al.),
seed/profile.json (assumption and diagnostic ids). Web: Aronow, Coppock, Crawford and Green 2015 (arXiv 1312.1268,
ar5iv text) and its online appendix (alexandercoppock.com/aronow_etal_2015_appendix.pdf) for the published placebo
tests (Appendix C tables).

Environment: scipy is NOT installed in this container (numpy 2.5.3, pandas 3.0.5 only). All tests below are
written with numpy and math only (hypergeometric tails via lgamma; permutation tests). The LP engine
(listlp.py) needs scipy, so it was not used; nothing below needs an LP (all identified quantities are in closed form).

## Log, in order

1. 2026-12-13. Reproduction first. Aronow et al. 2015 Appendix C, Placebo Test I (difference in means among direct
   'yes' respondents, null 1, two-sided normal p): Study A (directs first) nuclear 0.938 (0.104) p 0.549 n 327;
   transport 0.949 (0.089) 0.566 281; Spanish 0.816 (0.311) 0.554 31; Muslim 1.048 (0.297) 0.872 42; CNN 0.711
   (0.133) 0.029 206. Study B (lists first) 0.739 (0.110) 0.018 299; 0.795 (0.097) 0.034 263; 0.301 (0.262) 0.008 50;
   1.005 (0.297) 0.987 52; 0.759 (0.141) 0.087 231. A quick exploratory run reproduces all ten to 3 decimals on
   `accg15_replication.csv` (directsfirst==1 is Study A, ==0 is Study B); one cell differs in the third decimal
   (transport, lists first: 0.797, n 264 vs published 0.795, n 263; one respondent's missing-value handling).
   So the appendix's "Study A/B" are the two order arms of the wave our seed calls `replication`. The stamped
   reproduction is scripts/reproduce_aronow.py.

## ADEMP plan, idea c1-ADM (written before any simulation)

- Aims: does a test that uses the full testable content of the list + direct-question model (no design effect,
  no liars/no false confessions on the list, no false admission on the direct question, direct answer unaffected
  by list arm) have valid size, and where does it gain power over (i) Aronow et al.'s Placebo Test I (mean,
  two-sided z) and its distributional variant (shift-equality permutation test in the admitter stratum),
  (ii) the same exact one-sided inequality test applied to the pooled sample, ignoring the direct answer?
  Against the idea: if the full-content test is oversized, or if it never beats both comparators.
- DGMs (all build in: no liars, no false confessions on the list, no false admission on the direct question,
  randomization of the list arm, direct answer asked before the list so it is pre-treatment). J = 4.
  Types: D=1 admitters (all holders); D=0 deniers = withholders (X=1) and non-holders (X=0).
  W | type ~ Binomial(4, p_type), p = 0.55 admitters, 0.45 withholders, 0.35 non-holders.
  Grid: n in {500, 1000}; P(D=1) in {0.10, 0.50}; P(X=1 | D=0) = 0.20.
  - N0 (null): no design effect.
  - A-defl-D0: deflation among deniers: a share delta of D=0 respondents with W>=1 report W-1 on the control
    items when treated. delta in {0.05, 0.10, 0.20}.
  - A-infl: inflation: share delta of all respondents with W<J report W+1 when treated. delta in {0.05,0.10,0.20}.
  - A-spread-D1: mean-preserving spread among admitters: share delta of admitters move (half +1 if W<J,
    half -1 if W>0) when treated. delta in {0.1, 0.2, 0.4}.
  - A-defl-all: deflation by one for a share delta of everyone with W>=1. delta in {0.05,0.10,0.20}.
  Each alternative violates only no design effect (the assumption under test).
- Estimands: rejection probability of H0 (no design effect, with the other three held). Population truth: H0
  true in N0, false in all others. Population quantity also reported: the minimum share of admitters whose
  control answer moved, TV(law(V-1 | T=1,D=1), law(V | T=0,D=1)), computed exactly from the DGP.
- Methods (all at alpha = 0.05):
  M1 Aronow Test I (mean among admitters, two-sided normal), reproduced above.
  M2 shift-equality permutation test among admitters (chi-square-type statistic on the shifted treated counts vs
     control counts; 999 permutations; exact). Aronow et al. name this variant in words ("any valid test of
     distributional equality"), so it is a published comparator, not ours.
  M3 pooled inequality test: the 2J Blair-Imai inequalities F1(v) <= F0(v), F0(v) <= F1(v+1) on the pooled
     sample, each by a one-sided Fisher exact test, Bonferroni over the 2J.
  M4 full-content test (new): M2 at alpha/2 in the admitter stratum and the 2J inequalities within the denier
     stratum (one-sided Fisher exact, Bonferroni over 2J) at alpha/2. When the direct question follows the list,
     a third component (Fisher exact test of D independent of T) is added and the split is alpha/3.
  M5 (variant, listed now) denier-stratum inequalities alone.
- Performance: rejection rate with Monte Carlo SE sqrt(p(1-p)/R); R = 1000 per cell for the alternatives,
  R = 2000 for the null cells (MC SE of a 0.05 rate about 0.005).
- Real data (chosen before looking at results): ACCG both waves, both order arms, all five lists = 20 tests;
  directs-first arms use M4 with two components, lists-first arms add the D-independence component. Report raw p,
  Holm over 20, and over the 10 tests per wave. AMJ has no direct question, so it is out of scope for this idea.

## ADEMP plan, idea c1-SPILL (written before any simulation)

- Aims: in a design where several lists have independent arm draws (ACCG: five), the no-cross-list-spillover
  assumption is a sharp null at the respondent level, so it has an exact randomization test. Question: can any
  valid test detect the size of spillover that matters, i.e. the spillover that biases the closed-form joint
  prevalence of two traits (the factorial identification, LE.r3.factorial_joint_identified) by an amount as large as
  the joint prevalence itself? Against the idea: if the most powerful test has good power at that size.
- DGM: two lists j, k, J = 4 each, independent 50/50 draws; no design effect within a list, no liars, no false
  confessions (held). Spillover: when T_k = 1, a share s of respondents with W_j < J report W_j + 1 on list j's
  control items (a cross-list design effect on control items; the sensitive answer is untouched). s in
  {0, 0.01, 0.02, 0.05, 0.10}. Null: s = 0. n = 1000 (ACCG wave size).
- Estimands: (a) bias of the double-difference joint-prevalence estimator, closed form; (b) an upper bound on the
  power of ANY level-0.05 test of s = 0 against the simple alternative s (Le Cam / Neyman-Pearson bound via the
  exact likelihood ratio of the observed data law, computed exactly by enumeration of the per-respondent law and
  the Hellinger affinity of the n-fold product); (c) power of the exact randomization test actually used.
- Methods: exact Fisher randomization test of the sharp null "Y_j does not depend on T_{-j}" with a max-statistic
  over all ordered pairs (FWER exact); per-pair difference-in-means statistic within each arm of T_j; the
  Neyman-Pearson oracle for the power ceiling.
- Performance: rejection rates (R = 1000) with MC SE; the bound is exact.
- Real data: ACCG both waves, all 20 ordered pairs (j, k), 40 tests, max-statistic FWER. AMJ excluded (one draw
  sets all four arms, so cross-list arm contrasts are confounded with own-arm contrasts).

## c1-ADM runs (after the plan above)
- reproduce_aronow.py, stamp 20261213T213234286080Z-de95d4e5: Placebo Test I 10/10 within 0.0025 of the appendix on
  the `replication` file (transport/lists-first 0.797 vs 0.795, n 264 vs 263); Test II 8/10 exact, 2 lists-first
  cells differ in the 3rd decimal (n 507 vs 506: one respondent with a missing value kept by us). 0/10 on `main`.
- sim_adm.py: stamp 20261213T213304490219Z-2ac28177 (first run, M1-M5) superseded by 20261213T213647491738Z-429d042d
  (same seed, adds variant M6 = Bonferroni of M1 and M2, marked "added after first run"; M1-M5 numbers identical).
  Permutations B = 999 (plan said 999).
- Size: all methods at or below 0.05 within MC error (M1 0.048-0.057, M2 0.045-0.051); the exact Bonferroni
  inequality tests are very conservative (M3 0.000-0.002, M5 0.000-0.001), M4 0.019-0.025.
- Power: the denier-stratum inequalities (the piece of the sharp content that Aronow et al.'s two tests do not use)
  add almost nothing: M5 <= 0.19 in every cell, and at n=1000, P(D)=0.5, deflation of 20% of deniers M5 0.081 vs
  pooled M3 0.006 (stratification helps, as expected, but from a tiny base). Dropped as a headline.
  Directional design effects on everyone: Aronow's mean test M1 is the most powerful (0.536 vs M2 0.41, M3 0.197 at
  inflation delta 0.2). Mean-preserving spread among admitters: M1 has power = size (0.058), M2 0.444.
- real_adm.py: stamp 20261213T213535615056Z-13decb1c superseded by 20261213T213653436104Z-e8f3bcca (adds M6; a
  failed run 20261213T213647477412Z-7b7a58e0 crashed on a column name). Same seed, same p-values for M1-M5.
  Main wave, directs-first, list 1 (nuclear power): M2 p = 0.0012 (B = 9999), Holm over 20 = 0.024; M1 p = 0.568
  (beta = 1.054). Treated admitters' counts minus one: {1:7, 2:42, 3:40, 4:80} vs control admitters {1:2, 2:35, 3:69,
  4:53}: mass leaves the middle for both tails, mean unchanged. Not replicated in the other wave (p = 0.17).
  M1: 6 of 20 nominal, 0 after Holm-20. Aronow et al.'s appendix reports 4 of 10 nominal (their wave); none survives
  Holm over their 10 (smallest p 0.008 x 10 = 0.08).

## Side lemma and a tension with a stored result (field_direction.py, stamp 20261213T213631727892Z-77562b02)
Holding no liars AND no false confessions (design effect relaxed alone), the two Blair-Imai inequality families are
directional: F1(v) > F0(v) implies P(W(1) <= v) > P(W(0) <= v) (some control counts moved down), and
F0(v) > F1(v+1) implies P(W(1) > v) > P(W(0) > v) (some moved up), because W(1) <= W(1)+X <= W(1)+1. So a single
list CAN reveal upward movement (of holders: a non-holder moving up by one mimics a holder, a holder moving down by
one mimics a non-holder). My simulated inflation DGP gives a population violation of the up family (0.028 at v=3).
This contradicts the plain wording of LE.exp2.single_list_detects_deflation_only ("never that it pushed them up").
I cannot see that result's model; it may be stated in engine (mirrored) coordinates or under other assumptions.
Field count (31 datasets, raw coordinates, exact Fisher per v, Bonferroni over J, Holm over 62): 0 down, 0 up after
Holm; nominal: 0 down, 1 up (RIS16, a NO-coded list, p 0.008, Holm 0.50). Not made an idea; left for the graph.

## Stopped line (held-out question)
In the admitter stratum, if no liars and no false direct admission hold, a treated admitter must report >= 1 whatever
the design effect. Reading treated admitters at 0 as a lower bound on liars "robust to any design effect" would be a
misreport rate with the design effect relaxed: the held-out question. Stopped there; the count of treated admitters
at 0 is recorded in real_adm.json only as part of the joint null, with no reading.
Also stopped: reading the same admitter-stratum test once as a design-effect test and once as a liars test in one
model. Each reading below holds the other assumption.

## ADEMP plan for c1-SPILL, REVISED before its simulation (2026-12-13)
Closed form first (written before simulating): with Y_j(t_j,t_k) = W_j + t_j Z_j + t_k A_j + t_j t_k B_j (and the
mirror for list k; no design effect and no liars within a list when the other list is not shown), the factorial
double-difference estimator of P(Z_j=1, Z_k=1), DD = sum over cells of +-E[Y_j Y_k], has expectation
E[Z_j Z_k] + E[A_j A_k] + E[(W_j + Z_j + A_j) B_k] + E[B_j (W_k + Z_k + A_k)] + E[B_j B_k].
So spillover that is one-directional and additive (A_k = 0, B = 0) leaves DD unbiased however large; the bias comes
from spillover that depends on the receiving list's own arm (B, weighted by the other list's whole count, about
E[W]+prevalence ~ 2) or from two-way additive spillover on the same respondent (E[A_j A_k]). The ordinary spillover
check (does T_k move Y_j?) is aimed at A, the harmless part.
Revised aims: size and power of two exact within-stratum permutation tests of the sharp null "no spillover into list
j": T_add (effect of T_k on Y_j among list-j controls) and T_int (difference of T_k effects between list-j arms),
against three spillover DGPs, next to the exact bias of DD. Against the idea: T_int has no power at a spillover that
already biases DD by as much as a typical joint prevalence.
DGMs (build in: randomization of both lists, independent draws; no DE and no liars within a list absent cross
exposure). n = 1000, J = 4 both, W ~ Bin(4, 0.45) independent of Z; P(Z_j) = P(Z_k) = 0.2, P(both) = 0.04.
  S0 null; S-add: when T_k=1, share s of respondents with W_j<J add 1 to list j (any T_j); S-int: same but only
  when T_j = T_k = 1; S-bi: when the other list is shown, share s add 1 on both lists (the same respondents).
  s in {0.02, 0.05, 0.10, 0.20}.
Estimands: exact E[DD] - E[Z_j Z_k] from the closed form; rejection rates.
Methods: T_add, T_int, and T_pool (T_k effect on Y_j pooled over T_j arms, the usual check); B = 499 permutations of
T_k within T_j strata; R = 1000 per cell (2000 under S0).
Real data: ACCG both waves; for each receiving list j, permute the other four arm columns jointly within T_j strata,
statistic = max over k of |standardized contrast|; Holm over 10 (5 lists x 2 waves) per statistic.

## Resumed run, 2026-12-14 (scipy now installed; existing code kept numpy-only, no rerun of earlier stamps)

### c1-SPILL results (sim_spill.py stamp 20261213T213911883932Z-8c611d7f; real_spill.py 20261213T214433089912Z-62149508)
- Size: add 0.0525, int 0.050, pool 0.0465 (R = 2000). One-way additive spillover: DD unbiased (sim bias within MC error),
  usual pooled check power 0.814 at s = 0.2. Interaction spillover s = 0.2: DD bias 0.384 (= 1.0 DD SE, 9.6x the joint
  prevalence 0.04), T_int power 0.312. Two-way additive: T_int has power = size; T_pool 0.804 at s = 0.2.
- Simulated DD bias under the null was 0.0188 (MC SE 0.0084, 2.2 SE): chance across 13 cells; exact enumeration gives 0.
- ACCG: 0 of 10 receivers after Holm for each statistic; T_int nominal in 2 of 10.
- The planned Le Cam power ceiling was dropped before running it (the closed form gave a sharper and simpler comparison:
  test noncentrality vs DD's own precision).
- Added after the simulation: spill_theory.py (stamp 20261214T022702357373Z-42b16a89). Exact enumeration of the simulated
  DGPs: closed-form bias matches to 4e-5; normal-theory power matches simulated power within 0.028 (39 comparisons).
  Detectability ratio rho = SE(DD)/(E[Y_k|T_k=1] SE(int)); lemma rho >= E[W_k]/E[W_k+Z_k] under within-cell independence.
  ACCG 40 ordered pairs: rho 1.03-2.53 (median 1.45), never below the plug-in bound; worst case (spillover on high Y_k)
  0.53-0.98; for two-way additive spillover SE(DD)/SE(pool) 4.2-8.8.
- Real-data ratio column in real_spill.json used sd over the whole sample (between-cell variance included); superseded by
  spill_theory.py's cell-wise version, which is what ideas.json reports.

### c1-DIR (direction.py, stamp 20261214T022759284195Z-30060e43; field tests from field_direction.py 20261213T213631727892Z-77562b02)
- Exact identities for the two inequality families (numerical check error 3e-16 on 2000 random latent laws); exact J = 2
  example with an up-family violation of 0.10; recoding X -> 1-X exchanges the families (grid table is exactly symmetric
  under pi <-> 1-pi, p <-> 1-p).
- Field plug-in (31 of 31 datasets, raw coordinates): minimal uniform one-step share to violate: median 0.632 up vs 0.091
  down; up harder in 23 of 31; of the 8 where up is easier, 7 have counted-item share > 0.5 (mostly NO-coded lists).
- So LE.exp2.single_list_detects_deflation_only is false as worded but approximately right for low-prevalence YES-coded
  lists. I cannot see its model; flagged for the graph.
- The earlier stamp 20261213T213628703161Z-77562b02 holds only a manifest (a run that failed before saving); ignore it.

### c1-ADM: no new runs. Corrected one figure: denier-part maximum power is 0.186 (not 0.19/0.185).

### Held-out question (unchanged)
DIR holds no liars and no false confessions throughout. I did not discuss whether its J = 2 conclusion would survive
misreporting: that would read one check about both assumptions. SPILL holds no liars and no false confessions within each
list. ADM reads the admitter test only as a design-effect test.

### Closest known work seen
Aronow, Coppock, Crawford and Green 2015 (and appendix); Blair and Imai 2012 (inequality families, test cannot detect all
design effects); seed A1-FACT / LE.r3.factorial_*; LE.f2t_d.pooled_bias_decomposition; LE.exp2.single_list_detects_deflation_only.
OpenAlex semantic searches (spillover across multiple lists; direct question + distributional placebo test) found no paper
on cross-list spillover tests or on the full testable content of the list + direct-question model.

### Output
ideas.json (c1-SPILL, c1-DIR, c1-ADM), generated by scripts/make_ideas.py; lint 0 errors, 0 warnings.
