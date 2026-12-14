# b3 notes (round 4): group testing, information/decision limits, design

## ADEMP plan for B3-2 (written before running scripts/factorial_mc.py)

- Aims: does the factorial (weighing) list for two sensitive items deliver the closed-form variance gain over the
  Blair-Imai multi-item design at equal n, with valid coverage, and what does a design effect confined to the
  both-items cell do to it? Against the idea: a gain well below the closed form, undercoverage, or an additivity
  check with no power against an AB-cell design effect.
- DGMs: J = 3, control count law = KCG97 control arm; Gaussian copula with corr(Y0,Z_A) .2, corr(Y0,Z_B) .1,
  corr(Z_A,Z_B) .3. DGM1 pi = (.25, .10), no design effect in any arm, no liars, no false confessions.
  DGM2 null pi = (0, 0). DGM3 = DGM1 plus a design effect only in the AB cell (10% of AB respondents with Y0 >= 1
  drop one control item; no liars, no false confessions). n = 1800 total.
- Estimands: pi_A, pi_B (set exactly by the DGM).
- Methods: standard equal thirds (DiM); standard at the optimal allocation (computed from the population cell
  variances); factorial equal quarters (main-effect contrast); interaction contrast Wald test. Nothing else planned.
- Performance: bias (MCSE), empirical SE, Wald 95% coverage (MCSE about 0.004 at 3000 reps), variance ratios,
  interaction-test rejection. 3000 reps per DGM: coverage MCSE under 0.5 points, enough to see a 1-2 point miss.
- Real data: the three studies among the 31 datasets whose two lists share a control arm (AALL, KCG97, MPY14),
  chosen because they are the only K = 2 designs available; and all 31 datasets for the K = 1 allocation check.

## What I tried, in order

1. Read BRIEF.md, briefs/idea_agent.md, the schema, lint, seed (known_results, earlier_ideas, prior_work, the
   design-relevant records). Nothing outside round4/ was opened; web/OpenAlex only for papers.
2. First candidate (dropped as known): "the difference in means is the efficient estimator; ML gains come only from
   model restrictions" via Le Cam / semiparametric efficiency. The model is saturated (2J+1 free type shares = 2J+1
   observed cell probabilities), so the bound is the DiM variance. Seed record le-W2300531665 (Kuha and Jackson 2014,
   R2) already proves saturated ML = DiM, so this is known; kept only as the K = 1 baseline inside B3-2.
3. Second candidate: weighing / factorial lists for K sensitive items (B3-2). Literature check found block total
   response (Raghavarao and Federer 1978/1979: BIB designs read as spring-balance weighing designs, several
   sensitive questions, least squares). The core design is therefore known; I kept the idea for the list-specific
   comparison (shared-control multi-item list at equal n and optimal allocations, real heteroskedastic gains,
   cost of the extra assumption) and tagged it import with the known work stated plainly.
4. Group-testing view (B3-1): the treated count is an additive pool; a group test is the OR of the pool. Asked which
   aggregation rules identify prevalence without assuming the control items independent of the trait. Proved the
   potential characterization and the revelation corollary; checked it on all 65,536 channels with J = 2 and a
   four-letter report. Then priced non-revelation: top merge W = P(Y0 = J), OR W = 1 - P(Y0 = 0), and found (by
   LP over all set partitions on the real data) that the cyclic floor-ceiling merge is cheaper in 9 of 31
   datasets; derived the kernel direction 1_[u,J] that gives a general lower bound, and the frontier
   W >= exp(-J eps), proved for three channels and searched adversarially for J = 2, 3, 4.

## Dropped hypotheses (also in ademp.methods)
- W >= exp(-eps) for every non-revealing channel: false for J >= 2 (exploratory unstamped search,
  scripts/explore_frontier_unstamped.py; output was printed only: e.g. J = 2, eps <= 1, smallest width 0.168).
- Top merge is the cheapest way to reveal nobody: false on 9 of 31 datasets (cyclic merge cheaper).
- Closed-form width (sum over adjacent merged pairs) exact for every partition: exact only for contiguous ones.
- Factorial gain equals (1+sqrt K)^2/4 on real data: smaller (1.13-1.34), the both-items cell is noisier.
- Factorial lowers holder ceiling exposure: not shown without assuming independence; dropped from headlines.
- Lists made only of sensitive items: Bernoulli inclusion turns some lists into direct questions; dropped.
- The additivity (interaction) check protects the factorial: weak, 23% power at a 10% AB-cell deflation, n = 1800.

## Held-out question
B3-1 and B3-2 keep no design effect, no liars and no false confessions, except DGM3 of B3-2, which relaxes the
design effect (in the both-items cell only) and keeps no liars and no false confessions, with no misreporting of
the sensitive items. I noticed that a cross-item effect in which one sensitive item changes the answer to another
would be a liar-type change combined with a design effect, so I did not model it and stopped that line.
B3-1 notes that the top-merge design looks the same in the data as ceiling liars with no design effect; this is a
liars-only statement and relaxes nothing else.

## Runs (results/)
- 20261213T202023174414Z-bcb34810 channels.py (final; parts A-D, frontier, bootstrap). Cited in ideas.json.
- 20261213T200723735265Z-5cf6060f channels.py, earlier version (parts A-B only; same numbers for A-B). Its script hash
  no longer matches because the script was extended afterwards; superseded.
- 20261213T201403005361Z-20ba665c channels.py, crashed in the frontier search (LP infeasible at an extreme law);
  fixed by skipping such points; superseded.
- 20261213T201455594216Z-cea50e2d factorial.py.  20261213T201542946967Z-7143e62e factorial_mc.py (ADEMP above).

## Literature seen (closest)
- Group testing applied to list experiments or item counts: none found (OpenAlex keyword and semantic search, web).
- Raghavarao and Federer 1978/1979 block total response; Nandy, Marcovitz and Sinha 2016; SSCA 2017 refinements.
- Yu, Tian and Tang 2008 (triangular/crosswise); Groenitz 2014 (diagonal model, modular channel with known law);
  Tan, Tian and Tang 2009 (nonrandomized response); all identify through an innocuous variable of known law
  independent of the trait.
- Kuha and Jackson 2014 (saturated ML = DiM); Blair and Imai 2012 (ceiling liar bounds; multi-item design);
  Tian et al. 2014 and seed le-W2803663273 (allocation, Poisson ICT); Glynn 2013; Quatember 2023.
- arXiv 2009.01430 (multiple response technique): cites block total response; no channel characterization.
- Seed known results most related: LE.priv3.geometric_optimum, LE.est4.both_items_moment,
  LE.r3.factorial_joint_identified.

## Things I would have wanted
- The full text of Raghavarao and Federer 1979 (only the 1978 Cornell report was readable) to check whether they
  compare against a design with an unknown control-sum zero.
- Microdata with both sensitive items in one list, to estimate the both-items cell variance instead of bounding it.

## Possible memory note for the main session
None about the user; all facts above are from the files in round4/ and public papers.
