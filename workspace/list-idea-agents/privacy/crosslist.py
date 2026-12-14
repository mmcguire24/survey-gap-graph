"""Idea P5: privacy audit of the 31 fielded lists and a cross-list test of whether misreporting tracks privacy loss.

Audit (truthful answers, trait independent of the control count, prior = the list's difference in means clipped to
[0.02, 0.98]): delta = share of holders fully exposed (control count J); p_exposed = share of holders whose
truthful report gives posterior >= 0.8; e^eps_int = largest interior likelihood ratio.
Test: Spearman correlation across lists between these privacy losses and two misreporting signals the data can
carry: eps_min (smallest design effect needed) and the excess-zero gap max(0, q1(0) - q0(0)) in sensitive
coordinates (floor-seeking signal). Pairs that share a control arm are kept (noted)."""
import json
import numpy as np
from scipy.stats import spearmanr
from common import L, MAIN, data, privacy_profile

rows = []
for k in MAIN:
    d = data(k)
    pi = float(np.clip(d.dim, 0.02, 0.98))
    p = privacy_profile(d.q0, pi)
    rows.append(dict(key=k, J=d.J, dim=d.dim, delta=p["delta_ceiling"], p_exposed=p["p_exposed"],
                     e_eps_int=float(np.exp(p["eps_int"])), mean_post_gain=p["mean_post_gain"],
                     eps_min=L.min_design_effect(d), excess_zero=float(max(0.0, d.q1[0] - d.q0[0]))))
for r in rows:
    print(f"{r['key']:12s} DiM {r['dim']:+.3f} delta {r['delta']:.3f} p_exposed(post>=.8) {r['p_exposed']:.3f} "
          f"e^eps_int {r['e_eps_int']:6.2f} eps_min {r['eps_min']:.4f} excess0 {r['excess_zero']:.4f}")
res = {}
for a in ("delta", "p_exposed", "e_eps_int", "mean_post_gain"):
    for b in ("eps_min", "excess_zero", "dim"):
        rho, pv = spearmanr([r[a] for r in rows], [r[b] for r in rows])
        res[f"{a}~{b}"] = (float(rho), float(pv))
        print(f"  spearman {a:15s} ~ {b:12s} rho {rho:+.3f} p {pv:.3f}")
summ = dict(median_p_exposed=float(np.median([r["p_exposed"] for r in rows])),
            n_p_exposed_over_20pct=int(sum(r["p_exposed"] > 0.2 for r in rows)),
            max_p_exposed=max((r["p_exposed"], r["key"]) for r in rows),
            median_delta=float(np.median([r["delta"] for r in rows])))
print(json.dumps(summ, indent=1, default=str))
json.dump(dict(rows=rows, spearman=res, summary=summ), open("crosslist_results.json", "w"), indent=1, default=str)
