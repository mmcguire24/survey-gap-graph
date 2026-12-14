# Bounds engine (LP over response types)

**What.** `bounds/listlp.py` computes sharp bounds on the prevalence of a sensitive trait in a list experiment for
any set of assumptions that can be written as linear restrictions on latent response types (control count in
control, control count in treatment, holds the trait, misreports). An empty feasible set means the data refute
the assumptions. It gives population (plug-in) bounds only; no inference.

**Where.** `bounds/` on `claude/list-bounds-engine` (b894bd5, off readiness) and on `claude/list-claims` (ea5425b)
and every later branch. Full guide: `bounds/README.md` (assumption classes, entry points, validation). The idea
agents got read-only copies in `workspace/list-idea-agents/<round>/sandbox/bounds/`; the copy in
`workspace/list-idea-agents/engine/` is the round 1 original (its main files were left out by the holdout guard).

**State.** Validated against the M15 joint-bound replication on 32 lists (`bounds/data/lists.json`,
`bounds/data/m15_summary.csv`): all columns agree to 4 places. 12 unit tests pass (2026-12-14).

**Run and check.**

```bash
pip install -r bounds/requirements.txt
python -m unittest discover -s bounds/tests -v
python bounds/validate.py [--slow]
python bounds/findings.py
python bounds/check_statements.py [paths]      # re-run statements that carry a "check" block
```

**Open.**

- No inference on bounds or breakdown frontiers (pipeline change 6 in `idea-agents.md`; rounds 3-4 did partial
  versions for eps_min and breakdown values).
- No Lean statement of the sharpness theorem.
- The README example, `examples/mississippi_eps_min.json`, a unit test, `findings.py` and `validate.py` compute
  joint rows. These are logged exposure X1 (`holdout.md`): do not add more.

**Relations.** Used by idea agents (sandbox copies), by statement checks in the claims graph, and by the field
card checks (`fields/list_experiments/checks/`). The 2x2 paper uses its own LPs built on the same pattern.
