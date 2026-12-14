# Round 3 second check (rerun), 2026-12-13

Own code only (work/). Inputs read: sandbox listlp.py, lists.json, listdata.py, runstamp.py; Blair and Imai 2012
(PA 20(1), sec. 3.1, appendix A.2) via the Cambridge PDF; list package ict.test source on rdrr.io for the GMS rule.
Every min_design_effect call passes NoLiars() and NoFalseConfessions(); no bound with design effect and liars relaxed together.

- C1 confirmed. KCG97_1: 0.0439 (min family p 0.0219 = paper's 0.022); RIS16 0.0029. Matching implementation = list-package
  GMS rule (drop pi_k if sqrt(n) pi_k / sd(pi vector across cut points) > sqrt(log n)); it also reproduces the paper's 0.394
  (KCG97_2). Per-moment Andrews-Soares selection or no selection: KCG97_1 0.153 (claim said 0.16), RIS16 0.0068 / 0.020.
- C2 confirmed: 2 of 31 reject (KCG97_1, RIS16) with that rule; 1 (RIS16) with per-moment selection.
- C3 confirmed. Example: LP 0.4236, max(0,a,b,a+b) 0.3982. Random search: 0 mismatches at J=2,3; 44/3000 at J=4, 181/3000 at J=5.
  Exact closed form (0/12000 mismatches): with l_y = F1(y)-F0(y), u_y = F1(y+1)-F0(y), y=0..J-1,
  eps_min = max(0, max over alternating up/down index sequences s1<...<sm of sum_up l_s - sum_down u_s)
  = half the variation of the taut path from 0 through [l_y,u_y] back to 0. As l_{y+1} <= u_y, three alternations need J >= 4.
- C4 not confirmed as stated. Null E[sum] = 0.161 plug-in, 0.136 basic bootstrap, ~0.001 for valid sup-norm 50% bands.
  Observed sums 0.213, 0.194, 0 respectively; none is in the null's upper tail (P 0.16, 0.14, 1). I cannot reproduce 0.051.
  The qualitative conclusion holds like-for-like, but 0.051 vs 0.12-0.13 compares different estimators unless one
  estimator yields both.
- C5 confirmed: eps*(0.653) = 0.0590, eps_min = 0.0306; bootstrap share 0.982 / 0.983 (two seeds, B=1000).

Files: results.json; c1_out.json, c2_out.json, c3_out.json, c4_out.json, c5_out*.json; work/*.py, work/c4_log.txt.
