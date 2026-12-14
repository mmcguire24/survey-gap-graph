"""Count distinct runs of equal grid slope (pieces) on the 31 datasets, vs the idea's 2,199 'pieces' (grid triples)."""
import os, sys, json
import numpy as np
R3 = "/mnt/project-files/list-idea-agents/round3"
sys.path.insert(0, os.path.join(R3, "sandbox", "fields", "list_experiments", "pipeline")); sys.path.insert(0, os.path.join(R3, "sandbox", "bounds"))
import listdata as D, listlp as L
from runstamp import Run
MF = [L.NoLiars(), L.NoFalseConfessions()]
with Run(__file__, data=[os.path.join(R3, "sandbox", "bounds", "data", "lists.json")], root=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")) as run:
    triples = runs = 0
    for key in D.datasets():
        d = D.load(key, "engine"); g = np.linspace(0, 1, 101)
        v = [L.min_share(d, MF + [L.PrevalenceAtMost(p), L.PrevalenceAtLeast(p)], lambda m: m.moved) for p in g]
        sl = [None if v[i] is None or v[i + 1] is None else (v[i + 1] - v[i]) / 0.01 for i in range(100)]
        prev = False
        for i in range(1, 100):
            eq = sl[i] is not None and sl[i - 1] is not None and abs(sl[i] - sl[i - 1]) < 1e-7
            triples += eq; runs += eq and not prev; prev = eq
    r = dict(datasets=len(D.datasets()), grid_triples=int(triples), distinct_runs=int(runs))
    run.save("piececount_datasets.json", r); print(r)
