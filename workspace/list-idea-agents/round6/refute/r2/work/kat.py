import sys, os, json
R6="/mnt/project-files/list-idea-agents/round6"
sys.path[:0]=[R6+"/sandbox/fields/list_experiments/pipeline", R6+"/sandbox/bounds"]
import numpy as np, listdata as D, listlp as L
from runstamp import Run
with Run(__file__, data=[R6+"/sandbox/bounds/data/lists.json"], root=os.path.dirname(os.path.abspath(__file__))+"/results") as run:
    out={}
    ks=D.datasets(); out["n_datasets"]=len(ks)
    maxdiff=0; refuted=[]
    for k in ks:
        d=D.load(k,"engine")
        tr=L.type_ranges(d,L.blair_imai())
        bi=L.blair_imai_shares(d)
        if tr is None:
            refuted.append(k); continue
        for key,(lo,hi) in tr.items():
            maxdiff=max(maxdiff,abs(lo-bi[key]),abs(hi-bi[key]))
    out["bi_maxdiff_feasible"]=maxdiff; out["bi_refuted_by_data"]=refuted
    # coding
    a=D.load("RIS16","engine"); b=D.load("RIS16_yes","engine")
    raw=D.load("RIS16","raw"); out["RIS16_affirmative"]=raw.get("affirmative",True)
    out["dim_sum"]=a.dim+b.dim
    n0=np.array(raw["n0"],float); n1=np.array(raw["n1"],float)
    out["mirror_ok"]=bool(np.allclose(a.q0,(n0/n0.sum())[::-1]) and np.allclose(a.q1,(n1/n1.sum())[::-1]))
    run.save("kat.json",out); print(out)
