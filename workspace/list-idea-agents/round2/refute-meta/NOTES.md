# Refuter notes: EXP2 (bias-aware meta-analysis of BCM 2020 sensitivity bias)

Files: `r1_check.py` (numpy/scipy; reads ../expand/downloads/bcm2020/bcm_appendixG.csv as data), `r1_output.txt`, `r1_results.json`.

## Verdict: holds with caveats (the math holds but the method is known; two of the headline numbers are wrong)

## 1. Data
- I checked G.1 (vote buying) and G.6 (turnout) cell by cell against BCM's appendix PDF (author site, read with the fetch tool). Every cell matches the CSV.
- **The sign convention is right.** BCM's theory section defines delta = direct prevalence minus true prevalence. Their empirical measure is direct minus list, so negative means under-reporting. EXP2 uses S = direct - list, which is the same. (One sentence in BCM's text says "list minus direct", but the computation and Table 4 use direct minus list.)
- **BCM's estimator is Bayesian, not DerSimonian-Laird.** They fit a normal-normal model in Stan with flat priors on mu and tau; the errata talks about "credible intervals". I reproduced their model with a grid posterior:
  - vote buying: -0.083, 95% interval [-0.132, -0.036]; BCM report [-0.13, -0.04], and the errata gives the upper end as -3.7 pp;
  - turnout: 0.068, posterior sd 0.039, 95% interval [-0.014, 0.143]; BCM report 0.07 (0.04) and [-0.01, 0.14].
  
  EXP2's DL standard error for turnout (0.033) is too small. It is not BCM's.
- **Apparent duplicates in BCM G.1.** Kiewiet de Jonge (2015) rows 10 and 12 are identical to Gonzalez-Ocantos et al. (2012) row 5 and (2015) row 6: same direct estimate, list estimate, both SEs and N, to three decimals. Kiewiet de Jonge re-analyses the Gonzalez-Ocantos surveys. Both duplicated rows have large S (-0.22 and -0.18).
  - Dropping them (k = 17) moves the vote-buying mean from -0.083 to -0.070 (REML -0.071, Bayes -0.071).
  - Kramon rows 17 and 18 share one sample, and so do Bottkjaer rows 1 and 2, so their errors are correlated. Nobody models that correlation.

## 2. Breakdown eta* (one-sided, 5%), by estimator

