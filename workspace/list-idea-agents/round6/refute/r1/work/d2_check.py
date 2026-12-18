"""Refuter r1: D2-1 Corollary 2 (K-way cell iff Hamming ball) by exact rank over all families for K<=3 and K=4;
Lemma 2 exact; boundary laws (zero-probability cells) where the 'iff' fails as a statement about one law."""
import sys, json, itertools, math, random
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from scipy.optimize import linprog
R="/mnt/project-files/list-idea-agents/round6/sandbox"
sys.path.insert(0,R+"/fields/list_experiments/pipeline")
import runstamp
pc=lambda x: bin(x).count("1")
out={}
def topcell_identified(K,J,F):
    n=K; mons=[C for C in range(1<<K) if n-J<=pc(C)<=n]
    E=sp.Matrix([[1 if (C&~A)==0 else 0 for C in mons] for A in F])
    e=sp.Matrix([[1 if C==(1<<K)-1 else 0 for C in mons]])
    return E.rank()==E.col_join(e).rank()
def topcell_identified_np(K,J,F):
    n=K; mons=[C for C in range(1<<K) if n-J<=pc(C)<=n]
    E=np.array([[1.0 if (C&~A)==0 else 0.0 for C in mons] for A in F])
    e=np.array([[1.0 if C==(1<<K)-1 else 0.0 for C in mons]])
    return np.linalg.matrix_rank(E)==np.linalg.matrix_rank(np.vstack([E,e]))
agree={"K<=3_exact":[0,0],"K4_float":[0,0]}
for K in [1,2,3]:
    for J in range(0,K+2):
        U=[A for A in range(1<<K) if pc(A)>=K-J]
        for mask in range(1,1<<(1<<K)):
            F=[A for A in range(1<<K) if (mask>>A)&1]
            a=topcell_identified(K,J,F); b=set(U)<=set(F)
            agree["K<=3_exact"][0]+=1; agree["K<=3_exact"][1]+=int(a==b)
K=4
for J in range(0,5):
    U=[A for A in range(16) if pc(A)>=K-J]
    for mask in range(1,1<<16):
        F=[A for A in range(16) if (mask>>A)&1]
        b=set(U)<=set(F)
        if not b and len(F)>=len(U):  # only families that could identify by count
            pass
        a=topcell_identified_np(K,J,F)
        agree["K4_float"][0]+=1; agree["K4_float"][1]+=int(bool(a)==b)
out["cor2_agreement_total_agree"]=agree

# Boundary law: K=2, J=2, F={ {1},{2},{1,2} } (control-only arm missing, so U_2 not in F).
# LP sharp interval of mu_12 at (a) a full-support law, (b) a law with Y=0 a.s., (c) degenerate Y=J,Z=(1,1).
def lp_interval(K,J,F,p):
    cells=[(y,z) for y in range(J+1) for z in range(1<<K)]
    Aeq=[];beq=[]
    for A in F:
        for t in range(J+K+1):
            row=[1.0 if y+pc(z&A)==t else 0.0 for (y,z) in cells]
            Aeq.append(row); beq.append(sum(p[i] for i,c in enumerate(cells) if row[i]))
    Aeq.append([1.0]*len(cells)); beq.append(1.0)
    c=np.array([1.0 if z==(1<<K)-1 else 0.0 for (y,z) in cells])
    lo=linprog(c,A_eq=Aeq,b_eq=beq,bounds=(0,None),method="highs"); hi=linprog(-c,A_eq=Aeq,b_eq=beq,bounds=(0,None),method="highs")
    return [round(float(lo.fun),6),round(float(-hi.fun),6)]
K,J=2,2; F=[1,2,3]
def law(fn):
    cells=[(y,z) for y in range(J+1) for z in range(1<<K)]
    p=np.array([fn(y,z) for y,z in cells],float); return p/p.sum()
pz={0:.56,1:.24,2:.14,3:.06}  # z bit0=item1 (.3), bit1=item2 (.2), independent
full=law(lambda y,z: pz[z]*math.comb(2,y)*.25)
y0=law(lambda y,z: pz[z]*(y==0))
degen=law(lambda y,z: float(y==J and z==3))
nobothY0=law(lambda y,z: (y==0)*{0:.5,1:.3,2:.2,3:0}[z])
out["boundary_K2J2_no_control_arm"]={"full_support_truth_.06":lp_interval(K,J,F,full),
  "Y=0_as_truth_.06":lp_interval(K,J,F,y0),"degenerate_Y=J_Z=11_truth_1":lp_interval(K,J,F,degen),
  "Y=0_as_no_joint_holders_truth_0":lp_interval(K,J,F,nobothY0)}
with runstamp.Run(__file__, root="/mnt/project-files/list-idea-agents/round6/refute/r1/results") as run:
    run.save("d2_check.json",out)
print(json.dumps(out,indent=1))
