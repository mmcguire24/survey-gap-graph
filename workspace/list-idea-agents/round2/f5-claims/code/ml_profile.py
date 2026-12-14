import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom
from c_ahlquist_dim import pop, dim

def ml_limit(J, c, t, grid=np.linspace(0.0005, 0.9995, 400)):
    y0, y1 = np.arange(J + 1), np.arange(J + 2)
    def nll_given(pi, th):
        p0, p1 = 1 / (1 + np.exp(-th))
        fc = (1 - pi) * binom.pmf(y0, J, p0) + pi * binom.pmf(y0, J, p1)
        ft = np.zeros(J + 2); ft[:J + 1] += (1 - pi) * binom.pmf(y0, J, p0); ft[1:] += pi * binom.pmf(y0, J, p1)
        return -(c @ np.log(fc + 1e-300) + t @ np.log(ft + 1e-300))
    prof = []
    for pi in grid:
        best = min((minimize(lambda th: nll_given(pi, th), np.array(s, float), method='Nelder-Mead',
                             options=dict(xatol=1e-9, fatol=1e-12)) for s in [(0, 0), (-1, 2), (1, -1), (0, 3)]),
                   key=lambda r: r.fun)
        prof.append(best.fun)
    i = int(np.argmin(prof))
    return grid[i], np.array(prof)

if __name__ == '__main__':
    J = 4
    cases = [('Bin(4,.5)', binom.pmf(range(J + 1), J, 0.5)),
             ('independent items probs .1,.2,.8,.9', None),
             ('designed low-variance', np.array([0.0, 0.1, 0.8, 0.1, 0.0]))]
    # Poisson-binomial for independent items with unequal probs
    pb = np.array([1.0])
    for pr in [.1, .2, .8, .9]:
        pb = np.convolve(pb, [1 - pr, pr])
    cases[1] = (cases[1][0], pb)
    for name, q in cases:
        print('##', name, np.round(q, 3))
        for pi in [0.05, 0.2]:
            out = []
            for kw in [dict(), dict(p_top=0.03), dict(p_unif=0.03)]:
                c, t = pop(J, pi, q, **kw)
                m, _ = ml_limit(J, c, t)
                out.append((round(dim(J, c, t) - pi, 4), round(m - pi, 4)))
            print(f' pi={pi} (DiM bias, ML-limit bias): none {out[0]}  top 3% {out[1]}  uniform 3% {out[2]}')
