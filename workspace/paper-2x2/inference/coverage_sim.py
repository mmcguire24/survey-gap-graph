"""Coverage of interval methods for the 2x2 NPMLE when many type shares are on the boundary.
Truths: NPMLE fits of the Aronow et al. prejudice pair (lists 3 and 4): main wave (T1), pooled waves (T2), and
the independence version of T1 (T0: product of its (yA, zA) and (yB, zB) margins, association 0).
Methods: percentile bootstrap (B=199), normal with bootstrap SE, profile likelihood ratio with chi-square(1)
cutoff 3.841. Coverage is checked at the truth, so the LR needs one constrained fit per replication.
Usage: python3 -I coverage_sim.py <out.json> [reps] [B]"""
import sys, json, time, os
import numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ml2x2 import Pair, draw

D = '/mnt/project-files/list-idea-agents/real-2x2/data/dv29984/'
COLS = [f"list{k}treat" for k in range(1, 6)] + [f"list{k}N" for k in range(1, 6)] + [f"direct{k}" for k in range(1, 6)]
CHI = 3.841458820694124


def load(which):
    fs = {'main': ['ACCG_main_experiment.csv'], 'rep': ['ACCG_replication_experiment.csv'],
          'pooled': ['ACCG_main_experiment.csv', 'ACCG_replication_experiment.csv']}[which]
    df = pd.concat([pd.read_csv(D + f) for f in fs], ignore_index=True).dropna(subset=COLS)
    return df


def data_counts(pr, df, a=3, b=4):
    g = lambda c: df[c].values.astype(int)
    return pr.counts(g(f'list{a}treat'), g(f'list{b}treat'), g(f'list{a}N'), g(f'list{b}N'))


def truths(pr):
    out = {}
    for lab, w in (('T1_main', 'main'), ('T2_pooled', 'pooled')):
        cnt = data_counts(pr, load(w)); _, x = pr.free(cnt); x = pr.em(cnt, x0=x, iters=20000, tol=1e-13)
        x[x < 1e-7] = 0; out[lab] = x / x.sum()
    x = out['T1_main']; T = pr.T
    PA = {}; PB = {}
    for t, v in zip(T, x):
        PA[(t[0], t[1])] = PA.get((t[0], t[1]), 0) + v; PB[(t[2], t[3])] = PB.get((t[2], t[3]), 0) + v
    out['T0_indep'] = np.array([PA[(t[0], t[1])] * PB[(t[2], t[3])] for t in T])
    return out


def one(args):
    truth_lab, P, n, seed, B = args
    pr = Pair(4, 3); rng = np.random.default_rng(seed)
    idx, tA, tB = draw(P, n, rng); T = pr.T
    rA = T[idx, 0] + tA * T[idx, 1]; rB = T[idx, 2] + tB * T[idx, 3]
    cnt = pr.counts(tA, tB, rA, rB)
    lmax, x0 = pr.free(cnt); x = pr.em(cnt, x0=x0, iters=3000, tol=1e-10)
    lmax = max(lmax, pr.loglik(x, cnt)); est = pr.summ(x)
    tru = pr.summ(P)
    bs = []
    for _ in range(B):
        j = rng.integers(0, n, n)
        cb = pr.counts(tA[j], tB[j], rA[j], rB[j])
        bs.append(pr.summ(pr.em(cb, x0=x, iters=1500, tol=1e-9)))
    out = dict(truth=truth_lab, n=n, seed=seed, est=est, true=tru)
    for k in ('p11', 'cov', 'piA', 'piB'):
        v = np.array([b[k] for b in bs]); lo, hi = np.percentile(v, [2.5, 97.5]); se = v.std(ddof=1)
        out[k] = dict(pct=bool(lo <= tru[k] <= hi), wald=bool(abs(est[k] - tru[k]) <= 1.959964 * se),
                      se=float(se), pct_lo=float(lo), pct_hi=float(hi))
    lr11 = 2 * (lmax - pr.prof_p11(cnt, tru['p11']))
    lrc = 2 * (lmax - pr.prof_cov(cnt, tru['cov'], est['piA']))
    out['p11']['lr'] = float(lr11); out['p11']['prof'] = bool(lr11 <= CHI)
    out['cov']['lr'] = float(lrc); out['cov']['prof'] = bool(lrc <= CHI)
    return out


if __name__ == '__main__':
    outp = sys.argv[1]; reps = int(sys.argv[2]) if len(sys.argv) > 2 else 300; B = int(sys.argv[3]) if len(sys.argv) > 3 else 199
    pr = Pair(4, 3); tr = truths(pr)
    jobs = []
    for lab in ('T1_main', 'T0_indep', 'T2_pooled'):
        for n in (1014, 2026):
            for r in range(reps):
                jobs.append((lab, tr[lab], n, 1_000_000 * (1 + list(tr).index(lab)) + 1000 * n + r, B))
    t0 = time.time(); res = []
    if os.path.exists(outp):
        old = json.load(open(outp)); res = old['results']
        done = {o['seed'] for o in res}; jobs = [j for j in jobs if j[3] not in done]
        print('resuming with', len(res), 'done,', len(jobs), 'to go', flush=True)
    with Pool(4) as p:
        for i, o in enumerate(p.imap_unordered(one, jobs, chunksize=2)):
            res.append(o)
            if i % 25 == 0:
                print(i, len(jobs), round(time.time() - t0), flush=True)
                json.dump(dict(truths={k: pr.summ(v) for k, v in tr.items()}, partial=True, results=res), open(outp, 'w'))
    summ = {}
    for lab in tr:
        for n in (1014, 2026):
            rr = [o for o in res if o['truth'] == lab and o['n'] == n]
            if not rr:
                continue
            d = dict(reps=len(rr))
            for k in ('p11', 'cov'):
                e = np.array([o['est'][k] for o in rr]); t = rr[0]['true'][k]
                d[k] = dict(true=t, mean_est=float(e.mean()), bias=float(e.mean() - t), sd=float(e.std(ddof=1)),
                            mean_boot_se=float(np.mean([o[k]['se'] for o in rr])),
                            cover_pct=float(np.mean([o[k]['pct'] for o in rr])),
                            cover_wald=float(np.mean([o[k]['wald'] for o in rr])),
                            cover_prof=float(np.mean([o[k]['prof'] for o in rr])),
                            lr_quantiles=[float(q) for q in np.percentile([o[k]['lr'] for o in rr], [50, 90, 95, 99])])
            for k in ('piA', 'piB'):
                e = np.array([o['est'][k] for o in rr]); t = rr[0]['true'][k]
                d[k] = dict(true=t, mean_est=float(e.mean()), bias=float(e.mean() - t), sd=float(e.std(ddof=1)),
                            cover_pct=float(np.mean([o[k]['pct'] for o in rr])),
                            cover_wald=float(np.mean([o[k]['wald'] for o in rr])))
            summ[f'{lab}_n{n}'] = d
    json.dump(dict(truths={k: pr.summ(v) for k, v in tr.items()}, reps=reps, B=B, summary=summ, results=res,
                   seconds=time.time() - t0), open(outp, 'w'), indent=1)
    print(json.dumps(summ, indent=1))
