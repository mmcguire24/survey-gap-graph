# c5 notes (round 5, angle: hybrids and the full answer distribution)

Read: BRIEF.md, briefs/idea_agent.md, headline_schema.json, templates/ademp_plan.md, seed/mechanisms_map.json,
known_results.json, earlier_ideas.json, prior_work.json, record shorts, seed/data/DATA.md, the engine
(bounds/listlp.py) and the pipeline tools. Nothing else under /mnt/project-files; no other agent folder; not the
git repository.

## Held-out question: how I kept clear of it
Every idea here relaxes the design effect only. On every component (the list, the randomized-response or
crosswise answer, the direct question) I hold no liars AND no false confessions. A randomized-response answer
is modelled only as a known-probability device applied to the true trait (P(R=1|Z) = a + bZ with a, b known),
not as a misreporting model.

Lines I stopped (written here as the brief asks):
1. In the list x known-probability hybrid, a treated respondent with trait Z=1 can never report 0 when the list
   has no liars, whatever the design effect. Mass at (Y=0, Z=1 | treated) therefore refutes the
   design-effect-only model. I report that cell only as "the design-effect-only model does not fit" and stopped
   there: building a "no liars test that is robust to design effects" would be a test whose alternative and
   interpretation mix design effects and liars, which is the held-out question in a test's clothing.
2. The admitter test (idea C5-ADM) is invariant to how deniers on the direct question behave, because it
   conditions on direct admitters. I did NOT examine or claim robustness to direct-question denial, because that
   would be a statement about design effects with misreporting (on the direct component) allowed at once. All
   statements hold no liars and no false confessions on the list and on the direct question.
