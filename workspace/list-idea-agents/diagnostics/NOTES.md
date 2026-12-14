# Diagnostics idea agent: notes (2026-12-13)

Angle: diagnostics, tests and field-wide verdicts. Everything is population (plug-in) identification with the
engine, plus multinomial bootstrap where stated. Scripts (numpy/scipy only), run from this folder:

| Script | What | Runtime |
|---|---|---|
| `common.py` | loads engine read-only; `fragility()` LP (union of design-effect movers and false confessors) | |
| `d1_robustness.py [B]` | DX1 fragility of 3 claim types on 31 lists, bootstrap, field table -> `d1_results.json` | 26 s |
| `d2_localize.py [B]` | DX2 untestability lemma, structured design effects, mover location -> `d2_results.json` | 23 s |
| `_check_closed.py` | eps_min = two one-sided KS gaps vs the LP on 930 bootstrap draws (0 disagreements) | 5 s |
| `d3_power.py [reps]` | DX3 population detectability, power/size, field null count -> `d3_results.json` | 6 s |
| `d3b_field_floor.py` | DX3 least-favourable field-level Stouffer test -> `d3b_results.json` | 1 s |
| `d4_prereg.py` | DX4 pre-registration forecasts, validation, design comparison -> `d4_results.json` | 3 s |
| `make_ideas.py` | writes `ideas.json` from the result files | |

## DX1 Fragility of published claims (import; survives)
RV_c = smallest share of respondents who are design-effect movers or false confessors in some model with pi <= c
(one LP; liars free).
- Existence (25 lists with z > 1.96): design effects alone can never erase it (the J+1 cell is positive). Union
  fragility median 0.152; 19 of 25 survive 10% (14 at the bootstrap 5th percentile).
- Half the estimate is real (29 lists): median 0.049; survive 5%: 14 of 29 plug-in, 4 of 29 at bootstrap p05;
  against each list's own eps_min upper 95% limit: 20 of 29 plug-in, 14 of 29 at p05.
- List estimate above the direct-question rate (6 lists): median 0.022. ACCG15_2 0.0024, ACCG15_5 0.0047,
  ACCG15_4 0.0087, CRAN_mis 0.036, IPG15 0.060, CRAN_mexico 0.078; 0 of 6 survive 5% at p05.
- Sampling: bootstrap p05 is often half the plug-in value; for ACCG15_2/4/5 a quarter to three quarters of draws
  already put the fragility under 1%. Direct-question rates were treated as fixed.
- Already in-house: single-violation design-effect breakdown (M15 `bd_c`) and `gamma_star`. New here: union LP,
  direct-question claims, bootstrap, field table. Closest outside: Cinelli and Hazlett 2020; Masten and Poirier 2020.

## DX2 What is rejected and where (extend; weak)
- No-design-effect feasible <=> Blair-Imai feasible on all 31 lists: liar and false-confession assumptions are
  untestable from one list; every rejection is a design-effect rejection.
- eps_min = max_y (F1(y)-F0(y))_+ + max_{y>=1} (F0(y-1)-F1(y))_+ (sensitive-aligned coding), two one-sided KS
  dominance gaps; agrees with the LP on 930 draws. Probably the same as the M15 closed form (not checked).
- 14 lists with eps_min > 0: 13 violate pi(0,1) (excess treated answers at the aligned floor), MPY14_1 violates
  pi(3,0). Deflation (aligned) fits 13 at eps_min cost, inflation 1; ceiling-origin 11; floor-origin 1;
  holders-only and non-holders-only both fit all 14 at the same cost (who moves is not identified); mover origin
  unidentified except AMJ14_1, GLYNN13.
- Mississippi (RIS16, aligned = NO answer): inflation-only fits in 0 of 200 bootstrap draws, ceiling-origin in 186.
- Caveat: the floor concentration is not evidence beyond noise (DX3 least-favourable test).

## DX3 Tests are blind to the feared design effects (extend; survives)
- Population: holder deflation by one, non-holder inflation by one, uniform deflation (J=4), ceiling-holder
  deflation at 10% of respondents: eps_min = 0 exactly, DiM bias up to 0.10 at pi = 0.3. Floor-seeking is partly
  visible (detectable share 0.16 at J=4 e=5%, 0.62 at J=3).
- Power (1000 reps): <= 0.005 against the invisible patterns for both tests at n up to 2000/arm. Floor-seeking 5%,
  J=3: Bonferroni 0.72 vs eps-GMS 0.13 at n=500; 1.00 vs 0.97 at n=2000. Boundary-null size at n=2000:
  Bonferroni 0.006-0.008 (conservative), eps-GMS 0.049.
- Field: under an independence null, 6.9 lists expected with eps_min > 0 vs 14 observed (p = 0.0007) and 4.6 vs 13
  for the floor cell (p = 3e-5), but the least-favourable Stouffer test on studentized floor cells gives z = +2.18
  (p = 0.985; 28 independent lists +1.67). So the excess reflects the independence null, not design effects: the
  field data neither show nor rule out systematic design effects.
- Stand-ins: Bonferroni min-z is an approximation to ict.test; the GMS eps test is not the M15 CLR interval.

## DX4 Pre-registration diagnostic (extend; survives)
- Forecast from control arm + oracle prevalence, independence: L(0.05) corr 0.975 MAE 0.027; U(0.05, 0.1) corr
  0.996 MAE 0.010; width corr 0.89 MAE 0.037; fragility of pi > pi/2 corr 0.76 MAE 0.013. Forecasts are
  conservative (real lower bounds higher: traits correlate with control counts). Misguess -0.05: L MAE 0.061.
- Design: more items = more privacy, less robustness (mid items, pi=0.2: fragility 0.025 -> 0.019, width 0.31 ->
  0.50 for J 3 -> 6). Negatively correlated lists beat independent mid items on exposure, fragility and width at
  J = 3, 4, 5. Design-effect-proof existence claims need ceiling respondents, i.e. revealed holders (10-20%).

## Prior-work searches
OpenAlex semantic: (1) sensitivity analysis for list experiments when no-design-effect/no-liars fail; (2) testing
design effects, power, deflation; (3) designing list experiments, control items, ceiling/floor, privacy;
(4) stochastic dominance tests of item-count distributions. Web: list experiment breakdown/robustness value.
Found: Blair and Imai 2012; Glynn 2013; Corstange 2009; Aronow et al. 2015; Ahlquist 2018; Li 2019; Blair, Chou and
Imai 2019; Kramon and Weghorst 2019; Riambau and Ostwald 2020; Blair, Coppock and Moor 2020; Hatz and Randahl 2024
(arXiv 2409.17195, non-uniform polarity); Li 2022 Caltech thesis (no robustness value); Barrett and Donald 2003;
Donald and Hsu 2014. None computes claim fragility, test detectability of named design-effect patterns, or
pre-fielding bound forecasts.

## Memory-worthy (for the main session)
- eps_min has a two-sided-KS closed form (this folder, verified vs LP).
- Field verdict: "list beats direct question" claims are the fragile class (median fragility 2.2%).
