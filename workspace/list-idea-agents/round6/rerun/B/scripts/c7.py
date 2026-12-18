# C7: C = T (perfectly correlated control count), pi = 0.3. Model: R = C + S, misreport only the sensitive item, no design effect.
from fractions import Fraction as F
from common import save
pi = F(3,10)
# joint law under truth: (T,C) in {(1,1),(0,0)}; truthful R = C+T in {2,0}
ER = 2*pi; VarR = 4*pi*(1-pi); CovTR = 2*pi*(1-pi)
ratio = CovTR/VarR
# Corollary 3 bound: pi(1-pi)+Cov(T,C) <= theta (Var C + pi(1-pi) + 2Cov(T,C)) -> theta >= Cov(T,R)/Var(R)
covTC = pi*(1-pi); varC = pi*(1-pi)
theta_min_cor3 = (pi*(1-pi)+covTC)/(varC+pi*(1-pi)+2*covTC)
# IC check with posteriors mu(0)=0, mu(2)=1 (on path), mu(1)=b off path.
def ic(theta, b):
    # holder (C=1): truthful R=2 (mu=1) vs omit R=1 (mu=b): truthful iff 1 - b <= theta
    holder = (1 - b) <= theta
    # non-holder (C=0): truthful R=0 (mu=0) vs confess R=1 (mu=b): truthful iff b - 0 >= -theta (always)
    non = (b - 0) >= -theta
    return holder and non
theta = F(1,10)
res = {"ratio": float(ratio), "theta_min_cor3": float(theta_min_cor3),
       "IC_theta0.1_offpath1": ic(theta, F(1)), "IC_theta0.1_offpath0.5": ic(theta, F(1,2)),
       "min_offpath_belief_for_IC_at_0.1": float(1-theta)}
print(res)
save({"id":"C7","value":res,"status":"confirmed",
 "note":"C=T, pi=.3: truthful R in {0,2}; Cov(T,R)/Var(R)=0.42/0.84=0.5 exactly, so Corollary 3 demands theta>=0.5. R=1 is off path (no type reaches it truthfully), so IC depends on the off-path belief b=mu(1): holders truthful iff b>=1-theta, non-holders always. With b=1, truthful IC holds at theta=0.1 (indeed any theta>0). Holds only for off-path beliefs b>=0.9 at theta=0.1; with e.g. b=0.5 it fails. The gap: the proof's step that deviations land on path (q(c)>0) uses C independent of T, which Corollary 3 drops."})
