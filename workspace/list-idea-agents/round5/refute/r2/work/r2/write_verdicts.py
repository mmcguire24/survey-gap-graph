import json
W = "work/"
KA = W + "r2/results/20261214T075750114801Z-388f05fc/known_answers.json"
IC = W + "r2/results/20261214T122752809192Z-2a37085e/indep_checks.json"
C2S = W + "c2/results/20261214T122323640166Z-595d33de (sim_calibration, reproduces c2 run 595d33de exactly)"
C2D = W + "c2/results/20261214T122323640139Z-e1d74549 (design_variance)"
C2R = W + "c2/results/20261214T122323482165Z-2524c7c5 (real_data)"
v = {"refuter": "r2",
 "known_answer_tests": [
  {"test": "Blair-Imai: type_ranges(blair_imai) == blair_imai_shares on 31 datasets (refuted exactly where a share is negative)", "result": "pass", "max_err": "1.4e-16", "run": KA},
  {"test": "coding: RIS16 (NO-coded) vs RIS16_yes engine DiM sum to 1; engine load = hand mirror of counts", "result": "pass", "run": KA},
  {"test": "Li 2019 by hand formula (validate.py absent) vs engine li2019 on 31 datasets", "result": "pass", "detail": "17 feasible lists agree to <1e-6; 14 infeasible by hand are infeasible in the engine", "run": KA},
  {"test": "scipy 1.18.1 linprog used (no shim); c3 shim validation re-run with real scipy: BI collapse 6e-16, random LP 1e-14", "result": "pass", "run": W + "c3/results/20261214T122627719790Z-6241cc7a"}],
 "ideas": [
 {"id": "c2-1", "verdict": "survives_cut",
  "headlines": [
   {"text": "Additive correction identifies pi(1+gamma); ratio (S-P)/(K-P) identifies pi under GT; gamma=0 testable as K-P=1",
    "implication_tested": "if true, exact population means under c2's DGMs (computed by my own quadrature, not simulation) give ratio bias 0 whenever GT holds and additive bias = pi*gamma",
    "result": "survives", "reason": "DGM2 b1=0: gamma=-0.2225, additive bias -0.0668 = pi*gamma, ratio bias 6e-16; b1=1 (GT fails through X-Z link) ratio bias -0.006; DGM3 both -0.062 to -0.080. Algebra in formal checked.", "run": IC},
   {"text": "Holder attenuation: additive bias -0.067, coverage 0.75; ratio bias -0.0004/-0.006, coverage 0.956",
    "implication_tested": "re-run with python3 -I and seed: same numbers; exact population bias matches", "result": "survives",
    "reason": "Reproduced exactly; exact-population bias -0.0668 (b1=0) and ratio -0.0060 (b1=1) match the simulated values.", "run": C2S},
   {"text": "CT test (K-P=1) size 0.043-0.056, power 0.988-0.994",
    "implication_tested": "numbers re-run; comparator field 'no existing test of gamma=0 from list data alone' checked against known work",
    "result": "cut", "reason": "Numbers reproduce, but the comparator claim is wrong: Kiewiet de Jonge and Nickerson 2014 already test a certain item's added count against 1 (vs a J-item control), and ACCG Placebo Test I tests d1=0 among admitters; at d0=0 (DGM0) the c2 test is that test. What is new is only the impossible arm cancelling the common length effect d0. Cut the 'none' comparator.", "run": C2S},
   {"text": "At optimal allocation the (0,1) ratio has SD ratio 1.007/1.034 vs additive, 1.000 closed form; interior pairs cost 1.43-1.93",
    "implication_tested": "closed form V*=(sS+|1-rho|s1+|rho|s2)^2/N re-derived; (0,1) optimal since s_k=sqrt(V+k(1-k)) >= s_0 and |1-rho|+|rho|=1 iff bracketing; simulation re-run",
    "result": "survives", "reason": "Reproduced (0.04324/0.04296=1.007; 0.04433/0.04287=1.034, within ~2 MC SE of 1 plus second-order cost). Holds only at gamma=0 and with allocation at the true pi, as stated.", "run": C2D},
   {"text": "Topic-driven DE (DGM3): both estimators biased -0.06 to -0.09, nothing fires",
    "implication_tested": "exact population check; prior-work overlap", "result": "cut",
    "reason": "Numbers correct (exact -0.060 to -0.080) but this repeats seed LE.des5.placebo_silent_failure; only 'the certain arm does not fix it' is added, which follows from the GT algebra.", "run": IC}],
  "reason": "Correct and reproduced. After removing the known silent-failure sentence, what is left is: the certain+impossible three-arm ratio identifying pi under holder-specific (gamma) design effects with GT, the K-P=1 test of the additive correction's gamma=0 (comparator corrected to Kiewiet de Jonge-Nickerson/ACCG Placebo Test I), and the allocation result that (0,1) is the optimal known-share pair with no first-order variance cost at gamma=0. GT itself (transport from a neutral certain item to sensitive holders) is untestable."},
 {"id": "c2-2", "verdict": "survives_cut",
  "headlines": [
   {"text": "AMJ: 37/1528 at J+1 (2.4%, CP lower 1.8%); position p=0.73",
    "implication_tested": "scipy Clopper-Pearson and asymptotic chi-square; weighted share", "result": "cut",
    "reason": "Numbers right (CP lower 0.0181; chi2 p 0.72; weighted share 2.1%), but repeats LE.val2.amj14_false_confessions and Ahlquist 2018 Sec. 3 (same 37 at the maximum). Only the null position result (p=0.73) is added.", "run": IC},
   {"text": "Reading B (no DE held, separate model): excess 0.062, rate 0.87 at X=4 vs 0.028 at X<=2",
    "implication_tested": "re-run; weighted DiM; agreement with c3-2's independent per-count rates", "result": "cut",
    "reason": "Reproduced (weighted DiM 0.058); kept in its own model (no DE held) and never combined with headline 1. But the ~6-point excess and its concentration at the top are Blair-Chou-Imai 2019 / Ahlquist 2018 results, and c3-2 headline 1 reports the same per-count rates with a test. Known.", "run": C2R},
   {"text": "ACCG neutral lists: forbidden cells occupied in 6 of 6 list-waves",
    "implication_tested": "counts re-run; restricted to direct-first respondents (direct answer pre-treatment)", "result": "survives",
    "reason": "Counts reproduce. The support argument needs W = fixed truth, not pre-treatment timing, so pooling is allowed under the stated conjunction. Note: direct-first only gives 4 of 6 (replication lists 2 and 5 have none), and two pooled list-waves rest on a single respondent (1/250, 1/258).", "run": IC},
   {"text": "gamma -0.32 to -0.40, Holm-significant in 3 of 6",
    "implication_tested": "if W (direct answer) is pre-treatment and fixed, as the identification claims, then among list-first respondents P(W=1) must not depend on list treatment; and gamma should hold up among direct-first respondents",
    "result": "refuted",
    "reason": "VERDICT-FLIPPING: among list-first respondents the list treatment moves the direct answer (main list 5: 0.56 vs 0.43, z=3.03, Holm over 6 balance tests p~0.015; replication list 5 z=2.08), so pooled W is post-treatment and the pooled gamma is not identified. On direct-first respondents, where W is pre-treatment, only 1 of 6 is Holm-significant (main list 2: -0.40, SE 0.13, Holm p 0.016; main list 5 -0.46 Holm 0.073; replication list 2 -0.27 Holm 0.17). The headline also sits on reading A + truthful direct answers, which headline 3 refutes in every list-wave. Re-run: work/r2/indep_checks.py, key c22_accg[*].directsfirst.p_holm and balance_z.", "run": IC}],
  "reason": "With the AMJ part removed (LE.val2.amj14_false_confessions, Ahlquist 2018, Blair-Chou-Imai 2019), what is left is the statement of forbidden cells as the exact test of a design-effect-only reading of a known-truth arm (a simple support argument), the ACCG occupied cells (6 of 6 pooled, 4 of 6 direct-first), and a gamma that survives in 1 of 6 list-waves after Holm on the valid subsample and is conditional on a refuted reading. The two readings of the AMJ list are each kept in their own model; nothing combines them."},
 {"id": "c3-1", "verdict": "survives_cut",
  "headlines": [
   {"text": "verified controls + official prevalence: median 10.6x less variance (5.4-88.5); individual truth only 1.24x",
    "implication_tested": "re-run with real scipy; if true, then with exact records and no DE the analyst observes Y - r = z for every treated respondent",
    "result": "cut",
    "reason": "Numbers reproduce exactly. The implication holds: in c3's own sim the E statistic (Y - r - z != 0) is identically 0 under no DE and exact records, i.e. the design reveals each treated respondent's sensitive answer to the analyst. The 10.6x is the gain of a covert individual measurement, not of the list. NoLiars, held throughout, is the assumption this design would break whenever respondents know or suspect their control items are on record (e.g. frame fields). Cut the scope to: respondents unaware of the records, exact records.", "run": W + "c3/results/20261214T122629846177Z-d9e98b13"},
   {"text": "robust interval width at eps=0.05: at most 0.10 verified vs median 0.26 standard",
    "implication_tested": "LP re-run with scipy; width <= 2eps - m_out on 600 random LPs", "result": "survives",
    "reason": "Reproduced (max width/(2eps-m_out)=0.9996; closed form 2e-16; std median 0.2596). Same disclosure caveat as headline 1.", "run": W + "c3/results/20261214T122629846177Z-d9e98b13"},
   {"text": "power vs 6% moved: official alone 0.19-0.21; plus verified controls 0.80-0.91; records only 0.00 for holders-down/non-holders-up, 0.99-1.00 others; BI 0.00",
    "implication_tested": "re-run; check every pattern cell", "result": "cut",
    "reason": "Reproduced, but '0.80-0.91' covers only 2 of the 4 directional patterns: for non-holders-down and holders-up D's power is 0.68-0.78, and against mean-zero random moves D has size-level power (0.05). The statement's 'blind to holders moving down or non-holders moving up, exactly the moves that bias the difference in means' is wrong: every move biases the DiM equally (bias = E[y1-y0]); those are the moves that mimic the other trait status.", "run": W + "c3/results/20261214T122644789309Z-3e9eb4fc"},
   {"text": "Mississippi MDE 0.17 / 0.15 / 0.05 items; truth demands -0.23",
    "implication_tested": "re-run; recorded 43.8% vs 41.8% DiM", "result": "survives",
    "reason": "Reproduced. The 41.8% NO share is right for the counts in lists.json (n 676/643, means 1.544/2.126); 43.8% is the paper's Table 1 (means 1.544/2.106, n 686/666), so both are right for their own sample and the difference is in the treated arm (23 fewer treated, mean 0.02 higher). With Table 1 the demanded shift is -0.215, not -0.235; does not change the MDE comparison.", "run": IC}],
  "reason": "Arithmetic and LPs reproduce with real scipy. Cut: the design works by disclosing each treated respondent's answer to the analyst, so its gains hold only for respondents unaware of the records; power range and the 'moves that bias the DiM' wording overstated."},
 {"id": "c3-2", "verdict": "survives",
  "headlines": [
   {"text": "AMJ: false-confession rate 0.01..0.87 by control count; uniform rejected p=1.8e-9; ceiling-only not rejected",
    "implication_tested": "scipy chi2 tail; if uniform false confessions (no DE held), expected treated at 5 <= rate*p4*nT even at 99.9% upper bounds of both",
    "result": "survives", "reason": "scipy chi2.sf agrees to 1e-14. Exact check independent of the delta method: at the 99.9% upper bounds expected count at 5 <= 12.0 vs 37 observed (Poisson p 5e-9). Reading B only (no DE held). Qualitatively close to Blair-Chou-Imai 2019's top-biased finding (novelty for pw agents).", "run": IC},
   {"text": "~1000 verified holders: power 0.81-0.94 / 0.80-0.99; 300: 0.39-0.53 / 0.15-0.73; size 0.042-0.064",
    "implication_tested": "re-run", "result": "survives", "reason": "All ranges reproduce; ceiling test 0.064 at n=3000 (MCSE 0.005) slightly oversize, as noted by c3.", "run": W + "c3/results/20261214T122645101405Z-29aafd57"},
   {"text": "ACCG admitters: 7 of 24 nominal, 2 after Holm, both main list 1 with a negative top rate",
    "implication_tested": "re-run; overall rate among admitters = 1 - DiM must reproduce ACCG Placebo Test I", "result": "survives",
    "reason": "Reproduced; main list 1 overall -0.054 gives DiM 1.054 = published Placebo Test I and c2's value. The two Holm rejections are driven by the maintained-model strain (top rate -0.42), as stated.", "run": W + "c3/results/20261214T122643838011Z-a73b50a7"}],
  "reason": "All numbers reproduce with real scipy; identification algebra is the BI identity inside a verified stratum and is correct; holdout respected (no DE held, liars or false confessions only)."}]}
json.dump(v, open("verdicts.json", "w"), indent=1)