| domain | EXP2 (DL) | REML | REML with HK t | Bayes (BCM's model) | dedup, DL / Bayes |
|---|---|---|---|---|---|
| vote buying | 4.65 pp | 4.62 | 4.43 | 4.42 | **3.36 / 3.08** |
| turnout | 1.41 pp | 1.50 | 1.07 | **0.26** | same |
| religious | 0 | 0 | 0 | 0 | 0 |

- Turnout's "1.4 pp" depends on the estimator. Under BCM's own model it is about 0.3 pp. At BCM's two-sided 95% level, the pooled turnout bias is not distinguishable from zero even with eta = 0.
- Vote buying is about 3 pp once the duplicates are removed, not 4.7 pp.

## 3. Math
- **mu +- eta is sharp.** The target is any convex weighting of study-level true S: the RE weights, or the mean of the superpopulation of studies. The m_k are free in [-eta, eta], so the extremes m_k = +-eta are attained. The weights are data-dependent but still convex, so the bound holds.
- **The bound is trivial.** It is the standard "common additive bias of at most B shifts the pooled mean by at most B" (Turner et al. 2009; Mathur and VanderWeele 2020; Manski 2019). Their mu +- (eta + 1.96 se) CI is also conservative. The Armstrong-Kolesar bias-aware critical value at eta/se = 1 is 2.65 rather than 2.96, and that conservatism is why EXP2's eta = 0.02 intervals show coverage of 0.97 to 1.00.
- **Bias in the difference in means.** The DiM bias equals the mean shift in the control-item count plus the effect of liars and floor/ceiling responses (liars push it down) plus measurement error. So "eta" is the total list bias, not only the design effect. It also absorbs mismatches between the direct question and the list item: wording, nonresponse, order (BCM name these assumptions).
- **Signs.** S_true = S_obs + m. In under-reporting domains (S < 0), deflation (m < 0, from liars or ceiling) only deepens the bias, so "deflation never erases vote buying" is correct. It is also **the uninformative half**: the documented threat to a low-prevalence item is *inflation*. Shares needed to erase the sign:
  - uniform careless responding inflates the DiM by r(0.5 - pi); erasing vote buying's sign at eta* = 4.7 pp needs r of about 13% (at pi = 0.15);
  - top-biased error (Ahlquist 2018; Blair, Chou and Imai 2019) needs only about 1.6% of treated respondents at the ceiling; after deduplication (3.1 pp), about 9% uniform or about 1.1% top-biased.
  
  For turnout (pi about 0.7), uniform careless responding *deflates* the list, which inflates S, so careless responding exaggerates sensitivity bias in both domains. Erasing turnout needs r of 1.3 to 7%. Caveat: careless answers to the direct question partly cancel the uniform case, but not the top-biased case.
- **"2 of 31 lists identify a nonzero mean design effect".** Those are exactly the 2 lists with a negative DiM (AMJ14_1 at -0.041, AMJ14_2 at -0.012). That follows from pi >= 0, which gives m <= DiM. The figures are in-sample point values with no sampling noise, and AMJ14's DiM is not significantly negative. Structurally, a single list can only ever reveal *deflation*, never the inflation that matters for low-prevalence domains.
- **The coverage simulation is trivial.** The closed form, coverage = Phi(1.96 - b/se) - Phi(-1.96 - b/se) with se proportional to 1/sqrt(K), gives 0.91, 0.82, 0.52 and 0.09 at K = 10, 30, 100 and 300. EXP2's simulation gave 0.89, 0.81, 0.51 and 0.10. This is Egger et al. (1998): spurious precision.

## 4. Prior work
- **Bias-adjusted meta-analysis:**
  - Turner et al. 2009 (JRSS-A, additive bias distributions);
  - Thompson et al. 2011;
  - Greenland 2005;
  - Mathur and VanderWeele 2020 (JASA; heterogeneous bias with mean mu_B and variance; common-bias case);
  - Mathur 2022 / `multibiasmeta` ("how severe would internal bias have to be to attenuate to the null", which is exactly a breakdown eta*);
  - Manski 2019 (NBER w25504; meta-analysis with study bounds and a bounded maximum difference);
  - Diemer, Zuccolo and Swanson 2023 (pooling partially identified bounds).
  
  The device is known.
- **List and indirect-question meta-analyses:**
  - BCM 2020 discuss the threat in words: "if these assumptions are violated ... the difference can no longer be considered an estimate of sensitivity bias"; 160 of 166 lists pass the Blair-Imai test; publication bias may hide failures. They do no quantitative sensitivity analysis.
  - Ehler, Wolter and Junkermann 2021 (POQ 85(1)) and Li and Van den Noortgate 2022 (SMR 51(2)) assume "more is better". Neither does a bias sensitivity analysis, from their abstracts.
  - Höglinger and Diekmann 2017 and Höglinger and Jann 2018 criticise "more is better" because of false positives. That is the conceptual core of EXP2's threat, already stated for RRT and crosswise designs.
  - A quantitative breakdown analysis of BCM's domains was not found in a short search.

## 5. What is genuinely new, and how a paper would claim it
- **New, and a small applied note:**
  1. Domain-by-domain sign-breakdown values for the field's main synthesis, computed with BCM's own estimator and with the duplicates removed: vote buying about 3 pp, turnout about 0.3 pp, religious 0.
  2. Matching the threat to each domain's direction and prevalence. Careless or top-biased responding moves the list toward 0.5 or the ceiling. That *mimics* sensitivity bias for low-prevalence under-reported items and for high-prevalence over-reported items, and 1 to 13% careless respondents is enough to erase the sign.
  3. The structural point that single-list tests can detect only deflation.
  4. The duplicate rows in BCM G.1.
- **Not new:** mu +- eta, "does not shrink with K", the coverage collapse, and the breakdown/E-value idea.
- **How to claim it:** "We apply bias-sensitivity analysis (Mathur 2022; Manski 2019) to BCM 2020 and show which domain conclusions survive realistic, mechanism-signed list biases." Use the full replication file (264 rows, with directions) and BCM's Stan model. Do not present the bound as a method.
