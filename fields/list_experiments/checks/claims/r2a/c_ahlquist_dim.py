# Run: python3 c_ahlquist_dim.py. 2026-12-13 printed: DiM bias liars -lam*pi exact; top-biased 3% p(1-pi), uniform 3% p(1/2-pi) exact; Bin(4,.5) controls ML limit -0.0096 (pi .05), -0.0974 (pi .2). The "designed low-variance controls" ML rows are misspecified-ML artefacts (ML no error -0.05, -0.2), not error effects.
"""Check le-W2781040951 R1: 'DiM is unbiased if measurement error is uncorrelated with treatment; it does not need
no liars'. Exact population DiM under (a) liars, (b) top-biased error, (c) uniform error; plus the large-sample
limit of the binomial ICT-MLE (no covariates, Y0|Z ~ Bin(J, p_z)) under top-biased error (record Q1)."""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom

def pop(J, pi, q, lam=0.0, p_top=0.0, p_unif=0.0):
    """q: control count dist (len J+1), Y0 independent of Z. Returns observed control and treatment dists."""
    q = np.asarray(q, float)
    t_clean = np.zeros(J + 2)
    t_clean[:J + 1] += q * (1 - pi)            # non-holders
    t_clean[:J + 1] += q * pi * lam            # liars report Y0
    t_clean[1:] += q * pi * (1 - lam)          # truthful holders
    c = (1 - p_top - p_unif) * q; c[J] += p_top; c += p_unif / (J + 1)
    t = (1 - p_top - p_unif) * t_clean; t[J + 1] += p_top; t += p_unif / (J + 2)
    return c, t

def dim(J, c, t):
    return np.arange(J + 2) @ t - np.arange(J + 1) @ c

def ml_limit(J, c, t):
    """Maximise expected log-lik of the Imai binomial model (params pi, p0, p1) under the true observed dists."""
    y0, y1 = np.arange(J + 1), np.arange(J + 2)
    def nll(th):
        pi, p0, p1 = 1 / (1 + np.exp(-th))
        fc = (1 - pi) * binom.pmf(y0, J, p0) + pi * binom.pmf(y0, J, p1)
        ft = np.zeros(J + 2)
        ft[:J + 1] += (1 - pi) * binom.pmf(y0, J, p0)
        ft[1:] += pi * binom.pmf(y0, J, p1)
        return -(c @ np.log(fc + 1e-300) + t @ np.log(ft + 1e-300))
    best = None
    for s in [(-2, 0, 0), (0, 0, 0), (-3, -1, 1), (-1, 1, -1), (1, 0, 0)]:
        r = minimize(nll, np.array(s, float), method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-13, maxiter=20000))
        if best is None or r.fun < best.fun: best = r
    return 1 / (1 + np.exp(-best.x[0]))

if __name__ == '__main__':
    J = 4
    for name, q in [('Bin(4,.5) controls', binom.pmf(range(J + 1), J, 0.5)),
                    ('designed low-variance controls', np.array([0.0, 0.1, 0.8, 0.1, 0.0]))]:
        print('##', name)
        for pi in [0.05, 0.2, 0.5]:
            c, t = pop(J, pi, q, lam=0.2); b_l = dim(J, c, t) - pi
            c, t = pop(J, pi, q, p_top=0.03); b_t = dim(J, c, t) - pi; m_t = ml_limit(J, c, t) - pi
            c, t = pop(J, pi, q, p_unif=0.03); b_u = dim(J, c, t) - pi; m_u = ml_limit(J, c, t) - pi
            c, t = pop(J, pi, q); m_0 = ml_limit(J, c, t) - pi
            print(f'pi={pi}: DiM bias liars(20% of holders)={b_l:+.4f} [formula -lam*pi={-0.2*pi:+.4f}]; '
                  f'top-biased 3%: DiM {b_t:+.4f} [p(1-pi)={0.03*(1-pi):+.4f}] ML {m_t:+.4f}; '
                  f'uniform 3%: DiM {b_u:+.4f} [p(1/2-pi)={0.03*(0.5-pi):+.4f}] ML {m_u:+.4f}; ML no error {m_0:+.4f}')
