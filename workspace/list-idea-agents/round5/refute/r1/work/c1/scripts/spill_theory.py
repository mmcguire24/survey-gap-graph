"""c1-SPILL closed form, checked exactly and against the stamped simulation (sim_spill.py, stamp
20261213T213911883932Z-8c611d7f), and the detectability ratio on ACCG.

Model (both lists' arms randomized independently; within a list, no design effect, no liars and no false confessions
when the other list is not shown):
  Y_j(a, b) = W_j + a Z_j + b A_j + a b B_j ,  Y_k(a, b) = W_k + b Z_k + a A_k + a b B_k   (a = T_j, b = T_k).
Closed form (coefficient of ab, using a^2 = a, b^2 = b):
  E[DD] - E[Z_j Z_k] = E[A_j A_k] + E[(W_j + Z_j + A_j) B_k] + E[B_j (W_k + Z_k + A_k)] + E[B_j B_k].
Part 1: exact population moments of each simulated DGP by enumeration -> exact bias, exact SE of DD, exact
noncentralities z of the three spillover contrasts (add, int, pool) and their normal-approximation power,
next to the simulated rejection rates.
Part 2: detectability ratio rho = SE(DD) / (E[Y_k | T_k=1] SE(int)), so that z_int = rho * bias/SE(DD) when the
spillover is of the interaction form and B_j is independent of Y_k. Lemma: if Y_j and Y_k are independent within each
assignment cell, rho >= E[W_k] / E[W_k + Z_k] (proof in ideas.json). Worst case when B_j may load on high Y_k:
rho_worst = rho * E[Y_k|T_k=1] / (J_k + 1). Also the ratio for the two-way additive form, SE(DD)/SE(pool).
Real data: ACCG both waves (pandas from seed/data, not listdata), all 20 ordered pairs per wave."""
import itertools, json, math, os
import numpy as np, pandas as pd
from common import *
from runstamp import Run
from c1lib import Phi

J = 4; PW = 0.45; n = 1000
SIM_STAMP = '20261213T213911883932Z-8c611d7f'


def pmf_bin(k, N, p):
    return math.comb(N, k) * p ** k * (1 - p) ** (N - k)


def population(model, s):
    """Enumerate the per-respondent law; return per-cell (a,b) moments of Y1, Y2, Y1*Y2."""
    pz = {(1, 1): 0.04, (1, 0): 0.16, (0, 1): 0.16, (0, 0): 0.64}
    cells = {}
    for a, b in itertools.product((0, 1), (0, 1)):
        acc = []  # (prob, y1, y2)
        for w1, w2 in itertools.product(range(J + 1), range(J + 1)):
            pw = pmf_bin(w1, J, PW) * pmf_bin(w2, J, PW)
            for (z1, z2), pzz in pz.items():
                for m, pm in ((1, s), (0, 1 - s)):
                    if pm == 0:
                        continue
                    A1 = A2 = B1 = 0
                    if model == 'add':
                        A1 = int(m and w1 < J)
                    elif model == 'int':
                        B1 = int(m and w1 < J)
                    elif model == 'bi':
                        A1 = int(m and w1 < J); A2 = int(m and w2 < J)
                    y1 = w1 + a * z1 + b * A1 + a * b * B1
                    y2 = w2 + b * z2 + a * A2
                    acc.append((pw * pzz * pm, y1, y2))
        P = np.array([x[0] for x in acc]); Y1 = np.array([x[1] for x in acc], float); Y2 = np.array([x[2] for x in acc], float)
        E = lambda f: float((P * f).sum())
        cells[(a, b)] = dict(m1=E(Y1), v1=E(Y1 ** 2) - E(Y1) ** 2, m2=E(Y2), mp=E(Y1 * Y2), vp=E((Y1 * Y2) ** 2) - E(Y1 * Y2) ** 2)
    return cells


def pw2(z):
    return Phi(z - 1.959964) + Phi(-z - 1.959964)


