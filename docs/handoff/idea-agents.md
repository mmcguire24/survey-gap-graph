# Idea agents: protocol, pipeline and rounds 1-6

**What.** Rounds of Claude subagents that propose new list-experiment methodology (tagged fill, extend or
import), state each idea formally, test it with the bounds engine or their own LP/simulation, and check prior
work. From round 2 on, separate refuters attack every idea and prior-work agents judge novelty; from round 3 on, a
second agent re-runs every verdict-changing number. What survives becomes statements in
`kg/statements/list_ideas/`.

**Where.**

- Protocol (round 1): `workspace/list-idea-agents/PROTOCOL.md`. Later rounds: `BRIEF.md` / `BRIEF_COMMON.md` in
  each round folder.
- Pipeline (rounds 3+): `fields/list_experiments/pipeline/` (guide: its `README.md`). Briefs for idea agents,
  prior-work agents and refuters (`briefs/`), headline schema and lint (`headline_schema.json`, `lint_ideas.py`),
  typed list data (`lists_meta.json`, `listdata.py`), mechanism dictionary and must-search list
  (`mechanisms.json`), assumption comparator (`compare.py`, `implications.json`), artefact and null checks,
  ADEMP template, run stamps (`runstamp.py`), seed packs (`seed_pack.py`), `check_all.py`.
- Notes behind the pipeline: `workspace/method-improvements/` (own misses, AI-for-research literature, formal
  graphs, neighbouring fields). Doc: https://claude.ai/artifact/TipnQo92NPQGFAAaKCzZGQ.
- Round outputs: `workspace/list-idea-agents/`.

| Round | Folders | Angle | Outcome | Doc |
|---|---|---|---|---|
| 1 | `designs/`, `diagnostics/`, `econ-imports/`, `estimands/`, `privacy/`, `refute-DES1/`, `refute-EI1/`, `refute-PRIV3/`, `refute-contrasts/`, `engine/` | Five angles from the seeds; four refuters | Ideas and verdicts in each `ideas.json` / `NOTES.md`; claims in `LE.des*`, `LE.dx*`, `LE.ei*`, `LE.est*`, `LE.priv*` (the big-ideas plan is `LE.idea*`) | https://claude.ai/artifact/VR8nGked5LVrtBYj8rnnFY |
| 2 | `round2/` (`f1-pairs`, `f2-transfer`, `f5-claims`, `expand`, `validation`, four `refute-*`) | Rules F1, F2, F5 from the field graph; validation lists; expansion | Claims in `LE.exp*`, `LE.val*`, `LE.fp*`, `LE.f5_*`, `LE.f2t_*`; the misses here drove the pipeline changes | https://claude.ai/artifact/LR13kiez3j8sSqFLVxeMFx |
| 3 | `round3/` (`a1`, `a2`, `a4`; `novelty/`, `refute/`, `rerun/`, `seed/`, `sandbox/`) | First round with the pipeline | 8/8 ideas survive (7 with cuts, A1-FACT whole), 29 headlines: 15 survive, 14 cut. A1-FACT = the 2x2 idea. 12 `LE.r3.*` statements | https://claude.ai/artifact/XrdU4Yw8Cd61Z8EuEE4FaN |
| 4 | `round4/` (`b1`-`b4`, `novelty/`, `refute/`, `rerun/`) | Mechanisms no earlier round imported (shape constraints, randomization and anytime-valid inference, group testing, optimal transport and robust Bayes) | 9 ideas partly survive, 2/28 headlines refuted; placebo-split seeding bug fixed (round 3 placebo rates not rechecked). 9 `LE.r4.*` | https://claude.ai/artifact/G2iBpXovR16b5Mnt1ppYHW |
| 5 | `round5/` (`c1`-`c6`, `novelty/`, `refute/`, `rerun/`) | Checking assumptions with proper inference, designs that remove them, out of the box | 14 ideas partly hold (5 whole); 40/54 headlines survive, 13 cut, 1 refuted; correction: one list can also reveal upward movement. 13 `LE.r5.*` | https://claude.ai/artifact/XGY4Ut6zxMY9GaSQufVTyR |
| 6 | `workspace/list-idea-agents/round6/` (`d1`-`d4`, `novelty/`, `refute/`, `rerun/`, `claims/make_r6.py`; index `ROUND6.md`) | "Bigger ideas": theorem-sized results with written proofs and honest size labels (privacy-information frontier, counts over random subsets of K items, strategic respondents, list outcomes in trials); paused for the push, then stopped by the weekly limit until 2026-12-18 | 5 ideas, 0 refuted (2 whole, 3 cut), 12/12 re-runs confirmed, 0 known outright; all 5 judged propositions, not theorems. Open theorem-sized question: the J > 0 chain-top conjecture (verified to K = 12). 5 `LE.r6.*`, `PM.round6_vs_round5`, +19 prior works, on `claude/project-thread-89j9iv` | https://claude.ai/artifact/B74JgNaC9m2nVV2FVykRht |

Left out of the copy by the holdout rule: round 3 agent a3's folder and `EXPOSURE_X5.md`, round 2's
`seed/known_extra.md`, the round 4 summary `round4/ROUND4.md`, and 59 other flagged files (`workspace/EXCLUDED.md`).
The round 4 Doc has the summary.

**How a round runs.**

1. Build the seed pack (`seed_pack.py`, guard-filtered) and a read-only sandbox copy of `bounds/` and the pipeline
   in `list-idea-agents/roundN/seed/` and `sandbox/`. Write `BRIEF.md` (angles, what agents may read, output).
2. Idea agents (one folder each) follow `briefs/idea_agent.md`: ADEMP plan before simulating, run-stamped
   results, `ideas.json` with headline fields, `NOTES.md`. They may read only their round folder.
3. `lint_ideas.py` on each `ideas.json`.
4. Prior-work agents (`novelty/`) search by mechanism with the must-search list; they may not say "new".
5. Refuters (`refute/`) start with known-answer tests and work from code and data.
6. A second agent re-runs every verdict-changing number (`rerun/`).
7. Write statements `LE.rN.*` and `PM.roundN_vs_roundN-1`, add prior work to the registry, regenerate PW
   statements, run `check_all.py` and the guard with sentinels, push a branch.

Run limits that worked: one job at a time, at most 2 parallel agents (the 5-hour usage limit was hit several
times on 2026-12-14 with more).

**Open.**

- The idea ranking (2026-12-14, in chat): 1 2x2 joint prevalence (now a paper), 2 privacy theory (round 1 PRIV3,
  round 4 revelation/identification, privacy floor), 3 W1-budget sensitivity bounds, 4 nonresponse by arm,
  5 count-yourself NSUM list. Theory results so far are modest propositions, not big theorems; round 6, aimed at bigger results, gave 5 more propositions and one open conjecture (multi-item count designs, J > 0 chain tops).
- General method improvements named: direct-first plus admitter distribution test (mostly Aronow et al. 2015's
  Placebo Test I; only the exact permutation test, denier checks and order point are ours), nonresponse-by-arm
  bound, sensitivity with valid confidence bounds (W1 closed form), control items chosen for privacy.
- Pipeline changes not done: blind-test decision, uniformly valid inference on bounds and breakdown frontiers,
  Lean statement, replaying agents on resampled data, deduplicating ideas across agents.
- Area notes for three broader areas from rejected broad-graph leads were offered and not started.

**Relations.** Seeds come from the list-experiment graph; agents use the bounds engine; output becomes claims
(`claims-graph.md`); the 2x2 idea led to `real-2x2.md` and `paper-2x2.md`; every round runs under `holdout.md`.
