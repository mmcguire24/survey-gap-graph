import os, sys
R3 = "/mnt/project-files/list-idea-agents/round3"
A4 = os.path.join(R3, "a4")
PIPE = os.path.join(R3, "sandbox", "fields", "list_experiments", "pipeline")
BND = os.path.join(R3, "sandbox", "bounds")
for p in (A4, PIPE, BND):
    if p not in sys.path: sys.path.insert(0, p)
import a4core as C, dgm, listlp as L, listdata as D
from runstamp import Run
LISTS = os.path.join(BND, "data", "lists.json")
OUT = os.path.join(R3, "refute", "r4", "work", "results")
