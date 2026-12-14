# Broad graph: claims-graph readiness changes

**What.** Changes to the broad survey gap graph (`kg/`) that let statements from the claims graph feed back into
it, without changing what the ingestion pipeline does. The broad graph itself (paper ingestion, two-agent rules,
gap cards) is documented in `HANDOFF.md` and `PROCESS.md`; read those first.

**Where.** Branch `claude/claims-graph-readiness` (fc7bb58), off `main` 46797c2. Plan Doc:
https://claude.ai/artifact/PszkjbfgjaahKJtPMMXwwp. Every later `claude/*` branch includes it.

**What changed** (details in the readiness section of `HANDOFF.md`):

- `kg/build.py` gives every lead an id key next to the label key; `kg/gapcards.py` accepts either, so renaming a
  term no longer orphans leads.
- Every `rejected_leads` entry has a `reopen` condition (110 entries were given one).
- Group registry `kg/gapcards/groups.json` with permanent ids replaces `kg/hierarchy_test.py`.
- Assumption tree: six provisional children (`A.no_liars`, `A.no_overreport`, `A.no_design_effect`,
  `A.functional_form`, `A.distribution_family`, `A.covariance_spec`); contributions may carry `relaxes` and
  `relative_to`; pair rule G9 uses them.
- `kg/statements.py` reads `kg/statements/<set>/<id>.json`, validates them and computes card status (open,
  in_progress, partly_answered, closed, superseded), `reopened_leads.json` and `may_be_answered.json`.
  `kg/groups.py` rolls status up to groups. `cards.json` is never written by them.
- `site/export.py` shows card status, statements and groups (site data not regenerated on this branch).

**State.** Built and tested, not merged. The broad graph has not ingested papers since batch A10f (main at
46797c2: 416 done, 3,436 open, 69 gap cards). The owner said on 2026-12-13 that the broad graph cannot be built
further for now; the narrow list-experiment graph took its place.

**Run and check.**

```bash
python kg/build.py && python kg/gapcards.py && python kg/statements.py && python kg/groups.py
python -m unittest discover -s kg/tests      # 13 cases on temporary copies of kg/
```

**Open.**

- Merge to `main` is the owner's decision. `site/data/` must be regenerated (`python site/export.py`) after a merge.
- The vocabulary review was overdue at the last ingestion batch (see `HANDOFF.md` state).
- Batch A10g claim sits on `ccr-a33ff99d-fevzjl` only (see `BRANCHES.md`).
- 117 card lead keys matched no current lead before the change; `gapcards_report.md` lists them as stale.

**Relations.** The list-experiment graph (`list-experiment-graph.md`) projects its terms onto `kg/vocab.json`;
claims-graph statements (`claims-graph.md`) link to broad cards through `links.cards` and set their status here.