with Run(__file__, data=list(ACCG.values()) + [os.path.join(RESULTS, SIM_STAMP, 'sim_spill.json')], seed=None, root=RESULTS) as run:
    sim = {(r['model'], r['s']): r for r in json.load(open(os.path.join(RESULTS, SIM_STAMP, 'sim_spill.json')))}
    part1 = []
    nc = n / 4
    for (model, s), r in sim.items():
        c = population(model, s)
        dd = c[(1, 1)]['mp'] - c[(1, 0)]['mp'] - c[(0, 1)]['mp'] + c[(0, 0)]['mp']
        se_dd = math.sqrt(sum(c[k]['vp'] for k in c) / nc)
        add = c[(0, 1)]['m1'] - c[(0, 0)]['m1']; se_add = math.sqrt((c[(0, 1)]['v1'] + c[(0, 0)]['v1']) / nc)
        it = (c[(1, 1)]['m1'] - c[(1, 0)]['m1']) - add; se_int = math.sqrt(sum(c[k]['v1'] for k in c) / nc)
        # pooled contrast of T_k on Y_j: mixture over T_j arms (equal halves)
        def mix(bb):
            m = 0.5 * (c[(0, bb)]['m1'] + c[(1, bb)]['m1'])
            v = 0.5 * (c[(0, bb)]['v1'] + c[(0, bb)]['m1'] ** 2 + c[(1, bb)]['v1'] + c[(1, bb)]['m1'] ** 2) - m ** 2
            return m, v
        (m1p, v1p), (m0p, v0p) = mix(1), mix(0)
        pool = m1p - m0p; se_pool = math.sqrt((v1p + v0p) / (n / 2))
        EYk1 = 0.5 * (c[(0, 1)]['m2'] + c[(1, 1)]['m2'])
        rho = se_dd / (EYk1 * se_int)
        row = dict(model=model, s=s, bias_exact=round(dd - 0.04, 5), bias_closed_form=r['bias_closed'], bias_sim=r['bias_sim'],
                   bias_sim_mcse=r['bias_sim_mcse'], se_dd_exact=round(se_dd, 4), dd_sd_sim=r['dd_sd'],
                   bias_in_dd_se=round((dd - 0.04) / se_dd, 3),
                   z_add=round(add / se_add, 3), z_int=round(it / se_int, 3), z_pool=round(pool / se_pool, 3),
                   power_pred_add=round(pw2(add / se_add), 3), power_sim_add=r['rej_add'],
                   power_pred_int=round(pw2(it / se_int), 3), power_sim_int=r['rej_int'],
                   power_pred_pool=round(pw2(pool / se_pool), 3), power_sim_pool=r['rej_pool'],
                   rho=round(rho, 3), rho_lower_bound=round((J * PW) / (J * PW + 0.2), 3),
                   se_dd_over_se_pool=round(se_dd / se_pool, 3))
        part1.append(row)
    # Part 2: real data
    part2 = []
    for wave, f in ACCG.items():
        d = pd.read_csv(f)
        for j in range(1, 6):
            for k in range(1, 6):
                if j == k:
                    continue
                x = d[[f'list{j}treat', f'list{k}treat', f'list{j}N', f'list{k}N']].dropna()
                Yj, Yk = x[f'list{j}N'].to_numpy(float), x[f'list{k}N'].to_numpy(float)
                Tj, Tk = x[f'list{j}treat'].to_numpy(int), x[f'list{k}treat'].to_numpy(int)
                cell = {(a, b): (Tj == a) & (Tk == b) for a in (0, 1) for b in (0, 1)}
                se_dd = math.sqrt(sum(np.var((Yj * Yk)[m], ddof=1) / m.sum() for m in cell.values()))
                se_int = math.sqrt(sum(np.var(Yj[m], ddof=1) / m.sum() for m in cell.values()))
                se_pool = math.sqrt(np.var(Yj[Tk == 1], ddof=1) / (Tk == 1).sum() + np.var(Yj[Tk == 0], ddof=1) / (Tk == 0).sum())
                EYk1 = Yk[Tk == 1].mean(); EWk = Yk[Tk == 0].mean()
                rho = se_dd / (EYk1 * se_int)
                part2.append(dict(wave=wave, receiver=j, sender=k, n=len(Yj), se_dd=round(se_dd, 4), se_int=round(se_int, 4),
                                  rho=round(rho, 3), rho_lb_plugin=round(EWk / EYk1, 3),
                                  rho_worst=round(rho * EYk1 / (JS[k] + 1), 3), se_dd_over_se_pool=round(se_dd / se_pool, 3)))
    p2 = pd.DataFrame(part2)
    summ = dict(n_pairs=len(p2), rho_min=float(p2.rho.min()), rho_max=float(p2.rho.max()), rho_median=float(p2.rho.median()),
                rho_below_lb=int((p2.rho < p2.rho_lb_plugin).sum()), rho_worst_min=float(p2.rho_worst.min()),
                rho_worst_max=float(p2.rho_worst.max()), se_dd_over_se_pool_min=float(p2.se_dd_over_se_pool.min()),
                se_dd_over_se_pool_max=float(p2.se_dd_over_se_pool.max()),
                pred_vs_sim_max_abs_diff=float(max(abs(r[f'power_pred_{t}'] - r[f'power_sim_{t}']) for r in part1 for t in ('add', 'int', 'pool'))),
                bias_exact_vs_closed_max_abs_diff=float(max(abs(r['bias_exact'] - r['bias_closed_form']) for r in part1)))
    run.save('spill_theory.json', dict(part1_sim_dgps=part1, part2_accg_pairs=part2, summary=summ))
    pd.set_option('display.width', 250)
    print(pd.DataFrame(part1).to_string()); print(p2.describe().to_string()); print(summ, run.stamp)
