# Holdout, guard and exposure log

**What.** A blind test of the narrow graph's rule F1: would F1, run on field records, propose on its own the pair
"design effect and no liars relaxed together" (the M15 joint sharp set, our own result), and from which papers?
For the test to mean anything, that result must stay out of the records, statements and seeds.

**Where.**

- Rule: `fields/list_experiments/README.md` (Holdout for the blind test).
- `fields/list_experiments/pipeline/holdout_guard.py` and `holdout_rules.json`: scans file contents (not folder
  names) for a design-effect relaxation and a liar relaxation together, statements whose setup has both, and (with
  `--sentinels`) numbers or percentages equal to held-out values. The sentinel values are kept outside the repo
  (in the project's shared folder, `method-improvements/holdout-sentinels/sentinels.json`); never commit them.
- `fields/list_experiments/pipeline/exposure_log.json`: where the result has already been seen (X1-X5), with the
  sha256 of logged repo files so unchanged ones do not fail the scan.
- `kg/statements/pipeline_method/PM.holdout_exposure.json`: the same as a statement.
- `fields/list_experiments/pipeline/seed_pack.py`: builds guard-filtered seed packs for idea agents.
- `fields/list_experiments/pipeline/hooks/pre-push`: sample hook, not installed.

**Run.**

```bash
python fields/list_experiments/pipeline/holdout_guard.py                          # repo scope
python fields/list_experiments/pipeline/holdout_guard.py --sentinels <file outside repo>
python fields/list_experiments/pipeline/holdout_guard.py --files <paths> --sentinels <file>   # before committing new files
```

**State (2026-12-14).**

- Exposures logged: X1 engine examples/tests (on the pushed engine branches), X2 the pre-push `list-claims.bundle`,
  X3 round 2 seed `known_extra.md`, X4 the engine given to round 1-2 agents, X5 round 3 agent a3 re-derived a
  held-out value through a contaminated-sampling model.
- Repo scope without sentinels: 0 new hits, 7 logged exposures unchanged. **With the sentinels, two files already
  on the pushed branches are flagged by value**: `fields/list_experiments/checks/claims/r1b/ei_checks.out` and
  `fields/list_experiments/records/le-W2155630254.json`. They were committed before the guard matched percentages
  or before the sentinels were set; check whether each hit is a coincidence, and log or fix them.
- `workspace/` passed the guard with sentinels after 63 flagged files were left out; logged exposure files
  (X3, X5) were also left out. See `workspace/EXCLUDED.md`.
- The repo is public, so every logged exposure on a pushed branch is public too.

**Open (owner's decision).** Keep the blind test and score it with these exposures recorded, or choose a new
holdout. Recorded in `exposure_log.json` as `decision.status: open`. Do not pick for the owner.

**Relations.** Applies to everything list-experiment: field records, the engine, the claims graph, every idea
round (each round's brief says the held-out question is off limits), the 2x2 paper (which does not use it).
