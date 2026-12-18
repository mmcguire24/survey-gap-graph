"""Re-run D3 equilibrium comparison with 20 random starts; NoDesignEffect, NoFalseConfessions built in (as in d3)."""
import sys, os, json
R6="/mnt/project-files/list-idea-agents/round6"
sys.path[:0]=[R6+"/sandbox/fields/list_experiments/pipeline"]
import numpy as np
from math import comb
from runstamp import Run
def post_eq(q, pi, a):
    K=len(q); P1=np.zeros(K+1); P1[1:]+=q*(1-a); P1[:-1]+=q*a
    P0=np.r_[q,0]; tot=pi*P1+(1-pi)*P0
    return np.where(tot>0, pi*P1/np.where(tot>0,tot,1), np.nan)
def equilibrium(q,pi,tmax,a,iters=40000,eta=0.05):
    a=np.array(a,float)
    for _ in range(iters):
        m=post_eq(q,pi,a); g=np.nan_to_num(m[1:]-m[:-1]); new=np.clip(g/tmax,0,1)
        if np.max(np.abs(new-a))<1e-12: break
        a=(1-eta)*a+eta*new
    m=post_eq(q,pi,a); g=np.nan_to_num(m[1:]-m[:-1])
    return a, float(np.max(np.abs(np.clip(g/tmax,0,1)-a)*(q>1e-15)))
rng=np.random.default_rng(3)
with Run(__file__, seed=3, root=os.path.dirname(os.path.abspath(__file__))+"/results") as run:
    out=[]; nlower=0
    for pi in [0.1,0.2,0.4]:
        for J in [3,6]:
            qb=np.array([comb(J,k)*pi**k*(1-pi)**(J-k) for k in range(J+1)])
            V=J*pi*(1-pi); s=((2*V+1)-np.sqrt(4*V+1))/(2*V)
            qg=(1-s)*s**np.arange(400); qg/=qg.sum()
            for tmax in [0.25,0.5,1.0]:
                row=dict(pi=pi,J=J,tmax=tmax)
                for name,q in [("binomial",qb),("geometric",qg)]:
                    shares=[]; res=[]
                    for st in range(20):
                        a0=rng.random(len(q)) if st>1 else np.full(len(q),float(st))
                        a,r=equilibrium(q,pi,tmax,a0); shares.append(float((q*a).sum())); res.append(r)
                    row[name]=[min(shares),max(shares)]; row[name+"_maxres"]=max(res)
                row["binomial_lower"]=row["binomial"][1]<row["geometric"][0]
                nlower+=row["binomial_lower"]; out.append(row); print(row)
    run.save("d3_eq.json",dict(rows=out,n_binomial_lower=nlower,n=len(out)))
    print(nlower,len(out))
