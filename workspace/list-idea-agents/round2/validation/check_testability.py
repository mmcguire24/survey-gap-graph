"""Claim: from list counts alone (no truth, no direct question), 'no liars' is untestable and the Blair-Imai test is a
test of no design effect alone: NoDE is feasible iff NoDE+NoLiars+NoFC is feasible. Check on all 32 engine lists and
on 2000 random count tables."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import listlp as L
lists = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "engine", "data", "lists.json")))["lists"]
bad = 0; nref = 0
for x in lists:
    d = L.ListData(J=x["J"], n0=x["n0"], n1=x["n1"], affirmative=x["affirmative"])
    a = L.bounds(d, [L.NoDesignEffect()]).feasible
    b = L.bounds(d, L.blair_imai()).feasible
    c = L.bounds(d, [L.NoDesignEffect(), L.NoFalseConfessions()]).feasible
    nref += (not b); bad += (a != b) or (c != b)
print(f"engine lists: {len(lists)}, BI refuted {nref}, disagreements NoDE vs BI vs NoDE+NoFC: {bad}")
rng = np.random.default_rng(0); bad = 0; nref = 0
for i in range(2000):
    J = rng.integers(2, 6)
    q0 = rng.dirichlet(np.ones(J + 1)); pi = rng.uniform(0, .6)
    q1 = (1 - pi) * np.r_[q0, 0] + pi * np.r_[0, q0]
    q1 = 0.85 * q1 + 0.15 * rng.dirichlet(np.ones(J + 2))      # perturb so some tables violate
    d = L.ListData(J=int(J), n0=q0, n1=q1)
    a = L.bounds(d, [L.NoDesignEffect()]).feasible; b = L.bounds(d, L.blair_imai()).feasible
    nref += (not b); bad += (a != b)
print(f"random tables: 2000, BI refuted {nref}, disagreements: {bad}")
# with liars, prevalence lower bound under NoDE+NoFC: liars only lower pi, so the upper end of the identified set
# is what a truth above it can contradict
