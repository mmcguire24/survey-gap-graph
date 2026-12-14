import sys, numpy as np
sys.path.insert(0,'.')
from channels import partitions, coarse_bounds
rng=np.random.default_rng(1)
for J in (2,3):
    parts=[B for B in partitions(list(range(J+2))) if [J+1] not in B]
    pts=[]
    for it in range(1500):
        a=rng.choice([0.3,1,3,10]); m=rng.dirichlet(np.ones(J+1)*a)
        if rng.random()<0.3:
            r=rng.uniform(0.2,3); m=r**np.arange(J+1); m/=m.sum()
        m=np.maximum(m,1e-4); m/=m.sum()
        pi=rng.choice([0.05,0.2,0.5])
        P=np.c_[m*(1-pi), m*pi]
        q0=m; q1=np.zeros(J+2)
        for y in range(J+1): q1[y]+=P[y,0]; q1[y+1]+=P[y,1]
        for B in parts:
            eps=0
            for blk in B:
                h=sum(P[v-1,1] for v in blk if 1<=v<=J+1)/pi
                nh=sum(P[v,0] for v in blk if v<=J)/(1-pi)
                if h>0: eps=max(eps, np.log(h/nh))
            lo,hi=coarse_bounds(q0,q1,B)
            pts.append((eps,hi-lo,str(B)))
    pts=np.array([(e,w) for e,w,_ in pts])
    for e0 in (0.25,0.5,1,1.5,2,3,4,6):
        sel=pts[pts[:,0]<=e0]
        print(J, e0, 'minW', sel[:,1].min() if len(sel) else None, 'exp(-e)',np.exp(-e0), 'exp(-J e)', np.exp(-J*e0), 'n',len(sel))
