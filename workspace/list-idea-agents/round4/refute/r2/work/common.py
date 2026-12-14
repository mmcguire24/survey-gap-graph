import sys, os
sys.dont_write_bytecode = True
R4 = "/mnt/project-files/list-idea-agents/round4"
PIPE = os.path.join(R4, "sandbox/fields/list_experiments/pipeline")
B2S = os.path.join(R4, "b2/scripts")
RES = os.path.join(R4, "refute/r2/work/results")
LISTS = os.path.join(R4, "sandbox/bounds/data/lists.json")
for p in (B2S, PIPE, os.path.join(R4, "sandbox/bounds")):
    if p not in sys.path:
        sys.path.insert(0, p)
