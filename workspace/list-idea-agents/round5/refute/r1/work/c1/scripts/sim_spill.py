"""c1-SPILL simulation (revised ADEMP plan in NOTES.md)."""
import math
import numpy as np
from common import *
from runstamp import Run
from c1spill import dd_joint, spill_test

J = 4; PW = 0.45; n = 1000


def draw(model, s, rng):
    W1 = rng.binomial(J, PW, n); W2 = rng.binomial(J, PW, n)
    u = rng.random(n)
    Z1 = (u < 0.2).astype(int)
    Z2 = np.where(Z1 == 1, rng.random(n) < 0.04 / 0.2, rng.random(n) < 0.16 / 0.8).astype(int)  # P(Z2)=0.2, P(both)=0.04
    T1 = (rng.random(n) < 0.5).astype(int); T2 = (rng.random(n) < 0.5).astype(int)
    M = rng.random(n) < s
    A1 = np.zeros(n, int); A2 = np.zeros(n, int); B1 = np.zeros(n, int)
    if model == 'add':      # list 2 shown -> list 1 control count +1, any own arm (one-directional)
        A1 = (M & (W1 < J)).astype(int)
    elif model == 'int':    # only when both lists are shown
        B1 = (M & (W1 < J)).astype(int)
    elif model == 'bi':     # two-way additive on the same respondents
        A1 = (M & (W1 < J)).astype(int); A2 = (M & (W2 < J)).astype(int)
    Y1 = W1 + T1 * Z1 + T2 * A1 + T1 * T2 * B1
    Y2 = W2 + T2 * Z2 + T1 * A2
    return Y1, Y2, T1, T2


def bias_closed(model, s):
    pe = 1 - PW ** J
    return {'none': 0.0, 'add': 0.0, 'int': s * pe * (J * PW + 0.2), 'bi': s * pe * pe}[model]


if __name__ == '__main__':
    seed = 5150
    rng = np.random.default_rng(seed)
    cells = [('none', 0.0, 2000)] + [(m, s, 1000) for m in ('add', 'int', 'bi') for s in (0.02, 0.05, 0.10, 0.20)]
    with Run(__file__, data=[], seed=seed, root=RESULTS) as run:
        res = []
        for model, s, R in cells:
            rej = {'add': 0, 'int': 0, 'pool': 0}; dds = []
            for _ in range(R):
                Y1, Y2, T1, T2 = draw(model, s, rng)
                dds.append(dd_joint(Y1, Y2, T1, T2))
                p, _ = spill_test(Y1, T1, T2, 499, rng)
                for k in rej:
                    rej[k] += p[k] <= 0.05
            dds = np.array(dds)
            row = dict(model=model, s=s, R=R, bias_closed=round(bias_closed(model, s), 4),
                       bias_sim=round(dds.mean() - 0.04, 4), bias_sim_mcse=round(dds.std(ddof=1) / math.sqrt(R), 4),
                       dd_sd=round(dds.std(ddof=1), 4), true_joint=0.04)
            for k, c in rej.items():
                pr = c / R; row['rej_' + k] = round(pr, 4); row['rej_' + k + '_mcse'] = round(math.sqrt(pr * (1 - pr) / R), 4)
            res.append(row); print(row, flush=True)
        run.save('sim_spill.json', res)
