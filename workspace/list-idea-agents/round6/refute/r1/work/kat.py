import sys, os, json
R="/mnt/project-files/list-idea-agents/round6/sandbox"
sys.path.insert(0,R+"/fields/list_experiments/pipeline"); sys.path.insert(0,R+"/bounds")
import listdata as D, listlp as L, runstamp
out={"bi_checked":0,"bi_refuted":0,"bi_maxdiff":0.0}
with runstamp.Run(__file__, root="/mnt/project-files/list-idea-agents/round6/refute/r1/results") as run:
    for k in D.datasets():
        d=D.load(k,"engine")
        a=L.type_ranges(d,L.blair_imai()); b=L.blair_imai_shares(d)
        if a is None:
            out["bi_refuted"]+=1; assert min(b.values())<-1e-9; continue
        out["bi_checked"]+=1
        out["bi_maxdiff"]=max(out["bi_maxdiff"],max(max(abs(a[x][0]-b[x]),abs(a[x][1]-b[x])) for x in b))
    r=D.load("RIS16","engine"); y=D.load("RIS16_yes","engine")
    out["RIS16_aff"]=[r.affirmative,y.affirmative]; out["dim_sum"]=r.dim+y.dim
    run.save("kat.json",out)
print(json.dumps(out,default=str))
