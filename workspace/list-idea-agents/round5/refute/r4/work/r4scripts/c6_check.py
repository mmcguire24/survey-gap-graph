"""r4 independent checks for C6-1 and C6-2 (own estimator code; held: no design effect, truthful self-inclusion).
 1. Exact algebra on a tiny graph by full enumeration of T and alter-report outcomes: E[dY|T=1]-E[dY|T=0] = E[dZ],
    E[Y|T=0] = E[A], E[W|T=1]-E[W|T=0] = E[AZ] (W = Y(Y-1)/2), tau = E[A]/E[dZ].
 2. Independent graph generator (two-block SBM with gamma-distributed expected degrees), random visibility per
    holder: Monte Carlo of tau-hat, ratio comparator (-> tau*delta), H-hat (-> H_reported), and H invariance to
    visibility (H_reported vs H_true when visibility is independent of position).
 3. C6-1 headline 2: closed-form relative SE of the d-weighted DiM vs its simulated SD, on c6's own generator with
    the confidant parameters, and the implied n for RSE 0.25.
"""
import os, sys, json, itertools
import numpy as np
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(W, 'sandbox/fields/list_experiments/pipeline'))
sys.path.insert(0, os.path.join(W, 'c6/scripts'))
from runstamp import Run
import selfinc_v2 as V2   # only make_network, for part 3 (the generator the headline used)


def part1():
    # tiny symmetric graph, 5 nodes
    E = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (1, 4)]
    Z = np.array([1, 0, 1, 1, 0]); tau = np.array([.7, 1, .4, .9, 1]); N = 5
    nb = {i: [] for i in range(N)}
    for a, b in E: nb[a].append(b); nb[b].append(a)
    d = np.array([len(nb[i]) for i in range(N)])
    m = {k: 0.0 for k in ('dY1', 'dY0', 'Y0', 'W1', 'W0', 'A', 'AZ')}
    for i in range(N):
        alt = [j for j in nb[i] if Z[j] == 1]
        for out in itertools.product((0, 1), repeat=len(alt)):
            pr = np.prod([tau[j] if o else 1 - tau[j] for j, o in zip(alt, out)]); A = sum(out)
            for T in (0, 1):
                Y = A + T * Z[i]
                if T: m['dY1'] += pr * d[i] * Y / N; m['W1'] += pr * Y * (Y - 1) / 2 / N
                else: m['dY0'] += pr * d[i] * Y / N; m['W0'] += pr * Y * (Y - 1) / 2 / N; m['Y0'] += pr * Y / N
            m['A'] += pr * A / N; m['AZ'] += pr * A * Z[i] / N
    dZ = (d * Z).mean()
    tau_def = (tau * d * Z).sum() / (d * Z).sum()
    return dict(dZ_identity_err=m['dY1'] - m['dY0'] - dZ, A_identity_err=m['Y0'] - m['A'],
                AZ_identity_err=m['W1'] - m['W0'] - m['AZ'], tau_identity_err=m['A'] / dZ - tau_def)


def sbm(rng, N, mean_deg, pi, homoph):
    Z = (rng.random(N) < pi).astype(int)
    w = rng.gamma(2.0, 1.0, N); w = w / w.mean() * mean_deg
    # edge prob p_ij = w_i w_j / (sum w) * (1 if same group else 1/homoph); sample by Poisson pair draws
    M = rng.poisson(w.sum() / 2)
    p = w / w.sum()
    u = rng.choice(N, M, p=p); v = rng.choice(N, M, p=p)
    keep = (u != v) & ((Z[u] == Z[v]) | (rng.random(M) < 1 / homoph))
    a, b = np.minimum(u[keep], v[keep]), np.maximum(u[keep], v[keep])
    e = np.unique(a.astype(np.int64) * N + b)
    return Z, e // N, e % N


