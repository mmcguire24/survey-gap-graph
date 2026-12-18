"""r2 refuter checks for D3-IC1 (no design effect in any model here; misreporting of the sensitive item only)."""
import sys, os, json
from fractions import Fraction as Fr
from math import comb
import numpy as np
R6="/mnt/project-files/list-idea-agents/round6"
sys.path[:0]=[R6+"/sandbox/fields/list_experiments/pipeline"]
import listdata as L
from runstamp import Run
from scipy.optimize import minimize

def post(q, pi):
    K=len(q); out=[]
    for r in range(K+1):
        h=pi*(q[r-1] if r>=1 else 0); n=(1-pi)*(q[r] if r<K else 0)
        out.append(None if h+n==0 else h/(h+n))
    return out
def dplus(q,pi):
    m=post(q,pi); return max(m[c+1]-m[c] for c in range(len(q)) if q[c]>0)
def var(q):
    c=np.arange(len(q)); q=np.asarray(q,float); mu=(c*q).sum(); return float(((c-mu)**2*q).sum())
def binom(N1,pi): return [comb(N1,k)*pi**k*(1-pi)**(N1-k) for k in range(N1+1)]

rng=np.random.default_rng(2)
with Run(__file__, data=[L.LISTS_PATH], seed=2, root=os.path.dirname(os.path.abspath(__file__))+"/results") as run:
    res={}
    # T1 a: direct constrained minimisation of Var(C) s.t. D+<=theta on {0..K}, incl. non-integer 1/theta
    tmin=[]
    for theta in [1/2,1/3,0.3,1/4,0.22,1/5]:
        for pi in [0.1,0.3,0.5]:
            K=12; best=np.inf; bq=None
            for s in range(8):
                x0=rng.normal(size=K+1)
                def f(x):
                    q=np.exp(x-x.max()); q/=q.sum(); q[q<1e-12]=0; q/=q.sum()
                    return var(q)+1e3*max(0,dplus(list(q),pi)-theta)
                r=minimize(f,x0,method="Nelder-Mead",options=dict(maxiter=20000,xatol=1e-9,fatol=1e-12))
                if r.fun<best: best=r.fun; bq=r.x
            bound=pi*(1-pi)*(1-theta)/theta
            q=np.exp(bq-bq.max()); q/=q.sum()
            tmin.append(dict(theta=theta,pi=pi,min_var_found=best,bound=bound,ratio=best/bound,
                             Dplus=dplus(list(q),pi)))
    res["T1_direct_min"]=tmin
    res["T1_direct_min_any_below_bound"]=any(t["min_var_found"]<t["bound"]-1e-6 and t["Dplus"]<=t["theta"]+1e-9 for t in tmin)
    # T1 b: exact rational perturbations of binomial: any perturbation keeping D+<=1/N has Var > bound
    pert=0; below=0
    for N in [2,3,4,5]:
        for pi in [Fr(1,5),Fr(1,2),Fr(2,3)]:
            q=binom(N-1,pi)
            for t in range(200):
                i,j=rng.choice(N,2,replace=False) if N>1 else (0,0)
                eps=Fr(int(rng.integers(1,50)),10000)
                qq=list(q); 
                if qq[j]-eps<0: continue
                qq[i]+=eps; qq[j]-=eps
                dp=dplus(qq,pi)
                v=sum(Fr(k)**2*qq[k] for k in range(N))-sum(Fr(k)*qq[k] for k in range(N))**2
                if dp<=Fr(1,N):
                    pert+=1; below+= v<=pi*(1-pi)*(N-1)
    res["T1_exact_perturb"]=dict(perturbations_keeping_IC=pert, with_var_le_bound=below)
    # Corollary 3 with off-path deviation: holders C=1, non-holders C=0. supp R={0,2}; r=1 off path.
    pi=0.3
    covTR=2*pi*(1-pi); varR=4*pi*(1-pi)
    res["C3_offpath_example"]=dict(desc="T=1 => C=1 (R=2); T=0 => C=0 (R=0); holder's only lie r=1 is off path",
        IC_holds_if_offpath_belief_ge=1-0.1, theta=0.1, cor3_requires_theta_ge=covTR/varR,
        cor3_violated_with_offpath_belief_1=bool(covTR>0.1*varR))
    # Real-data audit: reproduce, zero cells, smoothing, bootstrap
    rows=[]
    for k in L.datasets():
        d=L.load(k,"engine"); J=d.J; raw=L.load(k,"raw")
        n0=np.array(raw["n0"],float); 
        if not raw.get("affirmative",True): n0=n0[::-1]
        n1=np.array(raw["n1"],float)
        if not raw.get("affirmative",True): n1=n1[::-1]
        q=n0/n0.sum(); dim=d.dim; pi=min(max(dim,0.01),0.99)
        dp=dplus(list(q),pi)
        qs=(n0+0.5)/(n0+0.5).sum(); dps=dplus(list(qs),pi)
        # bootstrap D+ (control counts and DiM)
        bs=[]
        for b in range(300):
            m0=rng.multinomial(int(n0.sum()),q); m1=rng.multinomial(int(n1.sum()),n1/n1.sum())
            qb=m0/m0.sum(); pb=(np.arange(J+2)@(m1/m1.sum()))-(np.arange(J+1)@qb); pb=min(max(pb,0.01),0.99)
            bs.append(dplus(list(qb),pb))
        rows.append(dict(key=k,J=J,n0=int(n0.sum()),zero_cells=int((n0==0).sum()),min_cell=int(n0.min()),
                         Dplus=dp,ratio=dp*(J+1),Dplus_smoothed=dps,ratio_smoothed=dps*(J+1),
                         boot_lo=float(np.percentile(bs,2.5)),boot_hi=float(np.percentile(bs,97.5))))
    D=np.array([r["Dplus"] for r in rows]); Ds=np.array([r["Dplus_smoothed"] for r in rows])
    R=np.array([r["ratio"] for r in rows]); Rs=np.array([r["ratio_smoothed"] for r in rows])
    nz=[r for r in rows if r["zero_cells"]==0]
    res["real"]=dict(rows=rows, median_Dplus=float(np.median(D)), median_ratio=float(np.median(R)),
        ratio_range=[float(R.min()),float(R.max())], n_zero_cell_datasets=sum(r["zero_cells"]>0 for r in rows),
        median_Dplus_smoothed=float(np.median(Ds)), median_ratio_smoothed=float(np.median(Rs)),
        median_Dplus_no_zero_cells=float(np.median([r["Dplus"] for r in nz])), n_no_zero=len(nz),
        n_boot_lo_below_floor_x1p5=sum(r["boot_lo"]*(r["J"]+1)<1.5 for r in rows),
        n_ratio_lt1=int((R<1-1e-9).sum()))
    run.save("d3_check.json",res)
    print(json.dumps({k:v for k,v in res.items() if k!="real"},indent=0,default=float))
    print(json.dumps({k:v for k,v in res["real"].items() if k!="rows"},indent=0))
    for r in rows: print(r["key"],r["J"],r["n0"],r["zero_cells"],round(r["Dplus"],3),round(r["ratio"],2),round(r["Dplus_smoothed"],3),round(r["boot_lo"],3),round(r["boot_hi"],3))
