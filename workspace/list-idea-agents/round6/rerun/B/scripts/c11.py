# C11: b=0 (intervention cannot move control items), p_t in [0,1] so tau in [-1,1]. Closed form (Theorem 2): lambda*=0,
# R* = A^2/n. Consider k * tau_0 (tau_0 = treated-list difference at Neyman allocation, variance A^2/n, cell SDs held fixed).
import numpy as np
from scipy.optimize import minimize_scalar
from common import save
n = 2000; A = 2*np.sqrt(1.12); B = 2*np.sqrt(0.96); b = 0.0
V = A**2/n
R_closed = b**2 + A**2/n  # b^2 <= AB/n branch
def worst(k, lam=0.0):
    # MSE of k*tau_lam: bias (k-1)tau + k(1-lam)beta, |tau|<=1, |beta|<=b; var k^2 (A+|lam|B)^2/n
    return ((abs(k-1)*1 + abs(k)*abs(1-lam)*b)**2) + k**2*(A+abs(lam)*B)**2/n
r = minimize_scalar(lambda k: worst(k), bounds=(0.9,1.0), method="bounded", options={"xatol":1e-14})
k_num = r.x; R_num = r.fun
k_cf = 1/(1+V); R_cf = V/(1+V)
rel = 1 - R_num/R_closed
print(dict(k_num=k_num, k_closed=k_cf, R_closed=R_closed, R_shrunk=R_num, rel_reduction=rel, rel_cf=1-R_cf/R_closed))
# Sensitivity: let cell variances depend on p (C ~ Bin(4,.4), Var C = .96; Var Y_t1 = .96 + p_t(1-p_t)), allocation fixed
# at pi11=pi01=1/2 (Neyman for equal SDs); worst case over (p1,p0) on a grid.
g = np.linspace(0,1,201); P1, P0 = np.meshgrid(g,g)
var = 2*((0.96+P1*(1-P1)) + (0.96+P0*(1-P0)))/n
tau = P1-P0
def wk(k): return np.max((k-1)**2*tau**2 + k**2*var)
r2 = minimize_scalar(wk, bounds=(0.9,1.0), method="bounded", options={"xatol":1e-14})
sens = dict(worst_unshrunk=float(wk(1.0)), worst_shrunk=float(r2.fun), k=float(r2.x), rel=float(1-r2.fun/wk(1.0)))
print(sens)
save({"id":"C11","value":{"k":round(k_num,5),"rel_reduction":rel,"R_closed":R_closed,"R_shrunk":R_num,"p_dependent_variance":sens},"status":"confirmed",
 "note":"Fixed cell SDs (A,B as stated), b=0, |tau|<=1 from p in [0,1]: worst-case MSE of k*tau_0 is (1-k)^2 + k^2 A^2/n, minimised at k=1/(1+A^2/n)=%.5f, giving %.6g vs closed-form A^2/n=%.6g, relative reduction %.5f (claimed 0.00223; k claimed 0.9978). So Theorem 2's closed form is not minimax over all linear estimators once the parameter space is bounded (shrinkage has bounded bias); the gain is tiny (0.22%%). Sensitivity with p-dependent variances (Var C=.96, pi11=pi01=1/2): worst case unshrunk %.6g, shrunk %.6g, relative %.5f." % (k_num, R_num, R_closed, rel, sens["worst_unshrunk"], sens["worst_shrunk"], sens["rel"])})
