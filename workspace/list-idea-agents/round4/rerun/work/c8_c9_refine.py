"""C8/C9 refinement: more placebo splits so the expected value behind a 620-split statistic is pinned down.
200 independent splits per dataset (6200), posterior P(W1min > 0) with R = 1000 Dirichlet(n + 1/2) draws (as in the
statement). C8: share with P > 0.95 among J = 4 datasets. C9: the real datasets' P with R = 200000 draws (near-exact),
and the sampling distribution of the 95th percentile over 620 splits (20 per dataset, resampled without replacement
from the 200), giving the distribution of the count of real datasets above it."""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rr
from c7_c10_gk import post_p

if __name__ == "__main__":
    with rr.Run(__file__, data=[rr.LISTS], seed=99, root=rr.RESULTS) as run:
        rng = np.random.default_rng(99)
        keys = rr.D.datasets()
        P = {}; Jk = {}
        for k in keys:
            ps = []
            for rep in range(1000, 1200):            # reps disjoint from c7_c10_gk (0..19)
                a, b, J = rr.placebo(k, rep)
                ps.append(post_p(rng, a, b, 1000))
            P[k] = np.array(ps); Jk[k] = J
        allP = np.concatenate([P[k] for k in keys])
        j4 = np.concatenate([P[k] for k in keys if Jk[k] == 4])
        per = np.array([np.mean(P[k] > 0.95) for k in keys if Jk[k] == 4])
        c8 = dict(rate_J4=float(np.mean(j4 > 0.95)), n=int(len(j4)), se_cluster=float(np.std(per, ddof=1) / np.sqrt(len(per))),
                  per_dataset_J4={k: float(np.mean(P[k] > 0.95)) for k in keys if Jk[k] == 4},
                  rate_all=float(np.mean(allP > 0.95)))
        # sd of the J=4 rate over 320-split experiments (20 per dataset)
        sims = []
        for _ in range(2000):
            sims.append(np.mean(np.concatenate([rng.choice(P[k], 20, replace=False) > 0.95 for k in keys if Jk[k] == 4])))
        c8["sd_of_320_split_estimate"] = float(np.std(sims))
        real = {}
        for k in keys:
            n0, n1, J = rr.counts(k)
            real[k] = post_p(rng, n0, n1, 200000)
        thr, cnt = [], []
        for _ in range(4000):
            s = np.concatenate([rng.choice(P[k], 20, replace=False) for k in keys])
            t = np.quantile(s, 0.95); thr.append(t)
            cnt.append(sum(v > t for v in real.values()))
        cnt = np.array(cnt)
        c9 = dict(real_top=sorted(((v, k) for k, v in real.items()), reverse=True)[:6],
                  threshold_mean=float(np.mean(thr)), threshold_sd=float(np.std(thr)),
                  threshold_6200=float(np.quantile(allP, 0.95)),
                  count_dist={int(c): float(np.mean(cnt == c)) for c in np.unique(cnt)},
                  count_vs_6200_threshold=[k for k, v in real.items() if v > np.quantile(allP, 0.95)])
        run.save("c8_c9_refine.json", dict(c8=c8, c9=c9, real=real))
        print(json.dumps(dict(c8=c8, c9=c9), indent=1))
