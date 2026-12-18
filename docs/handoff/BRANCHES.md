# Branch map (2026-12-14)

Nothing below is merged into `main`, and there are no pull requests. Each `claude/*` branch builds on the one
above it, so the newest branch holds all earlier work. Start from the newest unless you need a clean base.

| Branch | Head | Built on | Adds | Guide |
|---|---|---|---|---|
| `main` | 46797c2 | | Broad graph after batch A10f: 416 papers done, 69 gap cards, site | `HANDOFF.md` |
| `claude/claims-graph-readiness` | fc7bb58 | `main` | Lead id keys, reopen conditions on parked leads, group registry (`kg/gapcards/groups.json`), assumption tree + rule G9, statements loader `kg/statements.py`, card status, `kg/tests/` | `broad-graph-readiness.md` |
| `claude/charming-allen-jalwul` | 3f20ee3 | readiness | Narrow list-experiment graph `fields/list_experiments/`: corpus of 861 works, 52 field records, rules F1-F5, gap pass LE1 (cards LE-C1, LE-C2) | `list-experiment-graph.md` |
| `claude/list-bounds-engine` | b894bd5 | readiness | Bounds engine `bounds/` alone (same content as ea5425b) | `bounds-engine.md` |
| `claude/list-claims` | 0e50372 | charming-allen + engine (ea5425b) | 177 statements in `kg/statements/list_ideas/`, `fields/list_experiments/statements_check.py`, 33 check scripts | `claims-graph.md` |
| `claude/method-improvements` | 481e9d5 | list-claims | `fields/list_experiments/pipeline/` (holdout guard, exposure log, lint, briefs, typed list data, run stamps), prior-work and pipeline-method statement sets | `idea-agents.md`, `holdout.md` |
| `claude/round3-claims` | 8f2c051 | method-improvements | 12 round 3 statements, eps_min form fix, guard matches percentages, +23 prior works | `idea-agents.md` |
| `claude/round4-claims` | 645cf48 | round3-claims | 9 round 4 statements, placebo split seeding fix, +54 prior works | `idea-agents.md` |
| `claude/project-thread-ki40tu` | 104001d | round4-claims | 13 round 5 statements, single-list direction correction, +35 prior works | `idea-agents.md` |
| `claude/project-thread-c6x9cc` | dc9622d | project-thread-ki40tu | `workspace/` (copy of the project's shared folder: rounds 1-5, real 2x2 data, 2x2 paper, method notes) and these guides | `INDEX.md` |
| `claude/project-thread-89j9iv` | (round 6 commit) | project-thread-c6x9cc | Round 6 ("bigger ideas"): 5 `LE.r6.*` statements, `PM.round6_vs_round5`, +19 prior works, `workspace/list-idea-agents/round6/` | `idea-agents.md` |

## Older branches (broad-graph sessions, before December 12)

| Branch | State |
|---|---|
| `ccr-a33ff99d-fevzjl` | 1 commit ahead of `main` (19fb9e8: records the A10f skip and claims 10 papers for batch A10g). The claim is in `data/queue.json` on this branch only; release or finish it before claiming those papers again. |
| `ccr-1bcbec63-hzr8xu` | Fully in `main` (0 ahead). Safe to delete. |
| `ccr-1899e1c0-drz19i` | 8 commits ahead, 50 behind `main` (site FAQ tab, 2026-12-03). Not merged; check before reusing. |
| `ccr-ae5678cf-e4hx96` | 39 commits ahead, 50 behind `main` (site redesign, 2026-12-10). Not merged; check before reusing. |

## Copies outside git

- `/mnt/project-files/claims-from-list-ideas/list-claims.bundle`: an earlier version of 0e50372 that still held
  two holdout check files. Do not unpack it into the repo (exposure X2).
- `/mnt/project-files/list-bounds-engine/`: bundle and patch of b894bd5, already on GitHub.
