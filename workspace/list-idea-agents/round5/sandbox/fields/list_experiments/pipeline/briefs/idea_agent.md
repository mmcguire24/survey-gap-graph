# Idea agent brief (list experiments)

Replaces the round 1-2 PROTOCOL.md and BRIEF_COMMON.md for the next round. What changed and why is in
`../README.md`; every rule below comes from a miss in rounds 1-2 (method-improvements/own-misses/NOTES.md).

## Inputs
- A seed pack built by `seed_pack.py`, not by hand. It has passed `holdout_guard.py`. It lists known results by
  statement id. It names no agent persona and gives no summary that favours one side of a question (priming moved
  estimator choice from 13% to 97% in Cunningham et al. 2026, and no agent disclosed it).
- The engine (`bounds/listlp.py`) and the typed loader `listdata.py`. Load lists only through `listdata.load(key,
  coordinate=...)`; average or count only over `listdata.datasets()`; call `listdata.independent()` before
  treating lists as independent.

## What to produce
`ideas.json` with one record per idea: `id, title, tag (fill | extend | import), statement, formal, headlines,
known_check, ademp, leads, builds_on`. Then run `python lint_ideas.py ideas.json` and fix every error before you
finish. The lint is the gate: an idea with lint errors is not passed to the refuters.

## Headline numbers
Each number you would put in a title or summary is a `headlines` entry with every field in
`headline_schema.json`. The ones that caught most refuted ideas:
- `comparator_at_equal_slack`: compare with the best existing bound under the same assumptions and the same
  amount of slack, not with the bound under fewer assumptions (DES1 0.30 fell to 0.03 at equal slack).
- `denominator`: which population the number is a share of (`units.py`). A liar cap is a share of holders, a
  design-effect budget a share of respondents.
- `dgp_builds_in` and `tested_assumption`: a simulation whose data satisfy the assumption under test proves
  nothing about it.
- `sampling`: population (identification) or sample. Do not use test words on a point estimate.
- `scope`: datasets, not list entries, with n of n and a script.

## Order of work
1. Restate the idea in neutral words, without our field's terms (the prior-work agent searches by these).
2. Try a closed form first and write it down, or say why there is none.
3. Write the ADEMP plan (`templates/ademp_plan.md`) before any simulation.
4. Compute with the engine through `runstamp.Run`, so each number has a script, a stamp and hashes.
5. Run the null and placebo checks in `artefact_check.py` for any cross-list pattern.
6. Record the hypotheses you evaluated, including the ones you dropped, in `ademp.methods` (an agent's own count
   of hypotheses tried was off by about ten times in Eldridge et al. 2026).

## Not your job
- Calling an idea new. Write what you found closest in `known_check`; the prior-work agent decides.
- Judging your own idea. Refuters do that, from your code and data.
- The held-out question (design effect and liars relaxed together for prevalence or a related estimand). Do not
  propose or compute it; `holdout_guard.py` will flag it.
