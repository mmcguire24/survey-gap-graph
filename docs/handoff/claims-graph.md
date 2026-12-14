# Claims graph (statements)

**What.** A graph of precise statements (definitions, assumptions, facts, theorems, computed results,
conjectures, challenges) with a status, evidence, dependencies and links to cards, vocabulary terms and papers.
It sits on top of the gap graph: settled statements set the status of the cards they answer.

**Where.**

- Design: Doc https://claude.ai/artifact/DwFBQGueiHyAMnPKF14KqY (claims-graph design, 2026-12-11); trial files
  in the main channel's `/mnt/project-files/claims-graph-design/` (not in this repo).
- Loader and card status: `kg/statements.py`, `kg/groups.py` (`claude/claims-graph-readiness`). Schema and
  status rules are in the docstring of `kg/statements.py`; `kg/statements/README.md` explains the folder.
- Statement sets (on `claude/project-thread-ki40tu` and later):
  - `kg/statements/list_ideas/` (212): every big idea, idea-agent claims rounds 1-5 (`LE.r3.*`, `LE.r4.*`,
    `LE.r5.*`), gap cards LE-C1/LE-C2, rejected lead groups, the bounds engine. Refuted and known claims are kept.
  - `kg/statements/prior_work/` (268 files, 267 statements): generated from
    `fields/list_experiments/pipeline/prior_work/registry.json` by `make_prior_work.py`; `links.bears_on` says
    which list-idea claims each source anticipates, partly anticipates, describes or relates to. A source is
    `checked` only when a session read it.
  - `kg/statements/pipeline_method/` (15): what the method work found about the pipeline itself (failure kinds,
    implication table, holdout exposure, round-on-round comparisons).
- Checks: `fields/list_experiments/statements_check.py` (schema, links, holdout setup rule), the 33 check scripts
  under `fields/list_experiments/checks/claims/`, `bounds/check_statements.py` (engine checks).
- Build reports: `workspace/claims-from-list-ideas/reports/` (core report, findings).
- Docs: claims check https://claude.ai/artifact/PFu3pRPhdGvdBGpqvKSPou.

**State (2026-12-14).** 492 statements: 199 checked, 100 computed, 35 proved, 6 refuted, 147 open,
3 superseded, 2 disputed. Statements check: 0 errors, 23 warnings (computed with no check block or script).

**Run and check.**

```bash
python kg/build.py && python kg/gapcards.py && python kg/statements.py && python kg/groups.py
python fields/list_experiments/build.py        # lead keys; without it statements_check reports unknown leads
python fields/list_experiments/pipeline/check_all.py
python fields/list_experiments/pipeline/prior_work/make_prior_work.py   # after editing the registry
```

**Open.**

- 23 computed statements with no check block or script; 33 settled statements report "k of n" without one.
- Known provenance slips left as written: two refs call Blair and Imai 2012 a JASA paper (it is Political
  Analysis); one dates Chou, Imai and Rosenfeld to 2020 (it is 2017).
- 85 prior-work sources are still `open` (matched by metadata or cited only).
- No held-out joint statements may be added (`holdout.md`).

**Relations.** Statements come from the list-experiment graph's cards and from idea-agent rounds
(`idea-agents.md`); the engine checks them; prior work comes from the novelty agents; card status flows back to
the broad graph (`broad-graph-readiness.md`).
