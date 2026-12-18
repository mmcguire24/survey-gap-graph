# Round 6 re-run, folder B (claims C7-C12), 2026-12-18

Method: each number recomputed from the claim statement plus d3/d4 NOTES.md and ideas.json for model definitions, with own
code in scripts/ (c7.py ... c12.py, c9b.py). Claimed values in claims.json were looked at only after my numbers were in; no
refute/ script was opened. Held-out rule: C7-C9 (misreporting of the sensitive item) keep control items truthful and identical
across arms; C10-C12 (intervention may move control items) keep no liars / no false confessions. Never both.

| id | my value | claimed | status |
|----|----------|---------|--------|
| C7 | Cov(T,R)/Var(R) = 0.5 exactly; truthful IC at theta=0.1 with off-path belief 1 | 0.5 | confirmed |
| C8 | median D+ 0.4978, median D+(J+1) 2.424 (range 1.55-4.94) | [0.4978, 2.424] | confirmed |
| C9 | binomial lower in 17/18, 20 starts each (exception pi=.4,J=3,tmax=.25: 0.5710 vs 0.5593) | 17/18 | confirmed |
| C10 | max rel. error 4.7e-14 (P1=P0), 2.7e-14 (equal means), 800 interior points | 3.57e-09 | confirmed (smaller error = exact vs numeric derivatives) |
| C11 | k = 0.99777, relative reduction 0.002235 | 0.00223 | confirmed |
| C12 | balanced 3.496/2.951/3.859; Neyman 3.478/2.855/3.858 | same | confirmed |

Notes worth keeping
- C7: IC there rests entirely on the off-path belief: at theta=0.1 truthfulness needs mu(1) >= 0.9. Under a belief of 0.5 it
  fails. The failing step in D3's Corollary 3 is "deviations land on path", which needs C independent of T.
- C9: damped fixed-point iteration with damping 0.5 cycles in several tmax=0.25 configurations (residuals 0.3-0.7; counting
  those runs gives 15/18). With damping 0.02 every start converges (resid < 1e-9) to one fixed point per design, giving 17/18.
  Uniqueness is only seen across 20 starts, not proved.
- C10: constrained-model (Aitchison-Silvey) bound with A2 imposed either as equal control-list means or P1=P0. Without A2 the
  bound is strictly larger (min relative excess 0.25%), as expected.
- C11: the closed form A^2/n is beaten by shrinkage only because p in [0,1] bounds tau; gain 0.22%. If cell variances are
  allowed to depend on p (Var C = .96, equal allocation), the worst case is at p0=p1=.5 (tau=0) and the gain of optimal
  shrinkage rises to 4.3% (k=0.978). Theorem 2(i)'s "bounded bias => tau_lambda" holds only for an unbounded parameter space.
- C8/C12: no control cell is empty in any of the 31 datasets; SDs are population (ddof=0) SDs of the pmfs.
