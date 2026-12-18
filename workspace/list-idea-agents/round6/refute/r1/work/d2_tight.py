"""Refuter r1: extend the D2-1 tightness check (Conjecture 4) to K=9,10 with an independent GK-chain build and
numpy rank mod p=2^31-1 (full column rank mod p certifies rational full rank). Also check the suffix description."""
import sys, json, math, time
import numpy as np
R="/mnt/project-files/list-idea-agents/round6/sandbox"
sys.path.insert(0,R+"/fields/list_experiments/pipeline")
import runstamp
P=2**31-1
pc=lambda x: bin(x).count("1")
def gk_chains(K):
    # element i: member -> ')' , non-member -> '('. Matched pairs fixed along a chain; unmatched positions read
    # ')))...(((' and the chain flips unmatched positions left to right from '(' to ')'.
    groups={}
    for A in range(1<<K):
        st=[]; matched=0
        for i in range(K):
            if (A>>i)&1:
                if st: j=st.pop(); matched|=(1<<i)|(1<<j)
            else: st.append(i)
        groups.setdefault((matched, A&matched),[]).append(A)
    return [sorted(v,key=pc) for v in groups.values()]
def suffix_family(K,J):
    out=[]
    for A in range(1<<K):
        ok=True; s=0
        for i in reversed(range(K)):
            s+= -1 if (A>>i)&1 else 1
            if s>J: ok=False;break
        if ok: out.append(A)
    return sorted(out)
def rank_modp(M):
    M=M.copy()%P; r=0; m,c=M.shape
    for j in range(c):
        nz=np.nonzero(M[r:,j])[0]
        if len(nz)==0: continue
        piv=r+nz[0]; M[[r,piv]]=M[[piv,r]]
        inv=pow(int(M[r,j]),P-2,P); M[r]=(M[r]*inv)%P
        col=M[:,j].copy(); col[r]=0; idx=np.nonzero(col)[0]
        if len(idx): M[idx]=(M[idx]-(col[idx,None]*M[r][None,:])%P)%P
        r+=1
        if r==m: break
    return r
out={}
with runstamp.Run(__file__, root="/mnt/project-files/list-idea-agents/round6/refute/r1/results") as run:
    for K in [3,4,5,6,9,10]:
        ch=gk_chains(K)
        assert all(all(pc(c[i+1])==pc(c[i])+1 and (c[i]&~c[i+1])==0 for i in range(len(c)-1)) for c in ch)
        assert all(pc(c[0])+pc(c[-1])==K for c in ch)  # symmetric
        for J in range(0,K):
            F=sorted(a for c in ch for a in c[-(J+1):])
            Mkj=max(sum(math.comb(K,i) for i in range(max(0,n-J),min(n,K)+1)) for n in range(K+1))
            same_suffix = F==suffix_family(K,J)
            t=time.time(); fail=None
            for n in range(1,K+1):
                mons=[C for C in range(1<<K) if n-J<=pc(C)<=n]
                E=np.array([[1 if (C&~A)==0 else 0 for C in mons] for A in F],dtype=np.int64)
                if rank_modp(E)!=len(mons): fail=n; break
            out[f"K{K}J{J}"]={"size":len(F),"M":Mkj,"size_eq_M":len(F)==Mkj,"suffix_desc_matches":same_suffix,"injective_all_levels":fail is None,"fail_level":fail,"sec":round(time.time()-t,1)}
            print(K,J,out[f"K{K}J{J}"],flush=True)
    run.save("d2_tight.json",out)
