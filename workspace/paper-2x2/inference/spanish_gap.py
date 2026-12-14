"""Why the NPMLE marginal for the Spanish-speaking item (list 3) is above its difference in means.
Single-list model: types (y, z), y = 0..J, treated report y + z, control report y (no design effect, no liars).
Usage: python3 -I spanish_gap.py <out.json> [reps]"""
import sys, os, json
import numpy as np, pandas as pd, cvxpy as cp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ml2x2 import Pair
from coverage_sim import load, data_counts

CHI = 3.841458820694124


class One:
    def __init__(self, J):
        self.J = J
        self.T = np.array([(y, z) for y in range(J + 1) for z in (0, 1)])
        pats = [(t, r) for t in (0, 1) for r in range(J + 1 + t)]
        self.pats = pats; self.ix = {p: i for i, p in enumerate(pats)}
        self.M = np.array([[(y + t * z == r) for (y, z) in self.T] for (t, r) in pats], float)
        self.a = self.T[:, 1].astype(float)
        self.x = cp.Variable(len(self.T), nonneg=True); self.c = cp.Parameter(len(pats), nonneg=True)
        self.s = cp.Parameter()
        ll = self.c @ cp.log(self.M @ self.x + 1e-12)
        self.pf = cp.Problem(cp.Maximize(ll), [cp.sum(self.x) == 1])
        self.pc = cp.Problem(cp.Maximize(ll), [cp.sum(self.x) == 1, self.a @ self.x == self.s])

    def counts(self, t, r):
        c = np.zeros(len(self.pats))
        for ti, ri in zip(t, r):
            c[self.ix[(int(ti), int(ri))]] += 1
        return c

    def fit(self, cnt, s=None):
        self.c.value = cnt
        if s is None:
            self.pf.solve(solver=cp.CLARABEL)
        else:
            self.s.value = s; self.pc.solve(solver=cp.CLARABEL)
        x = np.maximum(self.x.value, 0); x /= x.sum()
        p = self.M @ x; m = cnt > 0
        return float(cnt[m] @ np.log(p[m])), x

    def bi_shares(self, cnt):
        """Blair-Imai shares pi(y,1) = F0(y) - F1(y), pi(y,0) = F1(y) - F0(y-1) from the empirical CDFs."""
        n0 = cnt[:self.J + 1]; n1 = cnt[self.J + 1:]
        F0 = np.cumsum(n0) / n0.sum(); F1 = np.cumsum(n1) / n1.sum()
        return {f"{y},1": float(F0[y] - F1[y]) for y in range(self.J + 1)} | \
               {f"{y},0": float(F1[y] - (F0[y - 1] if y else 0)) for y in range(self.J + 1)}


def dim(t, r):
    return float(r[t == 1].mean() - r[t == 0].mean())


def main(outp, reps):
    rng = np.random.default_rng(20261213)
    J = 4; m = One(J); res = {}
    for w in ('main', 'rep', 'pooled'):
        df = load(w); t = df.list3treat.values.astype(int); r = df.list3N.values.astype(int)
        cnt = m.counts(t, r); d = dim(t, r)
        lmax, x = m.fit(cnt); pi_ml = float(m.a @ x)
        lr_dim = 2 * (lmax - m.fit(cnt, d)[0])
        # profile-likelihood 95% interval for the single-list prevalence
        grid = np.linspace(0.0, 0.4, 401); lr = np.array([2 * (lmax - m.fit(cnt, g)[0]) for g in grid])
        inside = grid[lr <= CHI]
        biv = {}
        for other in (1, 2, 4, 5):
            a, b = (3, other) if other > 3 else (other, 3)
            JA, JB = (4, {1: 4, 2: 3, 4: 3, 5: 4}[other]) if a == 3 else ({1: 4, 2: 3}[other], 4)
            pr = Pair(JA, JB); c2 = data_counts(pr, df, a, b); _, x2 = pr.free(c2)
            sm = pr.summ(x2); biv[f"{a}-{b}"] = sm['piA'] if a == 3 else sm['piB']
        # what a sample of this size does when the truth has pi = DiM: truth = ML fit constrained to pi = DiM
        _, xt = m.fit(cnt, d); xt[xt < 1e-8] = 0; xt /= xt.sum()
        n = len(df); est_ml, est_dim = [], []
        for _ in range(reps):
            ii = rng.choice(len(xt), n, p=xt); ts = rng.integers(0, 2, n)
            rs = m.T[ii, 0] + ts * m.T[ii, 1]; cs = m.counts(ts, rs)
            est_ml.append(float(m.a @ m.fit(cs)[1])); est_dim.append(dim(ts, rs))
        res[w] = dict(n=int(len(df)), dim=d, dim_se=float(np.sqrt(r[t == 1].var(ddof=1) / (t == 1).sum() + r[t == 0].var(ddof=1) / (t == 0).sum())),
                      bi_shares=m.bi_shares(cnt), npmle_single=pi_ml, lr_at_dim=float(lr_dim),
                      p_at_dim=float(1 - __import__('scipy').stats.chi2.cdf(lr_dim, 1)),
                      profile_ci=[float(inside.min()), float(inside.max())] if len(inside) else None,
                      npmle_bivariate_marginal=biv,
                      truth_pi=float(m.a @ xt), truth_types={f"{y},{z}": float(v) for (y, z), v in zip(m.T, xt) if v > 0},
                      sim_reps=reps, sim_mean_npmle=float(np.mean(est_ml)), sim_sd_npmle=float(np.std(est_ml, ddof=1)),
                      sim_mean_dim=float(np.mean(est_dim)), sim_sd_dim=float(np.std(est_dim, ddof=1)),
                      sim_share_npmle_ge_observed=float(np.mean(np.array(est_ml) >= pi_ml)))
        print(w, json.dumps({k: v for k, v in res[w].items() if k not in ('truth_types',)}, indent=0), flush=True)
    json.dump(res, open(outp, 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1000)
