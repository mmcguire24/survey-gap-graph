"""Likelihood-ratio test of no association (Cov(Z_A, Z_B) = 0) for the 2x2 NPMLE, calibrated by a parametric
bootstrap from the fit constrained to Cov = 0 (arms held at their observed values). Also profile-likelihood
intervals (chi-square(1) cutoff) for P11 and the association.
Usage:
  python3 -I calibrated_lr.py real <out.json> [B]            real data: main, rep, pooled waves, lists 3 and 4
  python3 -I calibrated_lr.py size <out.json> [reps] [B]     size/power under T0 (cov 0) and T1 (cov .033)"""
import sys, os, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ml2x2 import Pair, draw
from coverage_sim import load, data_counts, truths

CHI = 3.841458820694124


def fit(pr, cnt):
    lmax, x0 = pr.free(cnt); x = pr.em(cnt, x0=x0, iters=3000, tol=1e-10)
    lmax = max(lmax, pr.loglik(x, cnt)); return lmax, x


def lr0(pr, cnt, lmax, piA):
    l0 = pr.prof_cov(cnt, 0.0, piA)
    return max(0.0, 2 * (lmax - l0)), pr.best_x


def sim_counts(pr, x, tA, tB, rng):
    T = pr.T; idx = rng.choice(len(x), len(tA), p=x / x.sum())
    return pr.counts(tA, tB, T[idx, 0] + tA * T[idx, 1], T[idx, 2] + tB * T[idx, 3])


def calibrated(pr, tA, tB, cnt, B, rng):
    lmax, x = fit(pr, cnt); est = pr.summ(x)
    lr, x0 = lr0(pr, cnt, lmax, est['piA'])
    null = []
    for _ in range(B):
        cs = sim_counts(pr, x0, tA, tB, rng); lm, xs = fit(pr, cs)
        null.append(lr0(pr, cs, lm, pr.summ(xs)['piA'])[0])
    null = np.array(null)
    return dict(est=est, lr=float(lr), p_chi2=float(1 - __import__('scipy').stats.chi2.cdf(lr, 1)),
                p_boot=float((1 + (null >= lr - 1e-9).sum()) / (1 + B)), null_q95=float(np.percentile(null, 95)),
                null_fit=pr.summ(x0)), lmax, x


def prof_ci(f, est, lmax, lo, hi, cut=CHI, tol=5e-4):
    """Interval {c: 2(lmax - f(c)) <= cut} by bisection on each side of est, within [lo, hi]."""
    def inside(c):
        return 2 * (lmax - f(c)) <= cut
    out = []
    for edge in (lo, hi):
        if inside(edge):
            out.append(edge); continue
        a, b = est, edge
        while abs(b - a) > tol:
            m = (a + b) / 2
            a, b = (m, b) if inside(m) else (a, m)
        out.append((a + b) / 2)
    return [float(out[0]), float(out[1])]


def real(outp, B):
    rng = np.random.default_rng(20261214); res = {}
    for w in ('main', 'rep', 'pooled'):
        df = load(w); pr = Pair(4, 3)
        tA = df.list3treat.values.astype(int); tB = df.list4treat.values.astype(int)
        cnt = data_counts(pr, df)
        t0 = time.time()
        r, lmax, x = calibrated(pr, tA, tB, cnt, B, rng); est = r['est']
        r['ci_p11_profile'] = prof_ci(lambda c: pr.prof_p11(cnt, c), est['p11'], lmax, 0.0, min(est['piA'], est['piB']) + 0.1)
        r['ci_cov_profile'] = prof_ci(lambda c: pr.prof_cov(cnt, c, est['piA']), est['cov'], lmax, -0.06, 0.15)
        r['n'] = int(len(df)); r['B'] = B; r['seconds'] = time.time() - t0
        res[w] = r; print(w, json.dumps(r), flush=True)
        json.dump(res, open(outp, 'w'), indent=1)


def one(a):
    lab, P, n, seed, B = a
    pr = Pair(4, 3); rng = np.random.default_rng(seed)
    idx, tA, tB = draw(P, n, rng); T = pr.T
    cnt = pr.counts(tA, tB, T[idx, 0] + tA * T[idx, 1], T[idx, 2] + tB * T[idx, 3])
    r = calibrated(pr, tA, tB, cnt, B, rng)[0]
    return dict(truth=lab, n=n, seed=seed, lr=r['lr'], p_chi2=r['p_chi2'], p_boot=r['p_boot'], est_cov=r['est']['cov'])


def size(outp, reps, B):
    pr = Pair(4, 3); tr = truths(pr)
    jobs = [(lab, tr[lab], n, 9_000_000 + 100_000 * i + 1000 * j + r, B)
            for i, lab in enumerate(('T0_indep', 'T1_main')) for j, n in enumerate((1014, 2026)) for r in range(reps)]
    res = []
    if os.path.exists(outp):
        res = json.load(open(outp))['results']; done = {o['seed'] for o in res}
        jobs = [j for j in jobs if j[3] not in done]; print('resuming', len(res), len(jobs), flush=True)
    with Pool(4) as p:
        for i, o in enumerate(p.imap_unordered(one, jobs, chunksize=1)):
            res.append(o)
            if i % 8 == 0:
                json.dump(dict(partial=True, results=res), open(outp, 'w'))
                print(i, len(jobs), flush=True)
    summ = {}
    for lab in ('T0_indep', 'T1_main'):
        for n in (1014, 2026):
            rr = [o for o in res if o['truth'] == lab and o['n'] == n]
            summ[f'{lab}_n{n}'] = dict(reps=len(rr), reject_boot=float(np.mean([o['p_boot'] <= 0.05 for o in rr])),
                                       reject_chi2=float(np.mean([o['p_chi2'] <= 0.05 for o in rr])),
                                       reject_pct_ci_one_sided=None)
    json.dump(dict(B=B, reps=reps, summary=summ, results=res), open(outp, 'w'), indent=1)
    print(json.dumps(summ, indent=1))


if __name__ == '__main__':
    if sys.argv[1] == 'real':
        real(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 499)
    else:
        size(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 150, int(sys.argv[4]) if len(sys.argv) > 4 else 99)