def part2(rng):
    out = {}
    for name, h, vis_mode in (('h1_randvis', 1.0, 'random'), ('h2_randvis', 2.0, 'random'), ('h2_tiedvis', 2.0, 'tied')):
        N, n, reps = 40000, 8000, 400
        Z, a, b = sbm(np.random.default_rng(77), N, 4, 0.15, h)
        d = np.bincount(a, minlength=N) + np.bincount(b, minlength=N)
        src = np.concatenate([a, b]); dst = np.concatenate([b, a])
        hn = np.bincount(src, weights=Z[dst].astype(float), minlength=N)
        if vis_mode == 'random':
            tauj = np.random.default_rng(5).uniform(.2, 1, N)
        else:  # visibility rises with the holder's share of holder ties
            tauj = np.clip(0.2 + 0.8 * np.where(d > 0, hn / np.maximum(d, 1), 0) * 2, 0, 1)
        pr = (Z * tauj)[dst]
        EA = np.bincount(src, weights=pr, minlength=N)
        dZ = (d * Z).mean(); pi = Z.mean()
        tau = EA.mean() / dZ; delta = dZ / (pi * d.mean())
        q = (d * Z).sum() / d.sum()
        H_rep = (Z * EA).sum() / EA.sum() - q; H_true = (Z * hn).sum() / (d * Z).sum() - q
        est = []
        for _ in range(reps):
            S = rng.choice(N, n, replace=False); T = rng.random(n) < .5
            A = np.bincount(src, weights=rng.random(len(src)) < pr, minlength=N)[S]
            z = Z[S]; Y = A + T * z; dd = d[S].astype(float)
            dzh = (dd * Y)[T].mean() - (dd * Y)[~T].mean(); ea = Y[~T].mean()
            pih = Y[T].mean() - Y[~T].mean()
            Wv = Y * (Y - 1) / 2; eaz = Wv[T].mean() - Wv[~T].mean()
            est.append([ea / dzh, ea / (dd.mean() * pih), eaz / ea - dzh / dd.mean(), dzh])
        E = np.array(est)
        out[name] = dict(tau=float(tau), delta=float(delta), tau_delta=float(tau * delta), H_reported=float(H_rep),
                         H_true=float(H_true), tau_hat_median=float(np.median(E[:, 0])),
                         ratio_median=float(np.median(E[:, 1])), H_hat_mean=float(E[:, 2].mean()),
                         H_hat_mcse=float(E[:, 2].std() / np.sqrt(reps)), dZ=float(dZ), dZ_hat_mean=float(E[:, 3].mean()))
        print(name, out[name], flush=True)
    return out


def part3(rng):
    # confidant regime of C6-1: N 30000, deg 4, pi .15, homophily 2, tau_holder .6, conceal .4 (concealers 0.4 tau)
    Z, a, b = V2.make_network(np.random.default_rng(20261214 + 101 * 1), 30000, 4, 0.15, 2.0)
    N = len(Z); d = np.bincount(a, minlength=N) + np.bincount(b, minlength=N)
    conc = (Z == 1) & (np.random.default_rng(12345).random(N) < 0.4)
    tauj = np.where(conc, 0.24, 0.6)
    src = np.concatenate([a, b]); dst = np.concatenate([b, a]); pr = (Z * tauj)[dst]
    EA = np.bincount(src, weights=pr, minlength=N); VA = np.bincount(src, weights=pr * (1 - pr), minlength=N)
    dZ = (d * Z).mean()
    # my closed form: Var(dY | T=t) over the population of units, superpopulation, n/2 per arm
    v = []
    for t in (0, 1):
        m1 = d * (EA + t * Z); m2 = d ** 2 * (VA + (EA + t * Z) ** 2)
        v.append(m2.mean() - m1.mean() ** 2)
    n = 2000
    rse_cf = np.sqrt((v[0] + v[1]) / (n / 2)) / dZ
    sims = []
    for _ in range(1000):
        S = rng.choice(N, n, replace=True); T = np.zeros(n, bool); T[rng.permutation(n)[:n // 2]] = True
        A = np.bincount(src, weights=rng.random(len(src)) < pr, minlength=N)[S]
        Y = A + T * Z[S]; dd = d[S]
        sims.append((dd * Y)[T].mean() - (dd * Y)[~T].mean())
    rse_sim = np.std(sims) / dZ
    return dict(dZ=float(dZ), rse_closed_form_n2000=float(rse_cf), rse_sim_n2000=float(rse_sim),
                n_for_rse_025=float(n * (rse_cf / 0.25) ** 2))


with Run(__file__, seed=6606, root=os.path.join(W, 'c6check/results')) as run:
    rng = np.random.default_rng(6606)
    res = dict(part1=part1()); print(res['part1'], flush=True)
    res['part3'] = part3(rng); print(res['part3'], flush=True)
    res['part2'] = part2(rng)
    run.save('c6_check.json', res)
    print(run.dir)
