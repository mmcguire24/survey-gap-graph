# Run: python3 -I exp4_tv_lemma.py. Printed 2026-12-13: 32 lists, max |LP - TV(q0,q1)| = 5.6e-17 ; DE-only (no false confessions) existence fragility: infeasible (immune) on 32 of 32
"""EXP4 lemma, independent engine check: with no liars, the smallest share of respondents who are design-effect movers
or false confessors (union) such that prevalence 0 fits the data equals TV(q0, q1) (q0 padded with a zero at J+1).
Also: with design-effect movers only (no false confessions), prevalence 0 is never reachable in a bounded list."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "..", "bounds"))
sys.path.insert(0, B)
import listlp as L  # noqa: E402

LISTS = json.load(open(os.path.join(B, "data", "lists.json")))["lists"]
diffs, immune = [], 0
for d in LISTS:
    data = L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], d["key"])
    v = L.min_share(data, [L.NoLiars(), L.PrevalenceAtMost(0.0)], lambda m: np.maximum(m.moved, m.confessor))
    tv = 0.5 * np.abs(np.append(data.q0, 0) - data.q1).sum()
    diffs.append(abs(v - tv))
    w = L.min_share(data, [L.NoLiars(), L.NoFalseConfessions(), L.PrevalenceAtMost(0.0)], lambda m: m.moved)
    immune += w is None
print(f"{len(LISTS)} lists, max |LP - TV(q0,q1)| = {max(diffs):.2g} ; DE-only (no false confessions) existence fragility: infeasible (immune) on {immune} of {len(LISTS)}")
