"""E4c. Closed-form check: with no design effect and no liars, in design D4
   P(both) = (E[Y_AB^2] - E[Y_A^2] - E[Y_B^2] + E[Y_0^2]) / 2,
and with a design effect common to the three treated arms the estimator equals P(both) + (E[y0^2] - E[y1^2]) / 2
(a 3% one-item drop gives +0.029 here). Liars bias it too.
Run: python e4c_moment_check.py
"""
import numpy as np
import e4_joint_traits as E

for name, kw in (("clean", {}), ("rho-0.4", {"rho": -0.4}), ("common DE .03, liars .10", {"de": .03, "liar": .10}),
                 ("common DE .03, no liars", {"de": .03})):
    J, (q0, qA, qB, qAB), t = E.simulate(**kw)
    m2 = lambda q: (np.arange(len(q)) ** 2) @ q
    est = (m2(qAB) - m2(qA) - m2(qB) + m2(q0)) / 2
    print(f"{name:28s} truth P(both) {t['P_both']:.4f}  moment estimator {est:.4f}")
