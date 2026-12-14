# ADEMP plan (written before simulating; Morris, White and Crowther 2019)

- Idea id: A2-1 (confidence bounds for the minimum design-effect share eps_min). Stamp: see results/ (sim_epsmin.py).
- **Aims**: does the plug-in eps_min (and a naive bootstrap of it) misstate the evidence for a design effect at
  the real lists' own sample sizes, and does the band-widening lower confidence bound (LCB) hold its level while
  keeping power? Counts against the idea: widen LCB coverage below 0.95 - 2 MCSE on any null DGM, or widen no
  more powerful than the projection LCB / not less biased than plug-in.
- **Data-generating mechanisms** (one per dataset in listdata.datasets(), 31; arms multinomial, independent):
  - N (null): q0 = the list's control shares; P(z=1|y0=y) = clipped plug-in Blair-Imai ratio; treated = y0 + z.
    Builds in: NoDesignEffect, NoLiars, NoFalseConfessions. True eps_min = 0. Boundary cases (some P(z|y0) at 0
    or 1) are kept on purpose: they are the least favourable nulls.
  - F2, F5 (violations): treated arm = (1-e) N-treated + e * point mass at count 0 (floor-shaped answers, the
    shape real violations take, LE.priv2.floor_shaped_violations), e = 0.02, 0.05. Violates no_design_effect. [Clarified before A2-2 ran: the floor share are
    non-holders drawn with the control distribution, so NoLiars holds and true pi = (1 - e) pi_N; the observed
    shares, and so every A2-1 number, are unchanged.]
    True eps_min computed exactly (taut-string closed form, checked against the engine LP).
  - Sample sizes: each list's own (n0, n1) and 4x.
- **Estimands**: eps_min(q0, q1), the share of respondents (denominator: respondents) whose control answer must
  differ between arms, computed exactly from the population shares.
- **Methods** (all listed before running):
  1. plugin: eps_min at the sample shares (engine practice; PM.null_eps_min).
  2. boot_pct: naive multinomial bootstrap (B = 200), 5% quantile as LCB.
  3. widen: band widened by a simultaneous one-sided max-t critical value (2J contrasts, Gaussian with plug-in
     multinomial covariance, 0.5 pseudo-count in variances), eps_min of the widened band (Prop. 1).
  4. project: min of eps_min over a simultaneous two-sided max-t box for (F0, F1) (generic projection).
  Hypotheses: H1 plugin > 0 on more than 5% of null samples; H2 boot_pct LCB > 0 on more than 5% of null
  samples; H3 widen coverage >= 0.95 on every DGM; H4 widen more powerful than project; H5 plug-in rule
  "eps_min > 0.02" (a cut used in earlier rounds) fires on more than 5% of null samples.
- **Performance measures**: coverage P(LCB <= eps_min) with MCSE sqrt(p(1-p)/R); rejection rate P(LCB > 0);
  bias and RMSE of plugin; mean LCB. R = 1000 repetitions per DGM x n: MCSE of a 0.95 coverage is 0.007.
- **Real data**: all 31 datasets of listdata.datasets() (chosen by the loader, before looking at results):
  plugin, widen LCB, project LCB, boot_pct LCB; plus artefact_check placebo splits (control arm split in two)
  as a real-data null: rate at which each rule fires.
