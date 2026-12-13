# List-experiment idea claims

Claims graph statements from the list-experiment idea work of 2026-12-13: the big ideas, idea-agent rounds 1 and 2,
gap cards LE-C1 and LE-C2, the rejected lead groups, and the bounds engine. Each idea's claims were re-checked
against the field records (`fields/list_experiments/`), a short prior-work search, and the bounds engine (`bounds/`).
Refuted claims and claims that turned out to be known are kept, so the same idea is not proposed again.

177 statements: proved 32, computed 84, checked 42, open 10, disputed 2, refuted 5, superseded 2.
Novelty: open 31, partly known 64, known 24, not applicable 58.

## Schema

The base schema is `kg/statements.py`. These files add:

- `links.field`: links into the list-experiment field graph, kept apart from the broad `links.setup/cards/anchors`
  (which stay empty here): `setup` (profile ids, LD/LX/LQ/LA/LT), `cards` (LE-C1, LE-C2), `anchors`
  (record results, questions or lists), `leads` (lead keys in `build/leads.json` or rejected lead groups).
- `novelty`: `{status: open | partly_known | known | not_applicable, refs, searched}`.
- `source`: `{idea, files, group}`; `group` is the review batch (core, r1a, r1b, r2a, r2b).
- `check`: an engine re-run block, as in `bounds/check_statements.py`.

## Status

- `proved`: a proof was written and checked by hand or by exhaustive enumeration.
- `computed`: a deterministic re-run. Where possible it has a `check` block; otherwise `evidence.script` names a
  script under `fields/list_experiments/checks/claims/<group>/`.
- `checked`: simulation, reanalysis of published numbers, or a hand check.
- `open`: asserted, not yet checked.
- `refuted`, `disputed`, `superseded` as in the base schema. "Known" is a novelty status, not a truth status.

## Held out

Claims about the joint sharp set (no liars and no design effect relaxed together) are not in this folder, following
the blind-test rule in `fields/list_experiments/README.md`. They are kept outside the repo until the blind test has
run. `statements_check.py` rejects any statement that would put them back. Note that the bounds engine commit
(`bounds/README.md`, `bounds/examples/mississippi_eps_min.json`, the Prop 5 test and `bounds/findings.py`) already
contains joint results; that conflict is listed in the summary, not fixed here.

## Checking

```
python3 fields/list_experiments/statements_check.py     # schema, links, holdout rule
python3 bounds/check_statements.py kg/statements/list_ideas   # re-runs the engine check blocks
```

Scripts under `fields/list_experiments/checks/claims/` run from their own folder (`python3 <script>.py`); they find
the engine at `../../../../../bounds` or `$LISTLP_DIR`. All 33 ran clean on 2026-12-13 (scipy, numpy).
