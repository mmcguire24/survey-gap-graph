"""E3c. Population-level checks of the breakoff bounds on DGPs that do and do not satisfy their assumptions.
J = 4 controls p = (.2,.5,.6,.8), pi = .3, z independent of controls; 1:1 assignment so the analyst sets
r = 1 - P(finish | treated) / P(finish | control) from arm sizes. LP: no design effect, no liars, monotone breakoff
with share exactly r (leaver types free). Truths: prevalence among treated finishers' population (always-responders)
and in everyone."""
import numpy as np, json, itertools, xlp
L = xlp.L
J, p, pi = 4, np.array([.2, .5, .6, .8]), 0.3

def dgp(stay0, stay1):
    """stay0(y0, z), stay1(y0, z): finishing probabilities in control / treatment."""
    q0, q1 = np.zeros(J + 1), np.zeros(J + 2)
    P0 = P1 = 0.0; zs1 = 0.0; zall = 0.0
    for bits in range(2 ** J):
        x = np.array([(bits >> i) & 1 for i in range(J)])
        pr = np.prod(np.where(x, p, 1 - p)); y0 = int(x.sum())
        for z, pz in ((0, 1 - pi), (1, pi)):
            w = pr * pz
            s0, s1 = stay0(y0, z), stay1(y0, z)
            q0[y0] += w * s0; q1[y0 + z] += w * s1
            P0 += w * s0; P1 += w * s1; zs1 += w * s1 * z; zall += w * z
    return q0 / P0, q1 / P1, 1 - P1 / P0, zs1 / P1, zall

scen = {
  "A holders break off when treated (8%), monotone": (lambda y, z: 1.0, lambda y, z: 1 - .08 * z),
  "B count-driven treated breakoff, monotone": (lambda y, z: 1.0, lambda y, z: 1 - .02 * (y + z)),
  "C non-monotone: control loses 4% of y0=J, treated holders 8%": (lambda y, z: 1 - .04 * (y == J), lambda y, z: 1 - .08 * z),
  "D non-monotone: control loses 5% of non-holders, treated 5% of holders": (lambda y, z: 1 - .05 * (1 - z), lambda y, z: 1 - .05 * z),
}
res = {}
for name, (s0, s1) in scen.items():
    q0, q1, r, pis, piall = dgp(s0, s1)
    d = L.ListData(J, q0, q1, True)
    dim = float(np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0)
    rr = max(r, 0.0)
    m = xlp.build(d, eps=None, liar=None, nofc=True, attr_exact=rr)
    zs = m.vec(((m.z_t == 1) & (m.s == 1)).astype(float)) / (1 - rr)
    lo, _ = m.solve(zs); hi = m.solve(zs, maximize=True)[0] if lo is not None else None
    lo2, hi2 = (xlp.bounds(d, eps=None, liar=None, attr_exact=rr) or (None, None))
    em = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
    res[name] = dict(r_from_arm_sizes=r, DiM=dim, truth_stayers=pis, truth_all=piall, eps_min_ignoring_breakoff=em,
                     lp_stayers=(lo, hi), lp_all=(lo2, hi2),
                     covers_stayers=None if lo is None else bool(lo - 1e-9 <= pis <= hi + 1e-9),
                     covers_all=None if lo2 is None else bool(lo2 - 1e-9 <= piall <= hi2 + 1e-9))
    print(f"{name}\n   r={r:.4f} DiM={dim:.3f} truth stayers={pis:.3f} all={piall:.3f} eps_min(ignoring breakoff)={em:.4f}"
          f"\n   LP stayers={res[name]['lp_stayers']} covers={res[name]['covers_stayers']}  LP all={res[name]['lp_all']} covers={res[name]['covers_all']}")
json.dump(res, open("e3c_results.json", "w"), indent=1, default=float)
