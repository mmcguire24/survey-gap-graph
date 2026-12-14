import json
R = "/mnt/project-files/list-idea-agents/round5/c5/"
S_HYB = R + "scripts/sim_hyb.py (library scripts/hyb.py), run results/20261213T213534827970Z-8f7ab1c2"
S_ADM = R + "scripts/sim_adm.py (library scripts/adm.py), run results/20261213T213800488622Z-dc7cece4"
S_REAL = R + "scripts/real_accg.py, run results/20261213T214126058440Z-1573065b"
S_PLAC = R + "scripts/placebo_accg.py, run results/20261213T214207569404Z-5b7e42da"
HELD = ["randomization of the list arm", "NoLiars (list and second question)", "NoFalseConfessions (list and second question)",
        "second question follows the known device P(R=1|Z)=a+bZ, independent of list arm and counts"]

hyb = dict(
 id="C5-HYB",
 title="A list crossed within respondent with a known-probability question on the same item (forced-response randomized response, crosswise, or a truthful direct question) identifies the design effect separately among holders and non-holders; design effects that no list-only test can ever detect become testable, at a privacy price of roughly 1/b^2 in sample size",
 tag="extend",
 restatement="An experiment randomizes whether a hidden yes/no attribute is added to a count of other yes/no answers, so the reported total is either the base count or the base count plus the attribute. The same person also answers a second question whose answer equals the attribute passed through a known random device (truthfully with known probability, otherwise a fixed yes or no; or a 'same/different' pairing with a known-frequency item). Because the device's error rates are known, the joint distribution of the reported total and the hidden attribute can be recovered in each randomized arm by a linear inversion. This identifies, separately for people with and without the attribute, whether adding the item changed the distribution of the base count. The smallest share of people whose base count must have changed is the attribute-weighted sum of two total-variation distances, which is never smaller than what the count data alone imply. Simulations show three tests (difference of means, attribute-specific mean changes, attribute-specific full distributions) keep about nominal size and detect changes that leave the count data exactly as if nothing changed, where any test using the counts alone has power at most its size. Power falls as the device adds noise. On a real five-item study with a direct question, the full-distribution test flags one item in one wave.",
 statement="Under randomization and no liars / no false confessions on both components (only the design effect relaxed), a within-respondent second answer R with known P(R=1|Z)=a+bZ identifies, in each arm, P(Y=y, Z=1 | T=t) = ((1-a)P(Y=y,R=1|t) - aP(Y=y,R=0|t))/b. Hence the laws of Y0|Z=z and Y1|Z=z are identified for z=0,1: the design effect is identified in its within-trait marginals, and eps_hyb = sum_z P(Z=z) TV(L(Y1|z), L(Y0|z)) is the sharp minimal design-effect share, >= the list-only eps_min. Three nested tests follow (mean: DiM - pi_R; trait-resolved: Delta_z = E[(Y1-Y0)1{Z=z}] = 0; full: every within-trait cell). For design effects whose list law satisfies the Blair-Imai inequalities, every level-alpha list-only test has power <= alpha at every n, while the hybrid tests are consistent. A randomized-response component is a known-probability device, not a misreporting model; nothing here relaxes no liars or no false confessions on any component.",
 formal={
  "P1_identification": "h_t(y)=((1-a) P(Y=y,R=1|T=t) - a P(Y=y,R=0|T=t))/b, k_t(y)=P(Y=y|T=t)-h_t(y); control: h_0(y)=P(Y0=y,Z=1); treated (no liars, no false confessions): h_1(y)=P(Y1=y-1,Z=1), k_1(y)=P(Y1=y,Z=0). Needs only that R is conditionally independent of (Y0,Y1,T) given Z with the known law.",
  "P2_sharp_minimum": "min P(Y1!=Y0) over joint laws consistent with the hybrid data = sum_z P(z) TV(L(Y1|z),L(Y0|z)) (coupling inequality within each trait group, attained by the maximal coupling); any hybrid-consistent law is list-consistent, so eps_hyb >= eps_list (engine min_design_effect with [NoLiars(), NoFalseConfessions()]).",
  "P3_blindness": "If the list law (q0,q1) of a DGP with a design effect has all Blair-Imai shares >= 0, it equals the list law of a no-design-effect DGP, so every list-only test of the null {no design effect, no liars, no false confessions} with size <= alpha has rejection probability <= alpha at that DGP for every n (identical sampling distribution).",
  "P4_nested_tests": "mean: DiM - pi_R (pi_R pooled from both arms) = E[Y1-Y0]; trait: (Delta_0, Delta_1) with Delta_1 = sum_y (y-1) h_1(y) - sum_y y h_0(y), Delta_0 = sum_y y (k_1(y)-k_0(y)); full: k_1(y)=k_0(y), h_1(y)=h_0(y-1) for all y (rank 2(J+2)-1 for b<1). All linear in the two arms' multinomial cell shares; Wald tests, the full one with covariance at the null fit. For b=1 (truthful direct, R=D) the full null is W=Y-T*D independent of T given D, testable exactly by permuting T within D strata.",
  "testable_side_condition": "P(R=1|T=1)=P(R=1|T=0) (no spillover from the list arm into the second answer; ACCG's Placebo Test II is the b=1 case)."
 },
 headlines=[
  dict(value="Full hybrid test power 0.902 (MCSE 0.007) against a compensating design effect (holders drop an item w.p. 0.3, non-holders add one w.p. 0.129, E[Y1]=E[Y0]) at n=2000 with a truthful direct question (b=1); the hybrid mean test has 0.049 and any list-only level-0.05 test has at most 0.05 there because the list law satisfies the Blair-Imai inequalities (min share 0.019); eps_hyb = 0.066 vs eps_list = 0",
       estimand="rejection rate of H0: no design effect within either trait group; population eps_hyb = sum_z P(z) TV_z",
       denominator="none", comparator_at_equal_slack="every list-only test of {NoDesignEffect, NoLiars, NoFalseConfessions} at level 0.05 and the same n (power <= 0.05 by P3, not simulated); hybrid mean test (DiM minus direct share) on the same draws",
       conditional_on=HELD, dgp_builds_in=["randomization", "NoLiars", "NoFalseConfessions", "known device for R", "pi=0.3, J=4, Y0|Z binomial(4, 0.45+0.1Z)"],
       tested_assumption=["NoDesignEffect"], search_bounds="n in {1000,2000,4000}; b in {1, 0.75, 0.6 (crosswise p=0.8), 0.5}",
       estimator="Wald test of the full within-trait cell restrictions, covariance at the null fit (full_null); 1-df Wald for the mean test",
       sampling="with uncertainty", sided="n/a",
       scope="simulation, 2000 replications per cell, 3 of 3 alternative DGMs verified list-invisible (Blair-Imai shares >= 0) in closed form; no real list",
       closed_form_attempt="identification, eps_hyb and list blindness are closed form (P1-P3); power has no closed form and is simulated",
       source_reproduced="no published number used", script=S_HYB),
  dict(value="Cost of privacy at n=4000: full-test power against the compensating design effect is 0.999 (b=1), 0.867 (forced response b=0.75), 0.614 (crosswise p=0.8, b=0.6), 0.399 (b=0.5); against a within-holder mean-preserving spread (f=0.4, eps_hyb=0.030) 0.922, 0.711, 0.565, 0.472; the hybrid mean and trait tests stay at 0.04-0.06 against the spread",
       estimand="rejection rate of the full hybrid test as the device noise grows",
       denominator="none", comparator_at_equal_slack="same test with a truthful direct question (b=1) at equal n; list-only tests at most 0.05 (P3)",
       conditional_on=HELD, dgp_builds_in=["randomization", "NoLiars", "NoFalseConfessions", "known device for R"],
       tested_assumption=["NoDesignEffect"], search_bounds="b in {1, 0.75, 0.6, 0.5}; n in {1000,2000,4000}",
       estimator="Wald test, covariance at the null fit", sampling="with uncertainty", sided="n/a",
       scope="simulation, 2000 replications per cell; 2 alternative DGMs shown of 3 run (the third, holder deflation, is in rejection_rates.json)",
       closed_form_attempt="deconvolved cell variances scale with 1/b^2, giving the rough sample-size price; exact power simulated",
       source_reproduced="no published number used", script=S_HYB),
  dict(value="Size at alpha=0.05 over 2 null DGMs x 4 devices x 3 sample sizes: mean test 0.039-0.067, trait test 0.045-0.063, full test (null-fit covariance) 0.037-0.080, worst in the sparse null (pi=0.1) with crosswise b=0.6 at n=4000; the two planned plug-in covariances failed (0.23 and 0.004 at worst) and were dropped",
       estimand="rejection rate under a true no-design-effect null",
       denominator="none", comparator_at_equal_slack="nominal 0.05",
       conditional_on=HELD, dgp_builds_in=["randomization", "NoDesignEffect", "NoLiars", "NoFalseConfessions", "known device for R"],
       tested_assumption=[], search_bounds="24 null cells (2 DGMs x 4 devices x 3 n)",
       estimator="Wald tests as above", sampling="with uncertainty", sided="n/a",
       scope="simulation, 24 of 24 null cells, 2000 replications each (MCSE about 0.005)",
       closed_form_attempt="asymptotic chi-square; finite-sample size simulated",
       source_reproduced="no published number used", script=S_HYB),
  dict(value="ACCG directs-first halves, direct question used as the b=1 component: the full within-trait permutation test rejects 1 of 6 primary list-waves after Holm (nuclear power, main wave, p=0.0015, Holm 0.009) where the hybrid mean test (p=0.26) and trait test (p=0.25) do not; it does not replicate in the replication wave (p=0.136); but 7 of 10 directs-first list-waves contain 1-5 respondents (treated non-admitters at J+1 or treated admitters at 0) that no design effect can produce under the held truthful direct question, so the held assumptions themselves do not fit there",
       estimand="exact permutation p-value of H0: W=Y-T*D independent of T within direct strata",
       denominator="none", comparator_at_equal_slack="hybrid mean and trait-resolved Wald tests on the same respondents and assumptions",
       conditional_on=HELD + ["direct question truthful (b=1)"], dgp_builds_in=[], tested_assumption=["NoDesignEffect"],
       search_bounds="n/a", estimator="exact permutation test, 9999 permutations, sum of stratum chi-squares; Holm within the 6 primary tests",
       sampling="with uncertainty", sided="n/a",
       scope="ACCG 2015 respondent files (pandas, not listdata): 2 of 2 waves, directs-first halves, items 1,2,5 primary (6 tests), 3,4 secondary (4 tests, none rejected); placebo splits of the control arms reject at 0.0725 over 400 placebo tests",
       closed_form_attempt="exact conditional test, no asymptotics", source_reproduced="ACCG Placebo Test I reproduced 10 of 10 first (see C5-ADM)",
       script=S_REAL + "; " + S_PLAC)
 ],
 known_check="Closest: Aronow, Coppock, Crawford and Green 2015 (list plus direct question to the same respondents; combined estimator; Placebo Tests I and II use means among admitters and D-by-T balance); Blair and Imai 2012 and Glynn 2013 (joint law of control count and trait identified only under no design effect); Rosenfeld, Imai and Shapiro 2016 and Wolter and Laier 2014 (list and randomized response in separate samples or on different items); Kuhn and Vivyan 2022 partition validation (assumes no design effect); Blair, Imai and Zhou 2015 (randomized response design). Not found: a within-respondent list x known-device design used to identify the within-trait design-effect laws, the eps_hyb formula, or the blindness proposition stated for list-only tests. Earlier ideas: DX3 (design-effect tests blind to common patterns), VAL1/F5-1 (list counts and liars), A1-FACT (cross-randomized lists).",
 ademp=dict(
  aims="Do the hybrid mean, trait-resolved and full tests keep size under a true null and detect design effects the list alone cannot (compensating, within-trait spread, holder deflation), and how fast does power fall with device noise b? Against the idea: size far from 0.05, or power near 0.05 at n <= 4000 even with b=1.",
  data_generating_mechanisms="J=4, T Bernoulli(1/2) (exact half split), R forced response a=(1-b)/2 with b in {1,0.75,0.5} or crosswise p=0.8. D0 null pi=0.3, Y0|Z binomial(4,0.45+0.1Z); D0b sparse null pi=0.1, binomial(4,0.2+0.1Z); D1 compensating (holders down w.p. 0.3, non-holders up w.p. 0.129, E[Y1]=E[Y0]); D2 holder spread f=0.4 (interior holders +-1); D3 holder deflation f=0.3. All build in randomization, no liars, no false confessions and the known device; D0/D0b also build in no design effect. D1-D3 list laws satisfy the Blair-Imai inequalities (checked in closed form).",
  estimands="eps_hyb, Delta_0, Delta_1, DiM bias computed exactly from the DGM (population.json): D1 eps_hyb 0.066, Delta (0.086, -0.086), bias 0; D2 0.030, (0,0), 0; D3 0.033, (0,-0.086), -0.086.",
  methods="Planned: mean (1 df), trait (2 df), full with plug-in covariance, full with 0.5-smoothed covariance; list-only comparator by proof (P3), no Blair-Imai reimplementation. Added after both planned full variants failed size on D0: full with covariance at the null fit (full_null), chosen on null DGMs before reading power. Hypotheses tried: 4 tests x 5 DGMs x 4 devices x 3 n; dropped: plug-in and smoothed full tests (size 0.23 / 0.004 at worst). Real data: ACCG directs-first, b=1, exact permutation for the full test.",
  performance_measures="Rejection rate at 0.05 with MCSE sqrt(p(1-p)/2000) <= 0.011; 2000 replications chosen so size can be read to about +-0.01. Real data: Holm within family; placebo splits of control arms (40 per list-wave, 999 permutations) for the exact test's size on the real count laws."),
 leads=["Optimal b: privacy (one-sided LDP of the device) vs power of the full test at fixed n", "Covariate-cell version of eps_hyb (EI2 superadditivity carries over)", "Spillover from the list arm into R is testable (P(R|T)); ACCG report Placebo Test II rejections for 2 of 5 lists-first items in their main wave", "Respondents in DE-infeasible cells: what model explains them is outside this idea (held-out territory when combined with a design effect)"],
 builds_on=["LE.ei1.r_identified_under_bi", "LE.dx3.invisible_design_effects", "LE.dx3.power", "LE.val1.liars_untestable", "LE.r3.epsmin_exact_form", "PW aronow2015 (prior_work.json key)", "C5-ADM (the admitter stratum of the b=1 case)"]
)

