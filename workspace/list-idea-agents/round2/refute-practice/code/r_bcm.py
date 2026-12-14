"""Independent check of F5-3 with BCM's own inputs: V(Y0)=0.75, cov(Y0,D*)=0.025, pi*=0.5, delta=0.1, N=2000.
Builds a superpopulation with EXACTLY those moments (joint pmf of (Y0,D*)), then Monte Carlo under
(a) fixed sample re-randomised, (b) fresh iid sample each replication."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(11)
N, pi, V, C = 2000, 0.5, 0.75, 0.025
# joint pmf over y0 in 0..3, d in {0,1}: start from Bin(3,.5) indep, tilt to hit cov
ys = np.arange(4)
b = np.array([1, 3, 3, 1]) / 8
def pmf(t):
    p1 = b * np.exp(t[0] * ys + t[1] * ys**2); p1 /= p1.sum()   # y0 | d=1
    p0 = b * np.exp(t[2] * ys + t[3] * ys**2); p0 /= p0.sum()   # y0 | d=0
    return p0, p1
def loss(t):
    p0, p1 = pmf(t); m = 0.5 * (p0 + p1)
    mu = (m * ys).sum(); var = (m * ys**2).sum() - mu**2
    cov = 0.5 * (p1 * ys).sum() - mu * 0.5
    return (var - V)**2 + (cov - C)**2 + 1e-4 * (mu - 1.5)**2
t = minimize(loss, np.zeros(4), method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-16, 'maxiter': 20000}).x
p0, p1 = pmf(t); m = 0.5 * (p0 + p1)
mu = (m * ys).sum(); print('achieved V', (m*ys**2).sum()-mu**2, 'cov', 0.5*(p1*ys).sum()-mu*0.5)
def draw(n):
    d = rng.random(n) < pi
    y0 = np.where(d, rng.choice(4, n, p=p1), rng.choice(4, n, p=p0))
    return y0.astype(float), d.astype(float)
def dim(y0, d):
    t = np.zeros(len(y0), bool); t[rng.permutation(len(y0))[:len(y0)//2]] = True
    return (y0[t] + d[t]).mean() - y0[~t].mean()
R = 20000
y0f, df = draw(N)
a = np.array([dim(y0f, df) for _ in range(R)])
bb = np.array([dim(*draw(N)) for _ in range(R)])
eq2 = (pi*(1-pi) + 4*V + 4*C) / (N-1); sup = (2*pi*(1-pi) + 4*V + 4*C) / N
dq = 0.6*0.4/N
print(f'Eq2 SE {100*eq2**.5:.3f}  MC fixed {100*a.std():.3f} (+-{100*a.std()/np.sqrt(2*R):.3f})')
print(f'superpop SE {100*sup**.5:.3f}  MC fresh {100*bb.std():.3f} (+-{100*bb.std()/np.sqrt(2*R):.3f})')
print(f'ratio to direct: Eq2 {eq2/dq:.2f} superpop {sup/dq:.2f}; N to match direct(2000): {2000*eq2/dq:.0f} vs {2000*sup/dq:.0f}')
# RMSE indifference: direct RMSE^2 = delta^2 + Vd(delta); list = Vl. Solve delta where equal, as function of N
for n in [500, 1000, 2000, 5000]:
    for lab, vl in [('Eq2', (pi*(1-pi)+4*V+4*C)/(n-1)), ('superpop', (2*pi*(1-pi)+4*V+4*C)/n)]:
        ds = np.linspace(0, .3, 300001); vd = (pi+ds)*(1-pi-ds)/(n-1)
        k = np.argmin(abs(ds**2 + vd - vl)); print(f'  N={n} {lab}: RMSE-indifferent delta = {100*ds[k]:.2f} pts')
# low variance / negatively correlated controls (Glynn-type): 4V+4C small
for V2, C2 in [(0.15, 0.0), (0.10, -0.05), (0.0, 0.0)]:
    e = pi*(1-pi)+4*V2+4*C2; s = 2*pi*(1-pi)+4*V2+4*C2
    print(f'V={V2} cov={C2}: ratio list/direct Eq2 {e/0.24:.2f} superpop {s/0.24:.2f}  understatement {s/e:.2f}x')
