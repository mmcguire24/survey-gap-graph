"""r2 refuter checks for d4-1. Models: (T1) no design effect, no liars, no false confessions, A2; (T2) design effect
via intervention moving controls, no liars, no false confessions. Never both relaxed."""
import sys, os, json
R6="/mnt/project-files/list-idea-agents/round6"
sys.path[:0]=[R6+"/sandbox/fields/list_experiments/pipeline"]
import numpy as np, listdata as L
from runstamp import Run
from scipy.linalg import null_space
rng=np.random.default_rng(5)

def crb(J, x1, x0, pis, constraint):
    """Type parametrisation x_t[y,s]=P(C=y,S=s) in arm t (flattened, 2(J+1)). Cells: (1,1)->Q1,(0,1)->Q0,(1,0)->P1,(0,0)->P0.
    Returns CR bound for tau = sum_y x1[y,1]-x0[y,1] under simplex + constraint ('mean': E_P1 C = E_P0 C; 'marg': P1=P0)."""
    K=4*(J+1)
    def maps(x):
        x=x.reshape(J+1,2); P=x.sum(1); Q=np.zeros(J+2); Q[:-1]+=x[:,0]; Q[1:]+=x[:,1]; return P,Q
    # Jacobians (linear maps)
    MP=np.zeros((J+1,K//2)); MQ=np.zeros((J+2,K//2))
    for y in range(J+1):
        MP[y,2*y]=MP[y,2*y+1]=1; MQ[y,2*y]=1; MQ[y+1,2*y+1]=1
    P1,Q1=maps(x1); P0,Q0=maps(x0)
    Z=np.zeros_like
    blocks=[(np.hstack([MQ,Z(MQ)]),Q1,pis[0]),(np.hstack([Z(MQ),MQ]),Q0,pis[1]),
            (np.hstack([MP,Z(MP)]),P1,pis[2]),(np.hstack([Z(MP),MP]),P0,pis[3])]
    I=sum(p*M.T@np.diag(1/v)@M for M,v,p in blocks if p>0)
    cons=[np.r_[np.ones(K//2),np.zeros(K//2)], np.r_[np.zeros(K//2),np.ones(K//2)]]
    ys=np.repeat(np.arange(J+1),2)
    if constraint=="mean": cons.append(np.r_[ys,-ys])
    if constraint=="marg":
        for y in range(J): cons.append(np.r_[MP[y],-MP[y]])
    U=null_space(np.array(cons))
    g=np.r_[np.tile([0,1],J+1),-np.tile([0,1],J+1)]
    gu=U.T@g; Iu=U.T@I@U
    return float(gu@np.linalg.solve(Iu,gu))
def varQ(x,J):
    x=x.reshape(J+1,2); Q=np.zeros(J+2); Q[:-1]+=x[:,0]; Q[1:]+=x[:,1]; y=np.arange(J+2); m=y@Q; return ((y-m)**2)@Q

with Run(__file__, data=[L.LISTS_PATH], seed=5, root=os.path.dirname(os.path.abspath(__file__))+"/results") as run:
    res={}
    # T1 independent check incl. very unequal arm variances and skewed type distributions
    errs=[]; n=0
    for it in range(400):
        J=int(rng.integers(1,6))
        def draw():
            x=rng.dirichlet(np.full(2*(J+1), float(rng.choice([0.3,1,5]))))+1e-6; return (x/x.sum()).reshape(J+1,2)
        x1=draw(); 
        for cons in ["mean","marg"]:
            if cons=="mean":
                # x0 with the same mean of C: tilt x0 until means match
                for _ in range(200):
                    x0=draw(); ys=np.arange(J+1)
                    m1=ys@x1.sum(1); 
                    # adjust: mix with a point mass type to match mean
                    if J==0: break
                    m0=ys@x0.sum(1)
                    tgt=np.zeros((J+1,2)); 
                    if m0<m1: tgt[J,:]=[.5,.5]; mt=J
                    else: tgt[0,:]=[.5,.5]; mt=0
                    w=(m1-m0)/(mt-m0) if mt!=m0 else 0
                    if 0<=w<0.9: x0=(1-w)*x0+w*tgt; break
            else:
                P=x1.sum(1); s=rng.random(J+1)*0.98+0.01; x0=np.c_[P*(1-s),P*s]
            pis=rng.dirichlet(np.ones(4)); 
            v=crb(J,x1,x0,pis,cons); th=varQ(x1,J)/pis[0]+varQ(x0,J)/pis[1]
            pis2=pis.copy(); pis2[2:]*=rng.choice([0.05,20]); 
            v2=crb(J,x1,x0,pis2,cons); th2=varQ(x1,J)/pis2[0]+varQ(x0,J)/pis2[1]
            errs.append(max(abs(v/th-1),abs(v2/th2-1))); n+=1
    res["T1_fisher"]=dict(n=n,max_rel_err=float(max(errs)))
    # without A2 (no constraint) the control arms do carry information: sanity that the check can fail
    J=2; x1=rng.dirichlet(np.ones(6)).reshape(3,2); x0=rng.dirichlet(np.ones(6)).reshape(3,2); pis=np.full(4,.25)
    res["T1_noA2_control"]=dict(crb=crb(J,x1,x0,pis,"none"), treated_only_formula=float(varQ(x1,J)/.25+varQ(x0,J)/.25))
    # real-data ratios
    rd=[]
    for k in L.datasets():
        d=L.load(k,"raw"); n0=np.array(d["n0"],float); n1=np.array(d["n1"],float)
        y0=np.arange(len(n0)); y1=np.arange(len(n1)); q0=n0/n0.sum(); q1=n1/n1.sum()
        s0=np.sqrt(((y0-y0@q0)**2)@q0); s1=np.sqrt(((y1-y1@q1)**2)@q1)
        rd.append(dict(key=k,s1=s1,s0=s0,bal=2*(1+s0**2/s1**2),ney=(1+s0/s1)**2,bstar=np.sqrt(4*s1*s0/2000)))
    for f in ["bal","ney","bstar"]:
        a=np.array([r[f] for r in rd]); res["real_"+f]=[float(np.median(a)),float(a.min()),float(a.max())]
    # textbook check: interaction vs main effect with equal SDs is exactly 4 (balanced)
    res["equal_sd_ratio"]=2*(1+1)
    # T2: closed form vs dense deterministic grid over lambda (Neyman allocation optimal for fixed lambda)
    def closed(A,B,b,n):
        if b*b<=A*B/n: return 0.0,b*b+A*A/n
        lam=(b*b-A*B/n)/(b*b+B*B/n); return lam,(A+B)**2*b*b/(n*b*b+B*B)
    gaps=[]
    for A,B in [(2.1,1.9),(1.6,1.0),(2.2,2.2),(1.0,3.0)]:
        for b in np.r_[0,np.geomspace(1e-3,2,40)]:
            lam=np.linspace(-1,2,300001); R=(1-lam)**2*b*b+(A+np.abs(lam)*B)**2/2000
            lc,Rc=closed(A,B,b,2000); gaps.append(float(R.min()/Rc-1))
    res["T2_grid_min_gap"]=min(gaps)
    # T2 'exactly' claim in a bounded parameter space: shrink tau_lambda by k; tau in [-1,1] (p in [0,1])
    A,B,n=2*np.sqrt(4*.4*.6+.2*.8),2*np.sqrt(4*.4*.6),2000
    out=[]
    for b in [0.0,0.05,0.1]:
        lc,Rc=closed(A,B,b,n)
        best=(Rc,1.0,lc)
        for lam in np.linspace(0,1,201):
            V=(A+lam*B)**2/n
            for k in np.linspace(0.9,1.0,1001):
                for taumax in [1.0]:
                    R=((1-k)*taumax+k*(1-lam)*b)**2+k*k*V
                    if R<best[0]: best=(R,k,lam)
        out.append(dict(b=b,R_closed=Rc,R_shrunk=best[0],k=best[1],lam=best[2],rel_gain=1-best[0]/Rc))
    res["T2_shrinkage_bounded_space"]=out
    run.save("d4_check.json",res); print(json.dumps(res,indent=0,default=float))
