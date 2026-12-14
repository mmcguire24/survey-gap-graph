# c2 notes (round 5, angle: placebo lists and known-prevalence filler items)

## Holdout discipline (read first)
Every model, test and estimator here is stated under ONE reading:
- Reading A: design effect (DE) allowed, no liars AND no false confessions on every added item (placebo,
  certain item, sensitive item). All of idea c2-1 and the reading-A parts of c2-2.
- Reading B: no DE held; misreporting of the added item allowed. Used once, in c2-2, for the AMJ impossible
  list only, as a separate model and a separate headline. No statement combines the two readings.

## ADEMP plan (written before running sim_calibration.py)
- Aims: does the certain-plus-impossible ("two-point") calibration estimator recover prevalence when the DE
  differs between respondents for whom the added item is true and those for whom it is false (group-wise
  transport, GT), where the additive placebo correction (sensitive mean minus impossible-arm mean) is biased?
  Does the test K-bar - P-bar = 1 hold size when the additive correction is valid and have power when it is
  not? Counts against the idea: ratio estimator undercovering under GT; CT-test oversize; large variance cost.
- DGMs (J = 4; latent u ~ N(0,1); control item j true w.p. logistic(a_j + u), a = (-1.5,-0.5,0.3,1.0);
  Z true w.p. logistic(b0 + b1 u), b1 in {0, 1}, b0 set so pi in {0, 0.1, 0.3}; arms P (impossible added),
  K (certain added, k = 1), S (sensitive added); n = 1000 per arm unless stated). All DGMs satisfy reading A
  (no liars, no false confessions) except DGM4.
  DGM0 no DE (null: CT, GT both hold).
  DGM1 length inflation: in every J+1 arm a respondent with X<J adds one control yes w.p. 0.08 (CT holds when
       b1 = 0; mild GT/CT violation through X-Z association when b1 = 1).
  DGM2 DGM1 + holder attenuation: respondents whose added item is true drop one control yes w.p. 0.25
       (CT fails, GT holds when b1 = 0).
  DGM3 DGM1 in P, K; in S, non-holders additionally drop one control yes w.p. 0.10 (topic DE: GT fails; the
       failure the design cannot see).
  DGM4 no DE anywhere; respondents with X = J count the impossible item w.p. 0.8 (a false confession; reading
       A violated; only used for the power of the support check; no DE in this DGM).
- Estimands: pi = P(Z = 1), computed by Gauss-Hermite quadrature (60 nodes), not simulated.
- Methods: (m1) additive placebo correction S-bar - P-bar with Wald CI; (m2) ratio (S-bar - P-bar)/(K-bar - P-bar)
  with delta-method CI; (m3) CT test z = (K-bar - P-bar - 1)/se, two-sided 5%; (m4) support checks: any R = J+1
  in P, any R = 0 in K. Hypotheses planned: H1 ratio unbiased under DGM0-2 (b1=0); H2 additive biased by
  pi*gamma under DGM2; H3 CT test size 5% under DGM0/1 (b1=0); H4 both biased under DGM3 and nothing fires;
  H5 support check size 0 under DGM0-3 and power near 1 under DGM4; H6 (design) at optimal allocation the
  3-arm ratio design has the same first-order SD as the 2-arm additive design when gamma = 0.
- Performance: bias, RMSE, coverage of 95% CI, mean width, rejection rates, each with MCSE; 2000 reps per cell
  (MCSE of a 95% coverage about 0.5 points).
- Real data (chosen before looking): AMJ list 4 (the only impossible-event list in seed/data); ACCG lists 1, 2,
  5 in both waves (the three non-sensitive items, whose direct answers serve as individual truth). Lists 3 and
  4 of ACCG are sensitive and are not used for calibration.
- scipy is NOT installed in this sandbox (brief says it is); bisection, expit and an exact binomial CDF are coded by hand with numpy/math.

