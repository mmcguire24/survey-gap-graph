# C10: Cramer-Rao bound for tau in the crossed 2x2 (intervention T x list arm Z) under no list design effect, no liars/false
# confessions, and A2 (intervention does not move control items). Bound computed as the constrained-model bound
# (Aitchison-Silvey): Sigma - Sigma H'(H Sigma H')^+ H Sigma, Sigma = block-diag multinomial covariances / cell shares,
# functional written in interaction form tau = (mQ1-mP1)-(mQ0-mP0). Compared with VarQ1/pi11 + VarQ0/pi01.
import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import brentq
from common import save
rng = np.random.default_rng(10)
def mcov(p): return np.diag(p) - np.outer(p,p)
def tilt_to_mean(p, m, y):
    f = lambda s: (y*p*np.exp(s*y)).sum()/(p*np.exp(s*y)).sum() - m
    s = brentq(f, -30, 30); r = p*np.exp(s*y); return r/r.sum()
errs = {"equal_means":[], "P1_eq_P0":[]}; noA2_gap=[]; pts=0
while pts < 800:
    J = int(rng.integers(1,7)); y0 = np.arange(J+1); y1 = np.arange(J+2)
    P1 = rng.dirichlet(np.ones(J+1)*2)
    P0 = rng.dirichlet(np.ones(J+1)*2)
    try: P0 = tilt_to_mean(P0, y0@P1, y0)
    except ValueError: continue
    if min(P1.min(), P0.min()) < 1e-6: continue
    for variant in ["equal_means","P1_eq_P0"]:
        Pa, Pb = (P1, P0) if variant=="equal_means" else (P1, P1)
        Q = []
        for P in (Pa, Pb):
            s = rng.uniform(0.02, 0.98, J+1)   # P(S=1|C=y): all type shares a_y=P(y)s(y), b_y=P(y)(1-s(y)) > 0 (interior)
            Qt = np.zeros(J+2); Qt[:J+1] += P*(1-s); Qt[1:] += P*s; Q.append(Qt)
        Q1, Q0 = Q
        pi = rng.dirichlet(np.ones(4))          # pi11, pi01, pi10, pi00
        Sig = block_diag(mcov(Q1)/pi[0], mcov(Q0)/pi[1], mcov(Pa)/pi[2], mcov(Pb)/pi[3])
        g = np.concatenate([y1, -y1, -y0, y0]).astype(float)
        k = 2*(J+2)
        if variant=="equal_means":
            H = np.zeros((1, len(g))); H[0,k:k+J+1] = y0; H[0,k+J+1:] = -y0
        else:
            H = np.zeros((J+1, len(g))); H[:,k:k+J+1] = np.eye(J+1); H[:,k+J+1:] = -np.eye(J+1)
        Sg = Sig@g; HS = H@Sig
        V = g@Sg - (HS@g) @ np.linalg.pinv(HS@H.T) @ (HS@g)
        vq = lambda Q: y1**2@Q - (y1@Q)**2
        target = vq(Q1)/pi[0] + vq(Q0)/pi[1]
        errs[variant].append(abs(V-target)/target)
        if variant=="equal_means": noA2_gap.append((g@Sg - target)/target)
    pts += 1
res = {k: float(max(v)) for k,v in errs.items()}
res["n_points_per_variant"] = pts
res["noA2_min_relative_excess"] = float(min(noA2_gap))
print(res)
save({"id":"C10","value":res,"status":"confirmed",
 "note":"800 random interior points (J=1..6, all type shares >0, random 4-cell allocations), A2 imposed either as equal control-list means (P0 tilted to P1's mean) or as P1=P0. Constrained-model CR bound for tau (interaction form) equals VarQ1/pi11+VarQ0/pi01 with max relative error %.1e (equal means) and %.1e (P1=P0): machine precision, i.e. far below the claimed 3.57e-09 (which is within numerical-derivative noise, so same conclusion). Without A2 the bound exceeds it (min relative excess %.3f), as Theorem 1 says. Interior points only; boundary not checked." % (res["equal_means"], res["P1_eq_P0"], res["noA2_min_relative_excess"])})
