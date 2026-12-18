# ADEMP plan (write before simulating; Morris, White and Crowther 2019)

- Idea id:            Stamp of the run that follows:
- **Aims**: the question the simulation answers, in one sentence. What result would count against the idea?
- **Data-generating mechanisms**: each DGM, its parameters and ranges, and the assumptions it satisfies by
  construction (copy into the headline's `dgp_builds_in`). At least one DGM must violate the assumption the idea
  is about, and at least one must be a null where the effect is zero.
- **Estimands**: the population quantity for each DGM, computed exactly (engine or closed form), not simulated.
- **Methods**: every method compared, including the best existing one at equal slack; every hypothesis or
  variant you will try, listed now; anything added later is marked as added.
- **Performance measures**: bias, coverage, width, rejection rate, with Monte Carlo standard errors; number of
  repetitions and why it is enough.
- Real data: which datasets (`listdata.datasets()`), chosen how, before looking at results.
