# Run: python fields/list_experiments/checks/le_c2_lp.py (needs scipy; about 3 minutes). Result 2026-12-13: tested 300, max |LP - formula| 0.00074 (= grid step on p); true prevalence inside the bounds in every population.
# LE-C2 check: sharp identified set of prevalence under ceiling/floor liars + top-biased error share p <= pbar,
# by linear programming over latent types, vs the closed form [ (DiM-m)/(1-m), U_BI ], m=min(pbar,P0(J),P1(J+1)).
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(7); J=3
def observed(pi,qbar,q,p):
    # pi[y,z]; ceiling liars mass a=qbar*pi[J,1]; floor liars b=q*pi[0,1]
    a=qbar*pi[J,1]; b=q*pi[0,1]
    P0=pi[:,0]+pi[:,1]
    P1=np.zeros(J+2)
    for y in range(J+1):
        P1[y]+=pi[y,0]; P1[y+1]+=pi[y,1]
    P1[J+1]-=a; P1[J]+=a; P1[1]-=b; P1[0]+=b
    P0=(1-p)*P0; P0[J]+=p; P1=(1-p)*P1; P1[J+1]+=p
    return P0,P1
def lp_bounds(P0,P1,p):
    # variables: pi[y,z] (2(J+1)), a, b ; constraints on true (corrected) distributions
    n=2*(J+1)+2; ia=n-2; ib=n-1; idx=lambda y,z:2*y+z
    Aeq=[];beq=[]
    P0s=(P0-p*np.eye(J+1)[J])/(1-p); P1s=(P1-p*np.eye(J+2)[J+1])/(1-p)
    if P0s.min()<-1e-12 or P1s.min()<-1e-12: return None
    for y in range(J+1):
        r=np.zeros(n); r[idx(y,0)]=1; r[idx(y,1)]=1; Aeq.append(r); beq.append(P0s[y])
    for y in range(J+2):
        r=np.zeros(n)
        if y<=J: r[idx(y,0)]+=1
        if y>=1: r[idx(y-1,1)]+=1
        if y==J+1: r[ia]-=1
        if y==J: r[ia]+=1
        if y==1: r[ib]-=1
        if y==0: r[ib]+=1
        Aeq.append(r); beq.append(P1s[y])
    Aub=[];bub=[]
    r=np.zeros(n); r[ia]=1; r[idx(J,1)]=-1; Aub.append(r); bub.append(0)
    r=np.zeros(n); r[ib]=1; r[idx(0,1)]=-1; Aub.append(r); bub.append(0)
    c=np.zeros(n)
    for y in range(J+1): c[idx(y,1)]=1
    out=[]
    for s in (1,-1):
        res=linprog(s*c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*n,method="highs")
        if res.status!=0: return None
        out.append(s*res.fun)
    return out
maxerr=0;tested=0
for trial in range(300):
    pi=rng.dirichlet(np.ones(2*(J+1))).reshape(J+1,2)
    qbar,q=rng.uniform(size=2); p=rng.uniform(0,.15); pbar=p+rng.uniform(0,.15)
    P0,P1=observed(pi,qbar,q,p)
    lo=hi=None
    for pp in np.linspace(0,min(pbar,.999),301):
        b=lp_bounds(P0,P1,pp)
        if b is None: continue
        lo=b[0] if lo is None else min(lo,b[0]); hi=b[1] if hi is None else max(hi,b[1])
    F0=np.cumsum(P0); F1=np.cumsum(P1)
    dim=np.dot(np.arange(J+2),P1)-np.dot(np.arange(J+1),P0)
    UBI=P0[0]+sum(F0[y]-F1[y] for y in range(1,J))+P0[J]
    m=min(pbar,P0[J],P1[J+1])
    flo=(dim-m)/(1-m); fhi=UBI
    tested+=1; maxerr=max(maxerr,abs(lo-flo)/1,abs(hi-fhi))
    tau=pi[:,1].sum()
    assert flo-1e-9<=tau<=fhi+1e-9
print("tested",tested,"max |LP - formula| (grid step on p)",round(maxerr,5))
