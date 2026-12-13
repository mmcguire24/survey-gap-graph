# Run: python3 c_lattice.py. 2026-12-13 printed: E[Y0|X]/J = 0.3343 0.5433 0.7522, logit -0.6886 0.1735 1.1103, second difference 0.0747; RIS16 delta 0.05 TV (0.3939, 0.6184) mean (0.3684, 0.4684).
"""Lattice checks on seed/profile.json.
(1) LA.control_betabinomial 'implies' LA.control_binomial_mean: counterexample with X in {0,1,2}.
(2) LA.bounded_design_effect merges a share (TV) bound and a mean bound: compare bounds at the same delta.
(3) LA.no_liars formal 'R(t) = Y(0) + Z' also forces no design effect (checked as a statement, see NOTES)."""
import numpy as np
from common import L, load_lists
expit = lambda u: 1 / (1 + np.exp(-u)); logit = lambda p: np.log(p / (1 - p))
J = 4
X = np.array([0., 1., 2.])
beta = (-2.0, 2.0)                 # P(Z=1|X) = expit(-2 + 2X)
psi0, psi1 = (-1.0, 0.0), (1.5, 0.0)  # Y0|X,Z ~ BB(J, expit(psi_z0 + psi_z1 X), rho): mean depends on Z only
pz = expit(beta[0] + beta[1] * X)
m = (1 - pz) * expit(psi0[0] + psi0[1] * X) + pz * expit(psi1[0] + psi1[1] * X)   # E[Y0|X]/J
lg = logit(m)
print('E[Y0|X]/J =', np.round(m, 4), ' logit =', np.round(lg, 4), ' second difference =', round(lg[2] - 2 * lg[1] + lg[0], 4))
print('binomial-logit mean needs logit linear in X: second difference 0 -> fails' if abs(lg[2] - 2 * lg[1] + lg[0]) > 1e-6 else 'linear')
# (2) TV vs mean at the same delta
for d in load_lists():
    if d.key in ('RIS16', 'RIS16_yes', 'AMJ14_1', 'KCG97_1', 'HM09'):
        for delta in (0.05, 0.1):
            tv = L.bounds(d, [L.DesignEffectTV(delta), L.NoLiars(), L.NoFalseConfessions()])
            mn = L.bounds(d, [L.DesignEffectMean(delta), L.NoLiars(), L.NoFalseConfessions()])
            f = lambda r: (round(r.lower, 4), round(r.upper, 4)) if r.feasible else 'refuted'
            print(d.key, 'delta', delta, 'TV', f(tv), 'mean', f(mn))
