"""(c) and (e): recompute real-data counts for eps_min LCB and breakdown LCB, with several max-t seeds and
more critical-value draws; coding invariance RIS16 vs RIS16_yes; sensitivity to the 0.5 pseudo-count."""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
INF = float("inf")
f = lambda x: INF if x is None else float(x)
BI2 = [L.NoLiars(), L.NoFalseConfessions()]
keys = D.datasets()
out = {"eps_min": {}, "breakdown": {}}
for seed in (1, 2, 3):
    rng = np.random.default_rng(seed)
    pos = {}
    for k in keys + ["RIS16_yes"]:
        if k == "RIS16_yes":
            d = D.load(k, "engine"); n0 = np.rint(d.q0 * sum(D.load(k, "raw")["n0"])).astype(int); n1 = np.rint(d.q1 * sum(D.load(k, "raw")["n1"])).astype(int)
        else:
            n0, n1 = engine_counts(k)
        w = infer.widen(n0, n1, "eps_min", rng=rng)
        if w > 1e-9: pos[k] = round(w, 4)
    out["eps_min"][f"seed{seed}"] = pos
    print("eps_min widen95 > 0, seed", seed, pos)
# plug-in eps_min from engine (NoLiars+NoFC) vs greedy
pl = {k: L.min_design_effect(D.load(k, "engine"), BI2) for k in keys}
out["eps_min"]["plugin_gt0"] = sum(v > 1e-7 for v in pl.values())
print("plug-in eps_min > 0 (engine, NoLiars+NoFC):", out["eps_min"]["plugin_gt0"])
# breakdown
for seed in (1, 2):
    rng = np.random.default_rng(seed)
    res = {}
    for c in (0.05, 0.10):
        made = []; pb02 = wb02 = pb05 = wb05 = 0; pbs = []; wbs = []
        for k in keys:
            n0, n1 = engine_counts(k)
            em = infer.plug_reduced(n0, n1, "eps_min")
            pb = f(infer.plug_reduced(n0, n1, "breakdown", c=c))
            eng = L.breakdown_design_effect(D.load(k, "engine"), BI2, c)
            assert (eng is None and pb == INF) or abs(eng - pb) < 1e-7
            if not pb > em + 1e-9: continue
            wb = f(infer.widen(n0, n1, "breakdown", c=c, rng=rng))
            made.append(k); pbs.append(min(pb, 1)); wbs.append(min(wb, 1))
            pb02 += pb > 0.02; wb02 += wb > 0.02; pb05 += pb > 0.05; wb05 += wb > 0.05
        res[c] = dict(n_claims=len(made), plugin_gt002=pb02, widen_gt002=wb02, plugin_gt005=pb05, widen_gt005=wb05,
                      med_plugin=float(np.median(pbs)), med_widen=float(np.median(wbs)))
    out["breakdown"][f"seed{seed}"] = res
    print("breakdown seed", seed, json.dumps(res))
# bounds at eps=0.02
rng = np.random.default_rng(5)
for e in (0.02, 0.05):
    pl_gt = wi_gt = pe = we = 0
    for k in keys:
        n0, n1 = engine_counts(k)
        p = infer.plug_reduced(n0, n1, "bounds", eps=e); w = infer.widen(n0, n1, "bounds", eps=e, rng=rng)
        pe += p is None; we += w is None
        if p is not None and p[0] > 0.10: pl_gt += 1
        if w is not None and w[0] > 0.10: wi_gt += 1
    out[f"bounds{e}"] = dict(plugin_L_gt010=pl_gt, widen_L_gt010=wi_gt, plugin_empty=pe, widen_empty=we)
    print("bounds", e, out[f"bounds{e}"])
json.dump(out, open(os.path.join(HERE, "t_real.json"), "w"), indent=1, default=str)
