"""Plain and centred (control-variate) moment estimators for the prejudice pair (lists 3 and 4), three samples.
Analytic SEs: Neyman for P11; delta method for the association from the cell means of (RA RB, RA, RB).
Usage: python3 -I moment_waves.py <out.json>"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from coverage_sim import load

S = {(0, 0): 1, (1, 0): -1, (0, 1): -1, (1, 1): 1}


def est(df, a=3, b=4, beta=None):
    tA = df[f'list{a}treat'].values.astype(int); tB = df[f'list{b}treat'].values.astype(int)
    rA = df[f'list{a}N'].values.astype(float); rB = df[f'list{b}N'].values.astype(float)
    V = np.c_[rA * rB, rA, rB]
    means, covs, ns = {}, {}, {}
    for c in S:
        m = (tA == c[0]) & (tB == c[1]); means[c] = V[m].mean(0); covs[c] = np.cov(V[m].T); ns[c] = m.sum()
    # contrasts: P11 coefficient vector on (prod, RA, RB) cell means; marginals pi_A, pi_B averaged over the other arm
    g = {c: np.zeros(3) for c in S}
    if beta is None:
        # choose beta minimising var of sum_c s_c (prod - b1 RA - b2 RB)
        Sxx = sum(covs[c][1:, 1:] / ns[c] for c in S); Sxy = sum(covs[c][1:, 0] / ns[c] for c in S)
        beta = np.linalg.solve(Sxx, Sxy)
    p11 = sum(S[c] * (means[c][0] - beta @ means[c][1:]) for c in S)
    piA = 0.5 * ((means[(1, 0)][1] - means[(0, 0)][1]) + (means[(1, 1)][1] - means[(0, 1)][1]))
    piB = 0.5 * ((means[(0, 1)][2] - means[(0, 0)][2]) + (means[(1, 1)][2] - means[(1, 0)][2]))
    # gradient of (p11, cov) wrt each cell's mean vector
    gp = {c: S[c] * np.r_[1, -beta] for c in S}
    dA = {(1, 0): .5, (0, 0): -.5, (1, 1): .5, (0, 1): -.5}; dB = {(0, 1): .5, (0, 0): -.5, (1, 1): .5, (1, 0): -.5}
    gc = {c: gp[c] - np.r_[0, dA[c] * piB, dB[c] * piA] for c in S}
    v11 = sum(gp[c] @ covs[c] @ gp[c] / ns[c] for c in S); vc = sum(gc[c] @ covs[c] @ gc[c] / ns[c] for c in S)
    return dict(p11=float(p11), p11_se=float(np.sqrt(v11)), cov=float(p11 - piA * piB), cov_se=float(np.sqrt(vc)),
                piA=float(piA), piB=float(piB), beta=[float(x) for x in beta])


out = {}
for w in ('main', 'rep', 'pooled'):
    df = load(w)
    out[w] = dict(n=int(len(df)), plain=est(df, beta=np.zeros(2)), centred=est(df))
    d3, d4 = df.direct3.values, df.direct4.values
    out[w]['direct'] = dict(p11=float((d3 * d4).mean()), cov=float((d3 * d4).mean() - d3.mean() * d4.mean()),
                            phi=float(np.corrcoef(d3, d4)[0, 1]), pi3=float(d3.mean()), pi4=float(d4.mean()))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
for w, v in out.items():
    print(w, v['n'], {k: round(x, 3) for k, x in v['plain'].items() if k != 'beta'}, {k: round(x, 3) for k, x in v['centred'].items() if k != 'beta'}, {k: round(x, 3) for k, x in v['direct'].items()})