3. I did not use the direct question as a validation of list liars (that would be the "relax liars, hold no
   design effect" reading; allowed, but it is the ACCG / Kuhn-Vivyan / partition-validation line and is known).
4. A "respondent error" reading of the ACCG ordinary-item rejections (people answering the attitude item
   differently in the two blocks) is the obvious alternative to a design effect. I did not model it: that is a
   model in which answers to the sensitive item may differ from the truth while the design effect is relaxed.
   Rejections are reported only as evidence of a design effect under the held no-liars/no-false-confession
   assumptions, with that caveat in words.

## ADEMP plans (written before the simulations)

### C5-HYB (list crossed within respondent with a known-probability question)
- Aims: does crossing a list with a randomized-response / crosswise question on the same item identify the
  design effect separately for holders and non-holders, and do the three hybrid tests (mean, trait-resolved mean,
  full distribution) have size alpha under a true null and power against design effects the list alone cannot
  see? Against the idea: hybrid size far from 0.05, or no power at realistic n and b.
- DGMs: J = 4; pi = 0.3; Y0 | Z from binomial(4, 0.45 + 0.1 Z) (trait-count association); T Bernoulli(1/2);
  R forced response with a = (1-b)/2, b in {1, 0.75, 0.5} (b = 1 is a truthful direct question), plus crosswise
  with p = 0.8 (a = 0.2, b = 0.6, same algebra). n in {1000, 2000, 4000}.
  D0 null: Y1 = Y0 (builds in no design effect, no liars, no false confessions).
  D1 compensating: holders with Y0 >= 1 drop one item w.p. f; non-holders with Y0 <= J-1 add one w.p. f',
     f' set so E[Y1] = E[Y0]; f = 0.3 (builds in no liars, no false confessions).
  D2 within-trait spread: holders with 1 <= Y0 <= J-1 move +1 or -1 w.p. f/2 each (mean preserved within
     trait); f = 0.4.
  D3 holder deflation: holders with Y0 >= 1 drop one item w.p. f = 0.3 (DiM biased down).
  For each alternative the population list law (q0, q1) is checked with the engine: min_design_effect with
  [NoLiars(), NoFalseConfessions()] = 0 means the alternative is invisible to every list-only test.
- Estimands: exact population values of Delta_z = E[(Y1 - Y0) 1{Z=z}] and of eps_hyb = sum_z P(z) TV_z,
  computed in closed form; eps_list from the engine.
- Methods: M2 hybrid mean test (DiM minus randomized-response prevalence, 1 df Wald); M4 trait-resolved mean test
  (Delta_0 = Delta_1 = 0, 2 df Wald); M1 full-distribution test (all within-trait cells, Wald with pseudo-inverse,
  df = rank); list-only comparator: any level-alpha test, power <= alpha proved when eps_list = 0 (no BI
  reimplementation, which round 3 got wrong). Variants planned: plug-in covariance vs covariance with 0.5 added to
  cells (chosen by size on D0 before looking at power).
- Performance: rejection rate at alpha = 0.05, 2000 reps per cell (MCSE <= 0.011), Wald-approximate p-values.
- Real data: ACCG main and replication, directs-first half only (direct answered before the list arm can act on
  it), direct question as b = 1. Primary: ordinary items 1, 2, 5 (2 waves, 6 tests). Secondary: 3, 4 (4 tests).
  Holm within each method. Chosen before looking at results.

### C5-ADM (the full shift-by-one law among direct admitters)
- Aims: ACCG Placebo Test I checks only the mean of (treated minus control) among direct admitters. Under the
  same assumptions the whole law is shifted by exactly one. Does a distributional permutation test keep size and
  gain power against design effects that leave the mean unchanged, and what does it lose against pure shifts?
- DGMs: admitter control-count law taken from ACCG list 2 (J = 3) and list 1 (J = 4) admitters (pooled over arms
  after shifting); admitter group sizes n in {55, 270, 330} (ACCG's range); D0 null; S1 mean-preserving spread
  (admitters with interior Y0 move +-1 w.p. f/2 each, f in {0.2, 0.4}); S2 shift (admitters with Y0 >= 1 drop one
  item w.p. f in {0.1, 0.2}); S3 polarisation (interior admitters jump to 0 or J with prob f/2 each, f=0.3).
- Estimands: exact TV between the shifted treated law and the control law; mean shift.
- Methods: ACCG Placebo Test I (Wald, reproduced on the published 10 numbers first); permutation version of the
  mean test; permutation chi-square on W = Y - T by T (exact under H0); permutation Kolmogorov-Smirnov on W.
- Performance: rejection rate at 0.05, 2000 reps, 500 permutations each.
- Real data: ACCG 5 items x 2 orders x 2 waves = 20 admitter tests (ACCG's own split by order), Holm and BH
  within method; lists-first half flagged (direct asked after the list).

## Environment problem (please read)
scipy is NOT installed in this container (`import scipy` fails for every python3 on the path), although the brief
says it is. I did not pip install anything. Consequences:
- The engine (bounds/listlp.py) and artefact_check.py / compare.py, which import it, could not be run.
- Where I needed the engine's list-only feasibility (eps_list = 0), I used the Blair-Imai closed form
  (all BI shares >= 0 iff the no-design-effect/no-liars/no-false-confession model fits), which is the engine's own
  `blair_imai_shares` formula, copied into scripts/hyb.py. No LP check of eps_hyb (P2) was possible; P2 rests on
  the coupling argument.
- chi-square and normal tail functions are reimplemented in scripts/mstats.py (checked against tabled values).
- Instead of artefact_check.placebo_split I wrote scripts/placebo_accg.py (control-arm placebo splits with the
  direct answer added to pseudo-treated counts).
A refuter with scipy should re-run eps_list with `min_design_effect(d, [NoLiars(), NoFalseConfessions()])` on the
population laws in results/20261213T213534827970Z-8f7ab1c2/population.json (expect 0 for D1-D3).

## Runs (all inside runstamp.Run, root = c5/results)
- 20261213T213336564417Z-582af58b: first sim_hyb run, SUPERSEDED (same seed, lacks the full_null method).
- 20261213T213534827970Z-8f7ab1c2: sim_hyb final (C5-HYB size/power).
- 20261213T213800488622Z-dc7cece4: sim_adm (C5-ADM size/power).
- 20261213T214126058440Z-1573065b: real_accg (reproduction 10/10, 20 admitter cells, 10 hybrid list-waves).
- 20261213T214207569404Z-5b7e42da: placebo_accg (placebo splits; cells no design effect can produce).

## What I found
C5-HYB. Proposition 1 (deconvolution) identifies P(Y=y, Z=z | arm) when R has a known device law; the design
effect is then identified in its within-trait marginals; eps_hyb = sum_z P(z) TV_z >= eps_list. Three DGMs
whose list law satisfies the BI inequalities (so every list-only test is blind, P3): compensating (holders down,
non-holders up, mean unchanged), within-holder spread, holder deflation (DiM biased by -0.086 yet list-invisible).
Mean test sees only D3; trait test sees D1 and D3; full test sees all three. Power falls with b roughly like the
1/b^2 variance inflation. Real data (b=1 = truthful direct, held): one primary rejection after Holm (nuclear,
main wave), not replicated. 7 of 10 directs-first list-waves contain a few respondents that no design effect can
produce under the held assumptions (I report the count only; see stopped line 1).
C5-ADM. ACCG Placebo Test I reproduced exactly (10/10). The permutation chi-square on W = Y - T among admitters is
exact, gains large power against mean-preserving design effects (spread, polarisation) at ACCG-sized groups for
J=3, less for J=4, and loses some against pure shifts. Real data: 1 of 20 after Holm (the same nuclear cell),
ACCG mean test 0 of 20 after Holm; not replicated in the replication wave.
The two ideas share the nuclear finding (the admitter stratum drives the hybrid rejection); they are not two
independent pieces of evidence.

## Hypotheses tried / dropped
- Full hybrid Wald with plug-in covariance: oversized (0.23 at b=0.75, n=1000). Dropped.
- Full hybrid Wald with 0.5-smoothed covariance: undersized (0.004-0.015 in sparse nulls). Dropped.
- Full hybrid Wald with covariance at the null fit: added after the two above failed; kept (0.037-0.080).
- Variance/higher-moment checks on a single list: under the standard model the joint (Y0, Z) is identified
  (Glynn/Blair-Imai), so moments add nothing beyond the BI inequalities; dropped as known (EI1, B1-SHAPE).
- Combined list + randomized-response prevalence estimator (efficiency): known in spirit (ACCG combined estimator);
  not pursued.
- List-liar validation by a truthful randomized response under no design effect: allowed but known (record on
  direct question plus indirect technique; Kuhn-Vivyan partition validation); not pursued.
- Robustness of the admitter test to direct-question denial, and a 'no liars test robust to design effects':
  stopped for the held-out question (see top).

## Closest known work seen
Aronow, Coppock, Crawford and Green 2015 (JSSAM; Placebo Tests I/II, numbers reproduced); Blair and Imai 2012;
Glynn 2013; Rosenfeld, Imai and Shapiro 2016 (list vs RR in separate samples); Wolter and Laier 2014 (SRM: RR and
ICT to the same respondents but on different items); Kuhn and Vivyan 2022; Blair, Imai and Zhou 2015; a Psychometrika
2024 crosswise paper (p-groups design; no list crossing). Searches (OpenAlex semantic, web) found no within-
respondent list x known-device design used to identify within-trait design-effect laws, and no distributional
version of Placebo Test I. OpenAlex budget was nearly exhausted (about 1,900 credits left), so the search is thin.

## Things I could not read and might need
ACCG's online appendix (replication-wave tables; power simulations in Appendix C) was not accessible.
