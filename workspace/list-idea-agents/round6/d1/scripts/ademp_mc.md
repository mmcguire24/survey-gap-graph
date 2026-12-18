# ADEMP plan (d1-2 calibration sandwich), written before check_mc.py was run
- Aims: does the ML estimator that uses independence of control count X and trait T reach the efficient information
  I_unk(pi, lam) in samples of realistic size, and what happens when independence fails? Counts against the idea: n*Var(ML)
  far above 1/I_unk at n=2000, or the bound being relied on where independence fails without warning.
- DGMs (each 400 reps, n=2000, lam=0.5, J=4, f geometric r=0.5):
  D0 null pi=0 (independence holds); D1 pi=0.2 independence holds;
  D2 pi=0.2, X depends on T (holders' control count geometric r=0.8, non-holders r=0.5): violates X indep T.
  All DGMs build in no design effect and truthful answers (the held-out rule keeps both).
- Estimands: pi (exact, set by DGM).
- Methods: ML under X indep T with f unknown (EM on counts); difference in means (DiM). Variants fixed now; none added.
- Performance: bias, n*Var vs 1/I_unk (efficient) and 1/I_DiM, MC SEs. 400 reps gives about 7% MC error on variance.
- Fix before final run: first run (stamp 20261218T181241849282Z-6dea4109) drew the D2 control arm from fA only, which is a design effect, not dependence; superseded.