adm = dict(
 id="C5-ADM",
 title="The whole shift-by-one law, not its mean: an exact permutation version of the Aronow-Coppock-Crawford-Green admitter placebo test that sees mean-preserving design effects; on ACCG's own data it flags one list the published test passes",
 tag="extend",
 restatement="In a survey experiment, people who openly admit an attribute are randomly shown a count list either without or with that attribute added. If adding it changes nothing else, the count of a treated admitter is exactly one more than it would have been, so the whole distribution of counts among treated admitters should be the control admitters' distribution shifted up by one. A published check tests only that the average difference is one. Subtracting the arm indicator from each count and permuting arm labels among admitters gives an exact test of the full equality. In simulation the permutation chi-square test keeps its size and detects changes that spread or polarise answers without moving the mean, where the mean test has no power, while losing some power against pure shifts. After reproducing all ten published values of the mean check, the distribution test is run on twenty item-order-wave cells of the original study and its replication; after correction it flags one cell that the mean check passes, and the flag does not replicate.",
 statement="Hold no liars and no false confessions on the list and on the direct question, relax only the design effect, and let the direct question be answered before the list arm can act on it. Then admitters are holders, a treated admitter reports Y1+1, and W=Y-T has law L(Y0|D=1) in control and L(Y1|D=1) in treatment. No design effect among admitters is exactly W independent of T given D=1, testable exactly by permutation; the identified admitter design-effect share is TV(L(W|T=1,D=1), L(W|T=0,D=1)). ACCG's Placebo Test I tests only E[W|T=1,D=1]=E[W|T=0,D=1] and has power equal to size against mean-preserving design effects.",
 formal={"null": "P(Y=y+1|T=1,D=1)=P(Y=y|T=0,D=1) for y=0..J and P(Y=0|T=1,D=1)=0",
         "exactness": "under the null and randomization, (W_i) is exchangeable across arm labels among admitters, so permutation p-values are exact for any statistic",
         "identified_DE": "under the held assumptions the admitter design-effect laws are identified; minimal share of admitters whose control count moved = TV of the two W laws (coupling); mean shift = beta-1",
         "infeasible_cell": "P(Y=0|T=1,D=1)>0 cannot be produced by any design effect under the held assumptions (reported as a count only)"},
 headlines=[
  dict(value="ACCG (2015) Placebo Test I reproduced 10 of 10 (beta, SE, p, n to the published three decimals; main wave, both block orders)",
       estimand="beta = E[Y|T=1,D=1]-E[Y|T=0,D=1] and its Wald p-value for beta=1",
       denominator="none", comparator_at_equal_slack="none: absolute value (published Tables 4 and 7)",
       conditional_on=["ACCG assumptions"], dgp_builds_in=[], tested_assumption=[], search_bounds="n/a",
       estimator="difference in means among admitters, unpooled SE, normal p", sampling="with uncertainty", sided="two-sided",
       scope="ACCG main wave respondent file (pandas, not listdata), complete cases on all columns (n=500 directs first, 514 lists first), 10 of 10 list-order cells",
       closed_form_attempt="n/a (reproduction)", source_reproduced="yes, scripts/real_accg.py", script=S_REAL),
  dict(value="Against a mean-preserving spread among admitters (J=3, interior admitters move +-1 w.p. 0.2 each, TV 0.18) at 300 admitters: permutation chi-square power 0.831 vs ACCG mean test 0.051; against polarisation (f=0.3, TV 0.19) 0.984 vs 0.095; price against a pure downward shift (f=0.2, mean shift -0.20): 0.518 vs 0.632; sizes 0.045-0.051 (chi-square) and 0.045-0.059 (ACCG)",
       estimand="rejection rate of H0: no design effect among direct admitters",
       denominator="none", comparator_at_equal_slack="ACCG Placebo Test I (same null, same admitters, same level 0.05)",
       conditional_on=["randomization", "NoLiars (list and direct)", "NoFalseConfessions (list and direct)"],
       dgp_builds_in=["randomization", "NoLiars", "NoFalseConfessions", "admitter control law = ACCG main-wave list 2 admitter control arm"],
       tested_assumption=["NoDesignEffect"], search_bounds="f in {0.1,0.2,0.3,0.4}; admitters n in {60,150,300}; J in {3,4}",
       estimator="exact permutation chi-square on W x T (500 permutations) vs Wald mean test", sampling="with uncertainty", sided="two-sided",
       scope="simulation, 2000 replications per cell, 2 admitter laws (ACCG lists 2 and 5) x 6 DGMs x 3 sizes; list 5 (J=4) gains are smaller (spread f=0.4: 0.346 vs 0.051)",
       closed_form_attempt="exact size by exchangeability; power simulated", source_reproduced="admitter laws taken from the ACCG file", script=S_ADM),
  dict(value="ACCG 20 admitter cells (5 items x 2 orders x 2 waves): the permutation chi-square test rejects 1 after Holm (nuclear power, main wave, directs first: p=0.0006, Holm 0.012, BH 0.012) where the published mean test passes it (beta=1.054, p=0.568); the ACCG mean test rejects 0 of 20 after Holm (smallest Holm 0.15); the flagged cell does not replicate (replication wave, same order, p=0.16)",
       estimand="exact permutation p-value for W independent of T among admitters",
       denominator="none", comparator_at_equal_slack="ACCG Placebo Test I on the same 20 cells, Holm over 20 within each method",
       conditional_on=["randomization", "NoLiars (list and direct)", "NoFalseConfessions (list and direct)"], dgp_builds_in=[],
       tested_assumption=["NoDesignEffect"], search_bounds="n/a", estimator="exact permutation chi-square, 9999 permutations",
       sampling="with uncertainty", sided="two-sided",
       scope="ACCG 2015 main and replication respondent files (pandas, not listdata), 20 of 20 item-order-wave cells, pre-specified; lists-first cells condition on a direct answer given after the list (flagged); placebo splits of admitter control arms reject at 0.0425 over 400 tests",
       closed_form_attempt="exact conditional test", source_reproduced="Placebo Test I values reproduced 10 of 10 before this run",
       script=S_REAL + "; " + S_PLAC)
 ],
 known_check="Closest: Aronow, Coppock, Crawford and Green 2015 Placebo Test I (mean only; reproduced exactly here) and the list package's combinedListDirect placebo tests (means). Distribution-level two-sample permutation tests are textbook; the list-specific content is the shift-by-one null among admitters, the identified admitter design-effect share, and the demonstration that the published test is blind to mean-preserving design effects. Related earlier work: EST3 (admitter calibration), A3-1 (known truth pins mean shift, not spread), LE.dx3 (blind design-effect tests).",
 ademp=dict(
  aims="Does a distribution-level admitter test keep exact size and gain power over ACCG's mean test against design effects that keep the mean, and what does it lose against pure shifts? Against the idea: no gain at ACCG-sized admitter groups, or a large loss against shifts.",
  data_generating_mechanisms="Admitter control-count law = empirical ACCG main-wave admitter control arm of list 2 (J=3) or list 5 (J=4); treated admitters report Y1+1 with Y1 drawn by kernel: S0 none (null; builds in no design effect), S1 spread f in {0.2,0.4}, S2 shift down f in {0.1,0.2}, S3 polarisation f=0.3. All build in randomization, no liars, no false confessions. Admitter n in {60,150,300}, half treated.",
  estimands="TV between L(Y1|D=1) and L(Y0|D=1) and mean shift, exact from the kernels (population.json).",
  methods="ACCG Wald mean test (reproduced 10/10), permutation mean, permutation chi-square, permutation KS; 500 permutations in simulation, 9999 on real data. Hypotheses tried: 4 tests x 6 DGMs x 2 laws x 3 n; none dropped. Real data: 20 cells pre-specified (ACCG's own split by order) with Holm and BH within method.",
  performance_measures="Rejection rate at 0.05 with MCSE (2000 replications, MCSE <= 0.011); permutation and KS tests are conservative by discreteness (0.026-0.043)."),
 leads=["Valid lower confidence bound for the admitter design-effect share TV (plug-in TV is biased up: 0.03-0.46 on real cells)", "Same test inside the non-admitter stratum is a placebo-list test only if the direct question is truthful (C5-HYB)"],
 builds_on=["PW aronow2015 (prior_work.json key)", "LE.est3.admitter_calibration_point", "LE.r3.truth_mean_shift", "LE.dx3.invisible_design_effects", "C5-HYB"]
)
json.dump({"ideas": [hyb, adm]}, open(R + "ideas.json", "w"), indent=1)
