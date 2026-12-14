import sys, json
import numpy as np
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/rerun/work")
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/sandbox/bounds")
import listlp as L
from epsforms import own_lp, cf_ab, cf_taut, cf_dp, cf_alt
q0 = np.array([0.414, 0.0648, 0.1533, 0.2222, 0.1457]); q1 = np.array([0.161, 0.0413, 0.2435, 0.0044, 0.0059, 0.5439])
print("sums", q0.sum(), q1.sum())
d = L.ListData(4, q0, q1, True, "ex")
lp = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
print("example: listlp", lp, "own LP", own_lp(d.q0, d.q1), "cf_ab", cf_ab(d.q0, d.q1), "taut", cf_taut(d.q0, d.q1), "dp", cf_dp(d.q0, d.q1))
rng = np.random.default_rng(7)
out = {"example": dict(listlp=lp, own=own_lp(d.q0, d.q1), cf_ab=cf_ab(d.q0, d.q1)[0], taut=cf_taut(d.q0, d.q1))}
stats = {}
for J in range(2, 6):
    nab = ntaut = ndp = 0; nalt_ = 0; maxgap = 0; worst = None; N = 0; nlistlp = 0
    for it in range(3000):
        mode = it % 3
        if mode == 0:
            a0 = rng.dirichlet(np.ones(J + 1)); a1 = rng.dirichlet(np.ones(J + 2))
        else:
            # near the null: no-design-effect model plus noise
            pz = rng.dirichlet(np.ones(2 * (J + 1)) * 0.7).reshape(J + 1, 2)
            a0 = pz.sum(1); a1 = np.zeros(J + 2); a1[:J + 1] += pz[:, 0]; a1[1:] += pz[:, 1]
            s = 0.02 if mode == 1 else 0.08
            a0 = rng.dirichlet(a0 / s * 0 + a0 * (1 / s) + 1e-3); a1 = rng.dirichlet(a1 * (1 / s) + 1e-3)
        e_own = own_lp(a0, a1); e_ab = cf_ab(a0, a1)[0]; e_t = cf_taut(a0, a1); e_dp = cf_dp(a0, a1); e_alt = cf_alt(a0, a1); nalt_ += abs(e_alt - e_own) > 1e-7
        if it % 10 == 0:
            e_L = L.min_design_effect(L.ListData(J, a0, a1, True, ""), [L.NoLiars(), L.NoFalseConfessions()])
            nlistlp += abs(e_L - e_own) > 1e-7
        N += 1
        nab += abs(e_ab - e_own) > 1e-7; ntaut += abs(e_t - e_own) > 1e-7; ndp += abs(e_dp - e_own) > 1e-7
        assert e_ab <= e_own + 1e-7
        if e_own - e_ab > maxgap:
            maxgap = e_own - e_ab; worst = (a0.round(4).tolist(), a1.round(4).tolist(), e_own, e_ab)
    stats[J] = dict(N=N, cf_ab_mismatch=nab, taut_mismatch=ntaut, dp_mismatch=ndp, alt_mismatch=int(nalt_), listlp_vs_own_mismatch_of_N_over_10=int(nlistlp),
                    max_gap_lp_minus_ab=maxgap, worst=worst)
    print(J, stats[J])
out["random"] = stats
json.dump(out, open("../c3_out.json", "w"), indent=1, default=float)
