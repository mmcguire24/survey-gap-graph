"""(d) placebo comparators: widen vs naive bootstrap vs the field's own Blair-Imai (2012) Bonferroni test of
eps_min = 0 (one-sided z on each of the 2J contrasts pi(y,1) = -l_y, pi(y,0) = u_{y-1}; reject if any z < -z_{a/K}).
Also: naive bootstrap on the A2-1 'N' nulls vs placebo, to show which null drives the 41%."""
import sys, os, json, numpy as np
from scipy.stats import norm
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
import infer
import artefact_check as A

def bi_bonf(n0, n1, alpha=0.05, K=None):
    q0, q1 = n0 / n0.sum(), n1 / n1.sum(); N0, N1 = n0.sum(), n1.sum(); J = len(n0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    K = K or 2 * J
    zc = norm.ppf(1 - alpha / K)
    for y in range(J):
        # l_y = F1(y) - F0(y) <= 0 under H0 ; u_y = F1(y+1) - F0(y) >= 0 under H0
        v_l = F1[y] * (1 - F1[y]) / N1 + F0[y] * (1 - F0[y]) / N0
        v_u = F1[y + 1] * (1 - F1[y + 1]) / N1 + F0[y] * (1 - F0[y]) / N0
        l = F1[y] - F0[y]; u = F1[y + 1] - F0[y]
        if v_l > 0 and l / np.sqrt(v_l) > zc: return True
        if v_l == 0 and l > 0: return True
        if v_u > 0 and -u / np.sqrt(v_u) > zc: return True
        if v_u == 0 and u < 0: return True
    return False

if __name__ == "__main__":
    REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    BOOT_SPLITS = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    B = 1000
    rng = np.random.default_rng(77)
    rows = []
    for k in D.datasets():
        for s in range(REPS):
            d = A.placebo_split(k, seed=1000 + s)       # same splits as a2/real_epsmin.py
            n0 = np.asarray(d.n0, int); n1 = np.asarray(d.n1, int)
            q0, q1 = n0 / n0.sum(), n1 / n1.sum()
            r = dict(key=k, s=s, plugin=infer.eps_min_fast(q0, q1), widen=infer.widen(n0, n1, "eps_min", rng=rng),
                     bi_bonf=bi_bonf(n0, n1), bi_bonf_2J2=bi_bonf(n0, n1, K=2 * (len(n0))))
            if s < BOOT_SPLITS:
                bs = [infer.eps_min_fast(rng.multinomial(n0.sum(), q0) / n0.sum(), rng.multinomial(n1.sum(), q1) / n1.sum()) for _ in range(B)]
                r["boot"] = float(np.quantile(bs, 0.05))
            rows.append(r)
    S = dict(n=len(rows),
             plugin_gt0=float(np.mean([r["plugin"] > 1e-9 for r in rows])),
             plugin_gt02=float(np.mean([r["plugin"] > 0.02 for r in rows])),
             widen_gt0=float(np.mean([r["widen"] > 1e-9 for r in rows])),
             bi_bonf_reject=float(np.mean([r["bi_bonf"] for r in rows])),
             bi_bonf_2J2_reject=float(np.mean([r["bi_bonf_2J2"] for r in rows])),
             n_boot=int(sum("boot" in r for r in rows)),
             boot_gt0=float(np.mean([r["boot"] > 1e-9 for r in rows if "boot" in r])),
             agree_widen_bi=float(np.mean([(r["widen"] > 1e-9) == r["bi_bonf"] for r in rows])))
    print(json.dumps(S, indent=1))
    # real lists: BI Bonferroni rejections
    real = {k: bool(bi_bonf(*engine_counts(k))) for k in D.datasets()}
    print("real BI-Bonferroni rejects:", [k for k, v in real.items() if v])
    json.dump(dict(summary=S, real_bi_bonf=real, rows=rows), open(os.path.join(HERE, "t_placebo.json"), "w"), indent=1)