## What was run (all inside runstamp.Run, root = c2/results)
- scripts/sim_calibration.py -> results/20261213T213713241435Z-595d33de (30 cells x 2000 reps)
- scripts/design_variance.py -> results/20261213T213754829969Z-e1d74549 (fixed N = 3000, 4000 reps)
- scripts/real_data.py -> results/20261213T213848016048Z-2524c7c5 (AMJ list 4; ACCG lists 1, 2, 5 x 2 waves)
- scripts/write_ideas.py writes ideas.json (lint: 0 errors).

## Reproductions before trusting reimplementations
- ACCG Placebo Test I (DiM among direct admitters): 9 of 10 published betas reproduced to 3 decimals
  (1.054, 0.790, 0.848, 1.008, 0.696 direct-first; 0.913, 0.767, 0.700, 0.847 list-first); list-first list 1
  gives 0.870 vs published 0.881 (probably NA handling). Exploratory check, not in a Run; the real_data run
  recomputes the same quantities as d_1 + 1.
- Ahlquist 2018 PA: 37 respondents at 5 on the abduction list, 9 of them also at 5 on voter impersonation -
  reproduced exactly inside real_data.py.

## Hypotheses (planned H1-H6 all evaluated; outcomes)
H1 ratio unbiased under DGM0-2 (b1=0): held (|bias| <= 0.004, coverage 0.944-0.959). With b1 = 1 the GT holds
only approximately; bias <= 0.006. H2 additive biased by pi*gamma under DGM2: held (-0.024, -0.067).
H3 CT test size: 0.043-0.056. H4 DGM3 silent: held. H5 support checks: 0 under DGM0-3, 1.000 under DGM4.
H6 design: closed form equal; simulated SD ratio 1.007 / 1.034 (second-order cost from a small K arm).

## Dropped or stopped lines
- STOPPED (holdout): a "parity filler" check (a known-1/2 independent filler item makes even and odd counts
  equally likely in every arm). Its null holds under any behaviour that leaves the filler truthful, i.e. it
  allows a design effect and liars at once. Stopped at the design stage; nothing computed.
- STOPPED (holdout): the two-point ratio also has a reading-B form (Rogan-Gladen with specificity from the
  impossible arm and sensitivity from the certain arm). Not developed or computed, and no claim is made that the
  ratio is valid when a design effect and misreporting are both present.
- Not pursued: in c2-2, reading A is refuted on every dataset looked at. I did not go on to ask what the data
  say under a model with both a design effect and misreporting (that is the held-out question).
- Dropped: distributional "mixture line" test (q_S = (1-pi) q_P + pi q_K) because it needs trait-control
  independence, a strong assumption; left as a lead.
- Dropped: bracketing placebos (two placebos whose design effects bracket the sensitive one) - design advice
  with no list-specific result.
- Not tested: AMJ block-order difference in J+1 counts (13/750 vs 24/778); left to the order angle (c4).

## Closest known work seen
Riambau and Ostwald 2020 PSRM; Kiewiet de Jonge and Nickerson 2014 (near-universal placebo moves counts by
less than 1); Aronow et al. 2015 JSSAM Placebo Test I; Ahlquist 2018 PA; Agerberg and Tannenberg 2021 R&P
(not read in full); seed results LE.des5.*, LE.est3.*, LE.val2.amj14_false_confessions, LE.f2t_b.aronow_placebo.
Outside: zero/span two-point instrument calibration; Rogan-Gladen 1978 (reading-B analogue, not used).

## Caveats for refuters
- c2-2 headline 4 (gamma) is conditional on reading A, which headline 3 refutes in all 6 ACCG list-waves
  (direct answers taken as truth). The forbidden-cell shares are small (0.4% to 3.5%).
- In ACCG, W (direct answer) is correlated with the control count, so gamma mixes a true holder effect with
  any dependence of D on X; it is still exactly the factor an impossible-item correction would need.
- The variance claim assumes Var(X + D) equal across calibration arms; with holder attenuation it is not exact.
- Optimal allocation puts few respondents in the certain arm when pi is small, so the gamma test loses power.
