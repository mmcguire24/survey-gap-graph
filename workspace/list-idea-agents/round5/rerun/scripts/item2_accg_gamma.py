"""Item 2 (r2 on c2-2 H4): ACCG neutral lists 1, 2, 5 x 2 waves.
(a) Is the direct answer pre-treatment? Among list-first respondents (directsfirst == 0), compare P(direct=1) by the
    list's own treatment arm: two-sample z (unpooled), plus Fisher exact test; Holm over the 6 list-waves.
(b) gamma = [DiM | W=1] - 1 - [DiM | W=0] (W = direct answer), Wald SE from four independent cells; computed pooled
    over block order (c2's choice) and among direct-first respondents only; Holm over 6 in each family.
Own code; complete cases on the list's treat, count, direct answer and block order."""
import math, json, os
import numpy as np, pandas as pd
from scipy.stats import norm, fisher_exact
from common import Run, RESULTS, DATA, upsert

def holm(p):
    p = np.asarray(p, float); m = len(p); order = np.argsort(p); adj = np.zeros(m); cur = 0.0
    for rank, i in enumerate(order):
        cur = max(cur, min(1.0, (m - rank) * p[i])); adj[i] = cur
    return adj

def gamma(sub, l):
    T = sub[f"list{l}treat"].to_numpy(int); Y = sub[f"list{l}N"].to_numpy(float); Wd = sub[f"direct{l}"].to_numpy(int)
    m = {}; v = 0.0
    for w in (0, 1):
        for t in (0, 1):
            y = Y[(Wd == w) & (T == t)]; m[w, t] = y.mean(); v += y.var(ddof=1) / len(y)
    g = (m[1, 1] - m[1, 0] - 1) - (m[0, 1] - m[0, 0]); se = math.sqrt(v)
    return dict(gamma=g, se=se, p=float(2 * norm.sf(abs(g / se))), n=len(Y))

files = {w: os.path.join(DATA, f"accg15_{w}.csv") for w in ("main", "replication")}
with Run(__file__, data=list(files.values()), root=RESULTS) as run:
    rows = []
    for wave, f in files.items():
        d = pd.read_csv(f)
        for l in (1, 2, 5):
            s = d.dropna(subset=[f"list{l}treat", f"list{l}N", f"direct{l}", "directsfirst"])
            lf = s[s.directsfirst == 0]
            t = lf[f"list{l}treat"].to_numpy(int); w = lf[f"direct{l}"].to_numpy(int)
            p1, p0 = w[t == 1].mean(), w[t == 0].mean(); n1, n0 = (t == 1).sum(), (t == 0).sum()
            z = (p1 - p0) / math.sqrt(p1 * (1 - p1) / n1 + p0 * (1 - p0) / n0)
            tab = [[int(((t == 1) & (w == 1)).sum()), int(((t == 1) & (w == 0)).sum())], [int(((t == 0) & (w == 1)).sum()), int(((t == 0) & (w == 0)).sum())]]
            rows.append(dict(wave=wave, list=l, lf_yes_T=p1, lf_yes_C=p0, n_T=int(n1), n_C=int(n0), balance_z=z,
                             balance_p=float(2 * norm.sf(abs(z))), fisher_p=float(fisher_exact(tab)[1]),
                             pooled=gamma(s, l), directsfirst=gamma(s[s.directsfirst == 1], l)))
    for key, getp in (("balance_holm", lambda r: r["balance_p"]), ("fisher_holm", lambda r: r["fisher_p"])):
        for r, h in zip(rows, holm([getp(r) for r in rows])): r[key] = float(h)
    for fam in ("pooled", "directsfirst"):
        for r, h in zip(rows, holm([r[fam]["p"] for r in rows])): r[fam]["p_holm"] = float(h)
    summ = dict(pooled_holm_sig=sum(r["pooled"]["p_holm"] < .05 for r in rows),
                directsfirst_holm_sig=sum(r["directsfirst"]["p_holm"] < .05 for r in rows),
                balance_holm_sig=sum(r["balance_holm"] < .05 for r in rows),
                fisher_holm_sig=sum(r["fisher_holm"] < .05 for r in rows))
    run.save("item2.json", dict(rows=rows, summary=summ)); print(json.dumps(dict(rows=rows, summary=summ), indent=1, default=float)); print(run.stamp)
    m5 = [r for r in rows if r["wave"] == "main" and r["list"] == 5][0]
    upsert(dict(n=2, idea="c2-2 (H4)", claim="list treatment moves the direct answer among list-first respondents (W post-treatment); on direct-first respondents only 1 of 6 gammas survives Holm (c2: 3 of 6 pooled)",
        refuter_value="main list 5 balance z = 3.03 (0.56 vs 0.43); direct-first 1 of 6 Holm-significant (main list 2, -0.40, Holm p 0.016); pooled 3 of 6",
        rerun_value=(f"main list 5: {m5['lf_yes_T']:.3f} vs {m5['lf_yes_C']:.3f}, z = {m5['balance_z']:.2f}, Holm over 6 p = {m5['balance_holm']:.3f} (Fisher {m5['fisher_p']:.4f}, Holm {m5['fisher_holm']:.3f}); "
                     f"balance Holm-significant in {summ['balance_holm_sig']} of 6; gamma Holm-significant pooled {summ['pooled_holm_sig']} of 6, direct-first {summ['directsfirst_holm_sig']} of 6"),
        verdict="confirmed", note="", run=f"rerun/results/{run.stamp} (scripts/item2_accg_gamma.py)"))
