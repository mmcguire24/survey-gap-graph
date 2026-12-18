# Handoff index (2026-12-14)

Start here if you are picking up any of the work in this repo. Each guide says what the piece is, where it lives
(branch and path), its current state, how to run and check it, what is open, and how it relates to the others.

**Hard constraint on all research:** every result must be provable mathematically, computationally or
theoretically. No new surveys.

**Visibility:** the GitHub repo `mmcguire24/survey-gap-graph` was public on 2026-12-14. Everything on the
`claude/*` branches, including unpublished results, can be read by anyone. Ask the owner before pushing a new
paper or other unpublished material.

**Holdout:** the joint result (prevalence with the design effect and the no-liars assumption relaxed together)
stays out of the repo. Run the holdout guard before every push that touches list-experiment work. See
`holdout.md`.

## Guides

| Guide | Piece of work | Lives on |
|---|---|---|
| `BRANCHES.md` | Map of every branch, what it adds, and which to start from | all |
| `../../HANDOFF.md`, `../../PROCESS.md` | Broad survey gap graph: two-agent rules, paper ingestion, gap cards | `main` (+ readiness changes) |
| `broad-graph-readiness.md` | Changes to the broad graph that prepare it for the claims graph (lead keys, reopen conditions, assumption tree, group registry, card status) | `claude/claims-graph-readiness` |
| `list-experiment-graph.md` | Narrow graph for list experiments: census corpus, field records, rules F1-F5, gap cards LE-C1 and LE-C2, seeds | `claude/charming-allen-jalwul` and later |
| `bounds-engine.md` | LP engine for sharp prevalence bounds over response types (`bounds/listlp.py`) | `claude/list-bounds-engine`, `claude/list-claims` and later |
| `claims-graph.md` | Statements (claims graph) in `kg/statements/`: list ideas, prior work, pipeline method; their checks | `claude/list-claims` and later |
| `holdout.md` | Blind-test holdout, the content guard, the exposure log, and the open decision | `claude/method-improvements` and later |
| `idea-agents.md` | Idea-agent protocol and pipeline (briefs, refuters, prior-work agents, lint, run stamps); rounds 1 to 6 | pipeline: `claude/method-improvements` and later; round folders: `workspace/list-idea-agents/` |
| `real-2x2.md` | Real data for two cross-randomized list experiments (joint prevalence) | `workspace/list-idea-agents/real-2x2/` |
| `paper-2x2.md` | The 2x2 joint-prevalence paper (draft, not submitted) | `workspace/paper-2x2/` |
| `../../workspace/README.md`, `../../workspace/EXCLUDED.md` | What the copy of the project's shared folder holds, and what was left out | `workspace/` |

## How the pieces fit

```
broad survey gap graph (main: kg/, reading_records/, site/)
 └─ readiness changes (lead keys, assumption tree, statements loader)        claude/claims-graph-readiness
     ├─ narrow list-experiment graph (fields/list_experiments/)              claude/charming-allen-jalwul
     │   └─ bounds engine (bounds/)                                          claude/list-bounds-engine (also in list-claims)
     │       └─ claims graph statements (kg/statements/list_ideas/)          claude/list-claims
     │           └─ pipeline: holdout guard, lint, briefs, prior work         claude/method-improvements
     │               └─ round 3 claims → round 4 claims → round 5 claims      claude/round3-claims → round4-claims → project-thread-ki40tu
     │                   └─ project folder copy + these guides               claude/project-thread-c6x9cc
     └─ idea-agent rounds (workspace/list-idea-agents/) feed claims back into kg/statements/list_ideas/
         └─ 2x2 idea (round 3 a1) → real data (real-2x2/) → paper (paper-2x2/)
```

The narrow graph produces seeds; idea agents work from seeds and the engine; refuters and prior-work agents check
the ideas; what survives becomes statements in the claims graph; statements feed card status back to the broad
graph (`kg/statements.py`).

## First steps in a fresh container

```bash
git fetch origin && git checkout claude/project-thread-c6x9cc   # latest branch, holds everything below
pip install -r requirements.txt -r bounds/requirements.txt
python kg/build.py && python kg/gapcards.py && python kg/statements.py && python kg/groups.py
python fields/list_experiments/build.py                         # needed before the field checks
python fields/list_experiments/pipeline/check_all.py            # must end "all checks passed"
python -m unittest discover -s bounds/tests && python -m unittest discover -s fields/list_experiments/tests && python -m unittest discover -s kg/tests
```

On 2026-12-14 all of these passed on `claude/project-thread-ki40tu` (statements check: 492 statements, 0 errors,
23 warnings; one lint warning: 33 settled statements report "k of n" with no script or check block).

## Where else things live

- Claude Docs (private to the owner's claude.ai account) for each round and the plans; linked from each guide.
- The Claude project "survey-and-claims-graphs" holds the live shared folder (`/mnt/project-files/`) and the
  task threads. Round 6 finished on 2026-12-18 (branch `claude/project-thread-89j9iv`).
- The list-experiment joint-bound paper (M15) and the `list` R package audit live in the "paper-research"
  project, not in this repo.
