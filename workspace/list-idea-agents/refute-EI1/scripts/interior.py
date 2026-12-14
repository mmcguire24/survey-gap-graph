"""Where do the MIV-down rejections come from? Split adjacent contrasts into
   - top-cell pair: the pair touching the raw 'all control items yes' cell (analysis y=J if affirmative, y=0 if mirrored),
     where r = q1[J+1]/q0[J] (affirmative) is a pure extreme-cell ratio, sensitive to top-biased error;
   - floor-cell pair: the pair touching the raw 'no control item' cell;
   - interior pairs: neither.
Bonferroni (delta method, and percentile bootstrap) within the interior pairs only; also flag lists whose identified
BI shares go outside [0,1] (r<0 or r>1 at some y, i.e. a BI violation in the point estimate).
Run: python3 -I scripts/interior.py"""
import json, os, sys
import numpy as np
from scipy.stats import norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refute as R  # noqa: E402

rng = np.random.default_rng(11)
out = []
for k in R.KEYS:
    raw = R.C.LISTS[k]; J = raw["J"]
    n0 = np.asarray(raw["n0"], float); n1 = np.asarray(raw["n1"], float)
    mir = not raw["affirmative"]
    if mir:
        n0, n1 = n0[::-1], n1[::-1]
    N0, N1 = n0.sum(), n1.sum(); q0, q1 = n0 / N0, n1 / N1
    top = 0 if mir else J          # analysis index of the raw all-yes control cell
    flo = J if mir else 0
    adj = [(a, a + 1) for a in range(J)]
    D = R.contrasts(q0, q1, adj); se = R.delta_se(q0, q1, N0, N1, adj); z = D / se
    pd = 1 - norm.cdf(z)
    b0 = rng.multinomial(int(N0), q0, size=4000) / N0; b1 = rng.multinomial(int(N1), q1, size=4000) / N1
    Db = np.array([R.contrasts(b0[i], b1[i], adj) for i in range(4000)])
    Db = Db[np.all(np.isfinite(Db), axis=1)]
    pb = np.mean(Db <= 0, axis=0)
    cls = ["top" if top in p else ("floor" if flo in p else "interior") for p in adj]
    inter = [i for i, c in enumerate(cls) if c == "interior"]
    r = R.r_of(q0, q1)
    row = {"key": k, "mirrored": mir, "r": np.round(r, 3).tolist(), "pairs": adj, "class": cls,
           "z": np.round(z, 2).tolist(), "p_pair_delta": np.round(pd, 4).tolist(), "p_pair_boot": np.round(pb, 4).tolist(),
           "bonf_all_delta": float(min(1, pd.min() * J)), "bonf_all_boot": float(min(1, pb.min() * J)),
           "bonf_interior_delta": float(min(1, pd[inter].min() * len(inter))) if inter else None,
           "bonf_interior_boot": float(min(1, pb[inter].min() * len(inter))) if inter else None,
           "r_outside_01": bool(np.any(r < 0) or np.any(r > 1)),
           "r_top": float(r[top]), "r_floor": float(r[flo])}
    out.append(row)
    print(f"{k:11s} mir={int(mir)} r={row['r']} z={row['z']} cls={[c[0] for c in cls]} "
          f"bonf all d={row['bonf_all_delta']:.3f} b={row['bonf_all_boot']:.3f} | interior d={row['bonf_interior_delta']:.3f} "
          f"b={row['bonf_interior_boot']:.3f} | outside01={row['r_outside_01']}")
json.dump(out, open(os.path.join(R.ROOT, "results", "interior.json"), "w"), indent=1)
