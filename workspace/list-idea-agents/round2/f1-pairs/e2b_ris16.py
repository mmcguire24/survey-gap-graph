"""E2b. Mississippi 2011 (official NO share 0.653): smallest liar share among NO holders needed to reach the truth,
with design effect at eps_min (0.0306) or 0.05, and with top-biased error allowed (error respondents' trait free,
which in NO coding lets a NO voter who says yes to everything look like a YES voter)."""
import json, numpy as np, xlp
d = xlp.data("RIS16")
res = {}
E0 = xlp.min_of(d, xlp.moved, eps="free", liar="free", nofc=True)
for eps in (E0 + 1e-7, 0.05):
    for top in (None, 0.01, 0.021):
        for liarscope in ("global",):
            m = xlp.build(d, eps=eps, liar="free", nofc=True, top=top)
            m.add_le(-m.z, -0.653)
            liar = m.vec(((m.z_t == 1) & (m.w == 1)).astype(float))
            v, x = m.solve(liar)
            pi = float(m.z @ x) if x is not None else None
            key = f"eps={eps:.4f} top<={top}"
            res[key] = None if v is None else {"min_liar_share_of_pop": v, "as_share_of_holders": v / pi}
            print(key, res[key])
json.dump(res, open("e2b_results.json", "w"), indent=1)
