"""Computational checks of Props 1-3 (NOTES.md): reduced form = engine LP; taut-string eps_min = LP;
KS-gap form is a lower bound and not always equal (counterexample); monotonicity of eps_min, b(c), L, U in
(l, u, DiM)."""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer, runstamp

SEED = 3
NCASE = 1500
if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    BI = [L.NoLiars(), L.NoFalseConfessions()]
    with runstamp.Run(__file__, data=[LISTS], seed=SEED, root=RESULTS) as run:
        worst = dict(reduced_vs_engine=0.0, greedy_vs_engine=0.0)
        ks_lower_viol, ks_neq, cex = 0, 0, None
        mono_viol = 0
        for t in range(NCASE):
            J = int(rng.integers(1, 6))
            q0 = rng.dirichlet(np.ones(J + 1) * rng.uniform(.2, 3)); q1 = rng.dirichlet(np.ones(J + 2) * rng.uniform(.2, 3))
            d = L.ListData(J, q0, q1)
            em = L.min_design_effect(d)
            worst["greedy_vs_engine"] = max(worst["greedy_vs_engine"], abs(em - infer.eps_min_fast(d.q0, d.q1)))
            ks = epsmin_closed(d.q0, d.q1)
            if ks > em + 1e-9: ks_lower_viol += 1
            if abs(ks - em) > 1e-9:
                ks_neq += 1
                if cex is None or J < cex["J"]:
                    cex = dict(J=J, q0=d.q0.tolist(), q1=d.q1.tolist(), eps_min=em, ks=ks)
            eps = em + rng.uniform(0, .1); c = rng.uniform(0, .5)
            a = L.bounds(d, BI + [L.DesignEffectTV(eps)])
            g, _ = infer.reduced(d.q0, 1, d.q1, 1)
            l, u, dim = g[:J], g[J:2 * J], g[2 * J]
            lo, hi = infer.band_lp(l, u, dim, "pi_min", eps=eps), infer.band_lp(l, u, dim, "pi_max", eps=eps)
            worst["reduced_vs_engine"] = max(worst["reduced_vs_engine"], abs(a.lower - lo), abs(a.upper - hi))
            bb = L.breakdown_design_effect(d, BI, c); b2 = infer.band_lp(l, u, dim, "pv", c=c)
            if bb is not None:
                worst["reduced_vs_engine"] = max(worst["reduced_vs_engine"], abs(bb - b2))
            # monotonicity: widen the band and lower DiM -> eps_min, b, L must not increase; U (DiM raised) not fall
            s = rng.uniform(0, .05, 2 * J + 1)
            l2, u2 = l - s[:J], u + s[J:2 * J]
            e2 = infer.eps_min_greedy(l2, u2)
            b3 = infer.band_lp(l2, u2, dim - s[-1], "pv", c=c)
            lo2 = infer.band_lp(l2, u2, dim - s[-1], "pi_min", eps=eps)
            hi2 = infer.band_lp(l2, u2, dim + s[-1], "pi_max", eps=eps)
            if e2 > em + 1e-9 or (b2 is not None and b3 is not None and b3 > b2 + 1e-9) or (b2 is not None and b3 is None) \
                    or lo2 > lo + 1e-9 or hi2 < hi - 1e-9:
                mono_viol += 1
        real = []
        for k in D.datasets():
            n0, n1 = engine_counts(k); q0, q1 = n0 / n0.sum(), n1 / n1.sum()
            real.append(abs(epsmin_closed(q0, q1) - infer.eps_min_fast(q0, q1)) < 1e-12)
        out = dict(ncase=NCASE, worst=worst, ks_exceeds_exact=ks_lower_viol, ks_differs=ks_neq,
                   ks_counterexample=cex, monotonicity_violations=mono_viol,
                   ks_equals_exact_on_real=int(sum(real)), n_real=len(real))
        run.save("props.json", out)
        print(run.stamp); print(out)
