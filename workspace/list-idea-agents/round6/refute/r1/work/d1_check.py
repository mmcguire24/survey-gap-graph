"""Refuter r1: independent checks of d1-1 (Prop 1, Prop 2) and d1-2 (Theorem 3). Exact arithmetic where a constant is claimed."""
import sys, json, random
from fractions import Fraction as Fr
import numpy as np, sympy as sp
R="/mnt/project-files/list-idea-agents/round6/sandbox"
sys.path.insert(0,R+"/fields/list_experiments/pipeline")
import runstamp
out={}
rng=random.Random(11)

def randlaw(n, zeros=False):
    w=[Fr(rng.randint(0 if zeros else 1,9)) for _ in range(n)]
    if sum(w)==0: w[0]=Fr(1)
    s=sum(w); return [x/s for x in w]

# ---------- Prop 1: constructive garbling, exact, with r rational (eps=-log r)
def prop1_W(Q0,Q1,r,delta):
    er=1/r
    m=[min(q1,er*q0) for q0,q1 in zip(Q0,Q1)]
    dQ=sum(max(Fr(0),q1-er*q0) for q0,q1 in zip(Q0,Q1))
    assert dQ<=delta
    sm=sum(m); n=len(Q0)
    if sm==0:
        return [Q0,[Fr(1,n)]*n,Q1]
    kap=(1-delta)/sm
    Wb=[x/sm for x in m]
    Wc=[(q1-kap*x)/delta for q1,x in zip(Q1,m)] if delta>0 else [Fr(1,n)]*n
    den=1-(1-delta)*r
    Wa=[(q0-kap*r*x)/den for q0,x in zip(Q0,m)] if den!=0 else [Fr(1,n)]*n
    return [Wa,Wb,Wc]
def Mch(r,delta): return [1-(1-delta)*r,(1-delta)*r,Fr(0)],[Fr(0),1-delta,delta]
p1={"cases":0,"fail":0}
for t in range(3000):
    n=rng.randint(2,6); Q0=randlaw(n,zeros=True); Q1=randlaw(n,zeros=True)
    r=Fr(rng.randint(1,10),10)  # includes r=1 (eps=0)
    dQ=sum(max(Fr(0),q1-q0/r) for q0,q1 in zip(Q0,Q1))
    delta=dQ if t%2==0 else min(Fr(1),dQ+Fr(rng.randint(0,5),10))
    W=prop1_W(Q0,Q1,r,delta); M0,M1=Mch(r,delta)
    ok=all(min(row)>=0 and sum(row)==1 for row in W)
    P0=[sum(M0[k]*W[k][y] for k in range(3)) for y in range(n)]
    P1=[sum(M1[k]*W[k][y] for k in range(3)) for y in range(n)]
    ok=ok and P0==Q0 and P1==Q1
    p1["cases"]+=1; p1["fail"]+= (not ok)
out["prop1_exact_garbling"]=p1

# ---------- Prop 2: equivalence classes; Fisher info strict gap; edge cases
def info(Q0,Q1,pi):
    s=Fr(0)
    for a,b in zip(Q0,Q1):
        g=(1-pi)*a+pi*b
        if g>0: s+=(b-a)**2/g
    return s
def Istar(r,delta,pi):
    return delta/pi+(1-delta)*(1-r)**2/(pi+(1-pi)*r)+(1-(1-delta)*r)/(1-pi)
def listch(f): return list(f)+[Fr(0)], [Fr(0)]+list(f)
def deltaf(f,r):
    Q0,Q1=listch(f); return sum(max(Fr(0),b-a/r) for a,b in zip(Q0,Q1))
