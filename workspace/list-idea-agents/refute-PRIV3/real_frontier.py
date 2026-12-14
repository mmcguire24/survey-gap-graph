"""Is 'every real design is dominated at the same privacy' a fair comparison? Compare the holder privacy
DISTRIBUTION (not only the worst-case summaries eps_int, delta) of each real design and its DiM-optimal rival."""
import json, os, numpy as np
from check import LISTS, min_var_dim
pi = 0.2
def prof(f):
    J = len(f) - 1; p1 = np.r_[0, f]; p0 = np.r_[f, 0]
    with np.errstate(divide="ignore", invalid="ignore"):
        post = np.where(pi*p1+(1-pi)*p0 > 0, pi*p1/(pi*p1+(1-pi)*p0), 0)
        lr = np.where(p0 > 0, p1/np.where(p0 > 0, p0, 1), np.inf)
    return dict(p_post80=float(p1[post >= 0.8].sum()), mean_post=float((p1*post).sum()),
                p_lr_ge3=float(p1[lr >= 3].sum()), eps_int=float(np.log(np.max(lr[1:J+1][np.isfinite(lr[1:J+1])]))))
rows = []
for k, d in LISTS.items():
    if k == "RIS16_yes": continue
    f = np.array(d["n0"], float); f /= f.sum(); J = len(f) - 1
    pr = prof(f); E = np.exp(pr["eps_int"])
    v, g = min_var_dim(J, E, f[J] + 1e-9, ngrid=200)
    if g is None: continue
    g = np.clip(g, 0, None); g /= g.sum(); y = np.arange(J+1)
    V = f@y**2-(f@y)**2
    pg = prof(g)
    rows.append(dict(key=k, e_eps=E, delta=f[J], var_saving=1-v/V, real=pr, rival=pg))
worse = sum(r["rival"]["p_post80"] > r["real"]["p_post80"] + 1e-6 for r in rows)
worse_m = sum(r["rival"]["mean_post"] > r["real"]["mean_post"] + 1e-6 for r in rows)
med = lambda a: float(np.median(a))
summ = dict(n=len(rows), median_var_saving=med([r["var_saving"] for r in rows]),
            rival_more_holders_post80=worse, rival_higher_mean_posterior=worse_m,
            median_p_post80_real=med([r["real"]["p_post80"] for r in rows]),
            median_p_post80_rival=med([r["rival"]["p_post80"] for r in rows]),
            median_mean_post_real=med([r["real"]["mean_post"] for r in rows]),
            median_mean_post_rival=med([r["rival"]["mean_post"] for r in rows]))
for r in rows:
    print(f"{r['key']:10s} e^eps {r['e_eps']:6.2f} delta {r['delta']:.3f} save {r['var_saving']:.2f} "
          f"P(post>=.8) real {r['real']['p_post80']:.3f} rival {r['rival']['p_post80']:.3f} | "
          f"E[post|holder] real {r['real']['mean_post']:.3f} rival {r['rival']['mean_post']:.3f}")
print(json.dumps(summ, indent=1))
json.dump(dict(rows=rows, summary=summ), open("real_frontier_results.json", "w"), indent=1, default=float)
