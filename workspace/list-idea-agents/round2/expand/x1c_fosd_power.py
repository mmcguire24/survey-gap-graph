"""X1c: under Blair-Imai, nesting is equivalent to first-order stochastic dominance of adjacent treated count
distributions: P(y0 = y, z_k = 1) = F0(y) - F1k(y), so P(y0=y, z_k=1) >= P(y0=y, z_{k+1}=1) for all y iff
F1k(y) <= F1_{k+1}(y) for all y (the control arm drops out). Finite-sample power of one-sided two-sample KS tests
(Bonferroni over adjacent pairs) on the DGPs where the population check detected a violation, plus size under
honest reporting. Writes x1c_results.json."""
import json, os, sys
import numpy as np
from scipy.stats import ks_2samp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from x1_nested_sim import q0_of, population, treated, MECHS, SPACINGS

rng = np.random.default_rng(11)
out = []
for key, rho, spacing, mech in [("KCG97_1", 0.3, "wide", "yea_rising"), ("KCG97_1", 0.3, "fine", "yea_rising"),
                                ("GKMON12", 0.3, "fine", "yea_rising"), ("GKMON12", 0.0, "fine", "acq_inflate"),
                                ("KCG97_1", 0.3, "fine", "honest"), ("GKMON12", 0.0, "wide", "honest")]:
    J, q0 = q0_of(key)
    pis = SPACINGS[spacing]
    rk, _ = population(J, q0, pis, rho)
    q1s = [treated(J, q0, rk[k], MECHS[mech], k, 4) for k in range(4)]
    F = [np.cumsum(q) for q in q1s]
    gap = max(float(np.max(F[k] - F[k + 1])) for k in range(3))       # population FOSD violation
    for n in (1000, 3000, 10000):
        rej = 0
        for _ in range(300):
            s = [np.repeat(np.arange(J + 2), rng.multinomial(n, q)) for q in q1s]
            p = min(ks_2samp(s[k], s[k + 1], alternative="greater").pvalue for k in range(3))
            # alternative='greater': H1 is that the CDF of the first sample exceeds the second somewhere
            rej += p < 0.05 / 3
        out.append({"list": key, "rho": rho, "spacing": spacing, "mech": mech, "pop_fosd_gap": round(gap, 4),
                    "n_per_arm": n, "reject": rej / 300})
        print(out[-1], flush=True)
json.dump(out, open(os.path.join(HERE, "x1c_results.json"), "w"), indent=1)