p2={"geom_equal":0,"geom_cases":0,"nongeom_strict":0,"nongeom_cases":0,"gapped_equal":0,"gapped_cases":0}
for t in range(300):
    J=rng.randint(1,6); r=Fr(rng.randint(1,9),10); pi=Fr(rng.randint(1,99),100)
    f=[r**k for k in range(J+1)]; s=sum(f); f=[x/s for x in f]
    p2["geom_cases"]+=1; p2["geom_equal"]+= info(*listch(f),pi)==Istar(r,deltaf(f,r),pi)
    g=randlaw(J+1)
    if any(g[k]!=r*g[k-1] for k in range(1,J+1)):
        p2["nongeom_cases"]+=1; p2["nongeom_strict"]+= info(*listch(g),pi)<Istar(r,deltaf(g,r),pi)
    # gapped support: two geometric runs with ratio r separated by a zero
    if J>=2:
        cut=rng.randint(1,J-1); cc=Fr(rng.randint(1,5)); h=[r**k for k in range(cut)]+[Fr(0)]+[cc*r**k for k in range(J-cut)]
        s=sum(h); h=[x/s for x in h]
        p2["gapped_cases"]+=1; p2["gapped_equal"]+= info(*listch(h),pi)==Istar(r,deltaf(h,r),pi)
# J=0 boundary: list is direct question, delta=1
p2["J0_delta"]=str(deltaf([Fr(1)],Fr(1,2)))
out["prop2_exact"]=p2

# ---------- Theorem 3: independent primal (projection) computation
def I_unk(K0,K1,G,pi,lam):
    """K0,K1: |Y| x m column-stochastic; G: m-law. Efficient info for pi, nuisance G (sum h=0), fraction lam treated."""
    K0=np.array(K0,float);K1=np.array(K1,float);G=np.array(G,float)
    A=(1-pi)*K0+pi*K1; g=A@G; d=(K1-K0)@G; m=len(G)
    keep=g>1e-300; A=A[keep]; g=g[keep]; d=d[keep]
    B=np.vstack([np.eye(m-1),-np.ones(m-1)])
    AB=A@B
    H=lam*AB.T@(AB/g[:,None])+(1-lam)*B.T@(B/G[:,None])
    b=lam*AB.T@(d/g)
    return lam*np.sum(d*d/g)-b@np.linalg.solve(H,b), np.sum(d*d/g)
def sup_lam(K0,K1,G,pi):
    from scipy.optimize import minimize_scalar
    res=minimize_scalar(lambda l:-I_unk(K0,K1,G,pi,l)[0],bounds=(1e-6,1-1e-6),method="bounded",options={"xatol":1e-10})
    return -res.fun
nr=np.random.default_rng(5)
t3={"n":0,"min_half_ratio":9,"max_lam_ratio":0}
for t in range(4000):
    m=nr.integers(2,6); ny=nr.integers(2,7)
    K0=nr.dirichlet(np.ones(ny)*nr.choice([0.1,1,5]),size=m).T; K1=nr.dirichlet(np.ones(ny)*nr.choice([0.1,1,5]),size=m).T
    if t%3==0:  # deterministic K0 (adversarial for the lower constant)
        K0=np.zeros((ny,m)); 
        for x in range(m): K0[nr.integers(ny),x]=1
    G=nr.dirichlet(np.ones(m)*nr.choice([0.05,1])); G=np.maximum(G,1e-9); G/=G.sum()
    pi=float(10**nr.uniform(-5,np.log10(0.999))); lam=float(nr.uniform(0.01,0.99))
    Ih,Ik=I_unk(K0,K1,G,pi,0.5)
    if Ik<1e-10: continue
    Il,_=I_unk(K0,K1,G,pi,lam)
    t3["n"]+=1; t3["min_half_ratio"]=min(t3["min_half_ratio"],Ih/Ik); t3["max_lam_ratio"]=max(t3["max_lam_ratio"],Il/(lam*Ik))
out["thm3_random"]=t3
# Lists: sweep including pi->1, tiny f(J), J=1
lst={"min_half_ratio":9,"argmin":None}
for J in range(1,10):
    for r in [0.05,0.2,0.5,0.9,1.0,1.5]:
        f=r**np.arange(J+1); f/=f.sum()
        K0=np.zeros((J+2,J+1)); K1=np.zeros((J+2,J+1))
        for x in range(J+1): K0[x,x]=1; K1[x+1,x]=1
        for pi in [1e-6,1e-3,0.05,0.3,0.7,0.95,0.999999]:
            Ih,Ik=I_unk(K0,K1,f,pi,0.5); q=Ih/Ik
            if q<lst["min_half_ratio"]: lst["min_half_ratio"]=q; lst["argmin"]=[J,r,pi]
