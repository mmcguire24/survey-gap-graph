# Round 2, expansion agent (2026-12-13)

Angle: directions the lattice cannot generate (new estimands, new data uses, imports). All bounds are population
(plug-in) bounds from LPs built on `../../engine/listlp.py` (imported read-only). Sampling noise enters only
where stated (EXP1 power, EXP2 random-effects SEs and simulation). numpy/scipy only.

## Files

| File | What | Runtime |
|---|---|---|
| `nested.py` | Block LP for K threshold arms sharing a control arm, with sharp nesting rows | |
| `x1_nested_sim.py` | EXP1: 84 population DGPs (3 real control margins x rho x spacing x 7 mechanisms), revenue set, ordered-means power | ~5 min |
| `x1b_binding.py`, `x1c_fosd_power.py` | EXP1: when nesting binds; FOSD (KS) test power | ~5 min, ~1 min |
| `x2_meta.py` | EXP2: RE meta-analysis of BCM rows, breakdown eta*, field evidence from 31 count lists, coverage simulation | ~1 min |
| `x3_rct_ceiling.py` | EXP3: spurious outer-treatment effects through ceiling exposure | seconds |
| `x4_unbounded.py` | EXP4: bounded vs unbounded controls; TV lemma | ~1 min |
| `*_results.json`, `*_output.txt` | outputs; `ideas.json` the records |  |
| `downloads/bcm2020/` | BCM (2020) appendix G rows, transcribed by the fetch tool (see its README) | |

## Data access

- Peterson-Wilhelm 2025 (priced WTP lists, count table 2.5): krex.k-state.edu is blocked from this session and the
  fetch tool's text stops before the tables. No real threshold lists were available, so EXP1 uses simulated
  threshold arms on real control margins.
- BCM 2020 replication data (Dataverse, ISPS, author site, GitHub) are blocked or need R (.rds). The appendix tables
  were transcribed by the fetch tool. Row counts match BCM Table 4 for the three domains used, and the DL
  random-effects means reproduce Table 4 (vote buying -0.083 vs -0.08, turnout 0.068 vs 0.07, religious -0.012 vs
  -0.01). Cells were not checked one by one.

## EXP1 threshold lists (extend): dead
- Under Blair-Imai, nesting is equivalent to FOSD of adjacent treated count distributions. The control arm drops out.
- Under arm-symmetric relaxations, nesting never changed a sharp bound: 0 of 252 cells. It gains only the
  logical floor (band share >= 0). It binds only where the treated means already rise with the threshold:
  22 of 256 cells in x1b, max width cut 0.142.
- Detectable violations are tiny. The largest population CDF gap was 0.0022. KS power was <= 0.003 at n = 10000
  per arm, and ordered-means power <= 0.03.
- Every price is possibly revenue-optimal, with or without nesting.
- Closest prior work: List 2025 (WTP list experiment), Peterson-Wilhelm 2025, Chuang et al. 2021.

## EXP2 bias-aware meta-analysis (import): survives
- Each list may carry a study-specific mean design effect |m_k| <= eta. The domain-mean identified set is then
  mu +- eta, and it does not shrink with K.
- Breakdown eta* (one-sided):
  - vote buying 0.047, and never lost to deflation or to lying that runs with social desirability;
  - turnout over-reporting 0.014;
  - religious prejudice 0 (already unsigned).
- Attenuation (the list absorbs a share lambda of the direct bias) rescales mu and se together, so signs survive.
  It also makes the magnitudes understated: vote buying -0.11 at lambda 0.25, -0.17 at 0.5.
- Field evidence: under no liars and no false confessions, only 2 of 31 count lists identify a nonzero mean design
  effect: AMJ14_1 (<= -6.5 pp) and AMJ14_2 (<= -3.9 pp). Single lists cannot bound eta from above. BCM's "160 of
  166 pass the design-effect test" says little about eta (DX3: tests have no power against the invisible patterns).
- Simulation: a systematic 1.5 pp deflation drives random-effects 95% coverage from 0.89 at K = 10 to 0.51 at
  K = 100 and 0.10 at K = 300. Mean-zero design effects keep coverage near 0.95. An eta = 0.02 interval keeps
  coverage >= 0.97.
- Prior work: BCM 2020; Li and Van den Noortgate 2022; Turner et al. 2009 (bias modelling). A partial-identification
  re-analysis of these meta-analyses was not found in a short search.
- Next steps:
  - use the full replication file (all 264 rows with coded direction, and the G.5 and G.7 domains);
  - per-study sharp bounds wherever count tables exist;
  - combine with BCM's own selection-into-census question.

## EXP3 RCT outcome (extend): weak
- Setup: the outer treatment moves 20% of control answers up one item, and holders at the ceiling always lie.
- The spurious effect has median -1.9 pp and min -3.1 pp. That is a median of 0.24 DiD standard errors, and
  1.3 SE in the largest list.
- It overlaps EI3 and EST2. Practical advice: pick control items the treatment cannot move, and report the
  treatment's effect on the control arm.

## EXP4 bounded vs unbounded controls (fill): weak, with a lemma
- Lemma: union (design-effect movers plus false confessors) existence fragility = TV(q0, q1). It matches DX1's LP
  on 26 lists to 6e-17.
- Poisson / unbounded designs:
  - they lose the design-effect-only immunity of existence claims; at pi 0.1, TV 0.027 erases them;
  - they are about 40% less robust for "half the estimate is real" (0.0089 vs 0.0146 for binomial J = 4);
  - they expose no holder at the ceiling.
- The bounded design's immunity rests on pi q0(J) of the treated arm (0.6% here), so the practical difference is small.

## Not pursued
- Pooling over the 15 public microdata sets: EI2 already did covariate bounds, and DX1 and DX3 field tables cover
  the count data.
- Small-area / Fay-Herriot shrinkage of bounds: shrinkage toward a pooled mean is incoherent when the bias is
  unidentified per area (the same point as EXP2).

## Memory note for the main session
None from memory was used.
