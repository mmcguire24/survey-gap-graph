# Pipeline for list-experiment idea work (method improvements, 2026-12-13)

What the idea agents, prior-work agents and refuters use from round 3 on. Each piece answers a kind of miss
counted in rounds 1-2 (claims graph set `kg/statements/pipeline_method/`, statement `PM.failure_kinds`). The
search behind it is the Doc "Where to look for method improvements" and the notes in the project's
`method-improvements/` folder.

```bash
python fields/list_experiments/pipeline/check_all.py          # every check below; run before pushing
python -m unittest discover -s fields/list_experiments/tests  # includes test_pipeline.py
```

| Change (Doc rank) | Files | What it does |
|---|---|---|
| 1 Seal the holdout | `holdout_guard.py`, `holdout_rules.json`, `exposure_log.json`, `seed_pack.py`, `hooks/pre-push` | Scans file contents, not one folder, for the held-out joint question (design-effect and liar relaxations together; optional value sentinels kept outside the repo). Known exposures are logged by file hash, so the guard stops new leaks without deciding the blind-test question, which is still open. Seed packs are built by script and filtered. The hook is a sample and is not installed. |
| 2 Headline schema and lint | `headline_schema.json`, `lint_ideas.py`, `units.py` | Every headline number names its estimand, population, comparator at equal slack, assumptions, what the simulation builds in, sampling status, scope and script. The lint fails ideas that are true by construction, mix populations, make universal claims without n of n and a script, or use test words on a point estimate. Old round 1-2 idea files all fail it, as expected: they have no headline fields. |
| 3 Separate novelty agent | `briefs/prior_work_agent.md`, `mechanisms.json`, `prior_work/` | A separate agent searches by mechanism under every field's name, with a must-search list of 33 handbooks, reviews and mechanism papers, and may not say "new". |
| 4 Typed data layer | `lists_meta.json`, `listdata.py` | Dataset, control-arm and coding ids for the 32 engine lists (31 datasets, 3 shared control arms); a loader that needs a named coordinate; an independence check; dedupe. |
| 5 Refuters | `briefs/refuter.md` | Known-answer tests first, work from code and data, state the implication tested, second agent re-runs verdict-flipping numbers, coarse feedback, every ranked idea refuted. |
| 7 Engine checks statements | `compare.py`, `implications.json`, `check_all.py` | Data-free (or per-list) implication between assumption sets with a counterexample when it fails; the table is re-run on every check. |
| 8 Artefact and null checks | `artefact_check.py`, `checks/null_eps_min.py` | Placebo splits, null rates and trivial-feature fits for cross-list patterns; a parametric-bootstrap null for eps_min. |
| 9 ADEMP and no primes | `briefs/idea_agent.md`, `templates/ademp_plan.md` | Simulation plan before simulating; seed packs with no persona or one-sided summary. |
| 10 Run-stamped outputs | `runstamp.py` | `results/<stamp>/` with script and data hashes, argv, seed and a manifest; `verify` says what changed. |

Not done here (they need a decision or a longer piece of work): the blind-test choice; uniformly valid
inference on bounds and breakdown frontiers (Fang et al. 2023, Cho and Russell 2023; change 6); a Lean
statement of the sharpness theorem; replaying agents on resampled data; deduplicating ideas across agents and
running agents with these briefs, which needs a live round.

## Prior work in the graph

`prior_work/registry.json` holds every source the idea work and the method search found (155: list
experiments, randomized response, partial identification, meta-analysis, AI agents doing research, formal
statement graphs). `prior_work/make_prior_work.py` turns it into claims-graph statements
`kg/statements/prior_work/PW.<key>.json`, each linked by `links.bears_on` to the list-idea claims it
anticipates, partly anticipates, describes or relates to (matched from their novelty refs). A source is
`checked` only when someone in these sessions read it (full text, part or abstract); a source matched only by
metadata, or only cited by an agent, stays `open`. `kg/statements/pipeline_method/` holds what the method
work found about the pipeline itself, linked to the prior work that corroborates it or that the fix came from.

Provenance slips found while building the registry (the list-idea statements are left as written): two
refs call Blair and Imai 2012 a JASA paper (it is Political Analysis 20(1)); one dates Chou, Imai and
Rosenfeld to 2020 (it is 2017, Sociological Methods & Research).