out["thm3_lists"]=lst
# OR design closed form, exact with sympy at rational points (sup over lam via sqrt allocation formula)
th,p,l=sp.symbols('theta pi lam',positive=True)
def Iunk_exact(theta,pi_,lam_):
    K0=sp.Matrix([[1,0],[0,1]]); K1=sp.Matrix([[0,0],[1,1]]); G=sp.Matrix([1-theta,theta])
    A=(1-pi_)*K0+pi_*K1; g=A*G; d=(K1-K0)*G
    h=sp.symbols('h'); hv=sp.Matrix([h,-h])
    Q=lam_*sum((d-A*hv)[i]**2/g[i] for i in range(2))+(1-lam_)*sum(hv[i]**2/G[i] for i in range(2))
    hs=sp.solve(sp.diff(Q,h),h)[0]
    return sp.simplify(Q.subs(h,hs)), sp.simplify(sum(d[i]**2/g[i] for i in range(2)))
orr=[]
for theta,pi_ in [(Fr(3,10),Fr(1,10)),(Fr(1,10),Fr(1,1000)),(Fr(9,10),Fr(1,2))]:
    theta=sp.Rational(theta.numerator,theta.denominator); pi_=sp.Rational(pi_.numerator,pi_.denominator)
    q=theta+pi_*(1-theta)
    lam_opt=sp.sqrt(q)/(sp.sqrt(q)+sp.sqrt((1-pi_)*theta))
    Iu,Ik=Iunk_exact(theta,pi_,lam_opt)
    claimed=1/(1+sp.sqrt((1-pi_)*theta/q))**2
    orr.append({"theta":str(theta),"pi":str(pi_),"ratio_minus_claim":str(sp.nsimplify(sp.simplify(Iu/Ik-claimed))),"ratio":float(Iu/Ik)})
out["OR_exact"]=orr
# MC headline: 1/I_unk at J=4, r=0.5, pi=0.2, lam=0.5; DiM n Var
J=4; f=0.5**np.arange(J+1); f/=f.sum()
K0=np.zeros((J+2,J+1)); K1=np.zeros((J+2,J+1))
for x in range(J+1): K0[x,x]=1; K1[x+1,x]=1
Iu,Ik=I_unk(K0,K1,f,0.2,0.5)
ys=np.arange(J+2); g=(0.8*K0+0.2*K1)@f; varg=g@ys**2-(g@ys)**2; varf=f@np.arange(J+1)**2-(f@np.arange(J+1))**2
out["mc_ref"]={"inv_Iunk":1/Iu,"inv_Iknown":1/Ik,"nvar_DiM":varg/0.5+varf/0.5}
# DiM / I_known grid minimum (saturated model remark)
mn=9
for J in [2,4,8]:
    for r in [0.3,0.6,0.9]:
        f=r**np.arange(J+1); f/=f.sum(); K0=np.zeros((J+2,J+1)); K1=np.zeros((J+2,J+1))
        for x in range(J+1): K0[x,x]=1; K1[x+1,x]=1
        for pi in [0.01,0.1,0.3]:
            g=((1-pi)*K0+pi*K1)@f; ys=np.arange(J+2); xs=np.arange(J+1)
            vg=g@ys**2-(g@ys)**2; vf=f@xs**2-(f@xs)**2
            Idim=1/(np.sqrt(vg)+np.sqrt(vf))**2
            d=(K1-K0)@f; Ik=np.sum(d*d/g); mn=min(mn,Idim/Ik)
out["dim_over_known_min"]=mn
with runstamp.Run(__file__, root="/mnt/project-files/list-idea-agents/round6/refute/r1/results") as run:
    run.save("d1_check.json",out)
print(json.dumps(out,indent=1,default=str))
