---
name: survey-paper-ingestion
description: Ingest survey-methodology papers into the concept graph - fetch a legal full text by script, have the paper-reader subagent draft the record and encoding, review, ingest, rebuild and run gap cards. Use when adding, re-reading or re-encoding papers from the queue.
---

# Survey paper ingestion

Turns one paper into graph data in five steps: get a legal copy, draft the reading record and encoding, review and ingest, rebuild the graph, then draft and check gap cards. The reading record is written once; everything after it can be redone from the record without rereading the paper.

Hard constraint on everything downstream: research questions must be provable mathematically, computationally or theoretically. No new surveys.

**Cost rule.** Claude usage is the bottleneck. Fetching and checking are scripts (no LLM). Reading is done by the `paper-reader` subagent (Sonnet), one paper per call, about 50k tokens per paper. The main session (Opus) only reviews drafts and writes gap cards. Start each batch in a fresh session: a long main context is re-sent on every turn.

## Files

| Path | What |
| --- | --- |
| `kg/fetch_fulltext.py` | Fetches legal open-access full text via OpenAlex into `fulltext/<id>.txt` (gitignored), index in `fulltext/index.json` |
| `.claude/agents/paper-reader.md` | Sonnet subagent: reads one full text, writes `kg/drafts/<id>.json` |
| `kg/vocab_brief.py` | Compact vocabulary list with definitions (what the subagent reads instead of `vocab.json`) |
| `kg/queue_tool.py` | Claims papers and marks them done or skipped in `data/queue.json` (`claim`, `done`, `skip`, `release`, `stats`) |
| `kg/review_drafts.py` | Compact review view of drafts: questions with tags and anchors, reader notes that claim an error in the paper |
| `site/export.py` | Exports the graph, cards and records to `site/data/` for the GitHub Pages atlas |
| `kg/check_draft.py` | No-LLM check of a draft: structure, vocabulary, build.py tag rules, cross-references, numbers grounded in the full text |
| `kg/drafts/<id>.json` | Draft specs (committed; the source of the record and encoding). `EXAMPLE.json` shows the format |
| `kg/ingest.py` | Writes `reading_records/<id>.md` and `kg/encodings/<id>.json` from a draft |
| `reading_records/TEMPLATE.md` | Reading-record template (sections and front matter) |
| `kg/vocab.json`, `kg/vocab_tool.py` | Controlled vocabularies and the `add`, `merge`, `split`, `review` tool |
| `kg/build.py` | Builds `kg/graph.json` and `kg/vocab_report.md` (gap rules G1-G9; every lead has an id-based `key` and its old `label_key`) |
| `kg/gapcards/cards.json`, `kg/gapcards.py` | Gap cards and the closability + value checker; lead keys may be id, label or alias label keys |
| `kg/statements/`, `kg/statements.py` | Claims-graph statements (one JSON file each) and the step that sets card status (`card_progress.json`), lists reopened parked leads (`reopened_leads.json`) and papers that may already answer a card (`may_be_answered.json`) |
| `kg/gapcards/groups.json`, `kg/groups.py` | Medium and wide groups with permanent ids (M1-M9, W1-W6; M15 is an alias of M6) and their derived numbers (`groups_built.json`) |
| `kg/migrate_lead_keys.py` | Rewrites label lead keys to id keys (dry run unless `--write`); run before a review that renames or splits terms |
| `kg/tests/` | `python -m unittest discover -s kg/tests` (works on temporary copies of `kg/`) |

Paper IDs: `jssam-<doi suffix>`, `poq-<doi suffix>`, `jrsssa-<doi suffix>`, `sp-<year>-<number>`.

## Step 1 - Get a legal full text (script)

```bash
pip install -r requirements.txt                                      # once per container
python kg/fetch_fulltext.py --status open --journal POQ --limit 50   # or list paper ids
```

- Tries, in order: PMC via the Europe PMC API, then repository, arXiv and OSF copies listed by OpenAlex. Accepts a copy only if it is long enough to be the full paper and the title matches; strips the reference list; prepends the OpenAlex title and authors.
- Statuses in `fulltext/index.json`: `ok`; `publisher_only` (the only free copy is on academic.oup.com, which blocks scripts); `closed`; `no_usable_copy`; `not_in_openalex`.
- `publisher_only` papers: fall back to the manual route (WebFetch of the OUP page in a session, record `read_method` honestly as a fetched summary). Never use mirrors or caches to get around a block.
- `closed` papers: OpenAlex missed only about 1 in 20 readable papers in a check against the first 97, so do not search further by hand unless there is a specific reason.
- Fetching costs no Claude usage; run it well ahead of a batch so every claimed paper already has text on disk.

## Step 2 - Draft the record and encoding (paper-reader subagent)

Claim the papers first (`python kg/queue_tool.py claim A <ids>`, then commit and push the queue; see `HANDOFF.md`). Then run one `paper-reader` subagent per paper, several in parallel, each given only the `paper_id`. It reads the whole text, the vocabulary brief and `EXAMPLE.json`, writes `kg/drafts/<id>.json`, runs `check_draft.py` and fixes errors before replying in a few lines.

What the draft contains (same as the old reading record and encoding):
- Front matter: doi, title, authors, journal, date, `source_url`, `source_version` (say plainly if it is a preprint), `read_method`, `gaps_in_reading` (figures, supplements, garbled tables).
- Sections: Research question; Setup and estimand; Data (with access level); Methods; Assumptions; Evaluation design; Key results with numbers exactly as printed; Stated limitations; Stated future work; Claims and support; Reader notes (`[reader note]`).
- Encoding: contributions, claims, limitations, and 3-5 questions, each verifiable without new surveys, primary (fixing) method first in `uses`, linked by `resolves` / `tests`, each with `stakes` (which conclusion of the paper changes, and how) and `known` (what is already established). Rules: Questions section of `.claude/agents/paper-reader.md`.

Conventions (also in `vocab.json` > `encoding_conventions`): tag every limitation and question; limitation `concerns` are P.* or A.* terms; claim status is proven / simulated / empirical / asserted; report reporting problems with `P.reporting`, not `P.validity`. If no term fits, the subagent uses the nearest one and writes `(vocab proposal: ...)` into the item's text.

## Step 3 - Review and ingest (main session)

```bash
python kg/check_draft.py kg/drafts/<id>.json ...
python kg/ingest.py kg/drafts/<id>.json ...
```

Review each draft from a compact view, not the whole file: `python kg/review_drafts.py <ids>` (add `--full-notes` for every reader note). Check:
- Questions are specific and provable, and at least two link to a limitation or claim. Each has `stakes` and `known`. Drop a question if its stakes are vague, if `known` shows the answer exists, or if it only checks the paper's own proof or reruns its study. At most one generic audit (multiplicity correction, TOST, power, Lee or Manski bounds) per paper, and only when the main conclusion depends on it. Prefer questions that relax an assumption, carry the method into a survey setting, or settle a disagreement with other work.
- Any `[reader note]` that says the paper contains an error: verify it against `fulltext/<id>.txt` with grep before accepting.
- Authors present (fill from OpenAlex if empty), tags plausible (watch for terms used outside their definition).

Fix small problems in the draft JSON yourself and re-ingest; send a paper back to a new subagent only if the draft is unusable. Then mark the papers done: `python kg/queue_tool.py done <ids>` (or `skip <id> --note "..."` if no legal text).

## Step 4 - Rebuild the graph

Run `python kg/build.py`. It must report no build errors. Check the stats line and the gap counts by rule; read `vocab_report.md` for unused, provisional or queued (split) terms.

Every 25 papers: run `python kg/vocab_tool.py review --papers N`, merge or split terms that overlap or are too broad, check how the readers used the vocabulary (terms tagged on most new papers, terms used outside their definition, proposals in item text), re-tag, rebuild, and log the review in `vocab.json`. Keep every active term's definition filled: the subagent sees only `vocab_brief.py`.

## Step 5 - Gap cards

The graph's ranked gaps are leads, not research topics. Turn each new lead into one or more cards, or record why it produced none in `rejected_leads`, in a `kg/cards_<agent>_<batch>.py` script modelled on `kg/cards_a5.py` (Agent B writes to `cards_B.json`). Since 2026-12-13 every `rejected_leads` entry also carries `reopen` = {kind, when, target?, anchors?, setup?}: what would bring the leads back (kinds and examples in `kg/parked_leads_reopen.py`). For direction-level and no-narrow-result entries, write the one result that would turn the direction into a card as `target`.

G9 (untried assumption pair) leads come from contribution `relaxes`: two assumptions used together by 2+ papers, each relaxed alone somewhere, never together. A card built on a G9 lead may list both in `setup.relaxes`.

A card states ONE result in one sentence (at most 60 words, no ". " inside), anchored to specific claim / assumption / limitation / question IDs in named papers, with: setup (estimand, assumptions, at most one relaxed assumption, at most one transferred method), proof route (known techniques with references), verification (`proof`, `simulation`, `reanalysis_public` with `access`, or `reanalysis_tables`), open lemmas, novelty (quick search, e.g. the OpenAlex API: open / partly_done / solved, with references), contribution kinds, and value scores.

Run `python kg/gapcards.py`. It enforces the seven closability checks (anchored, single result, fixed setup, proof route, verifiable, at most one open lemma, not solved), computes reach, and ranks by tier (A: all pass, no open lemma, novelty open; B: all pass otherwise), then value score:

| Criterion | 2 | 1 | 0 |
| --- | --- | --- | --- |
| Consequence | Changes published estimates or common practice across many studies | One design or study type | Technical interest |
| Reach (computed) | 10+ papers | 6-9 | fewer |
| Formal core | Theorem, bound, iff, counterexample with proof | Formula without sharpness/optimality proof | - |
| Demonstrable | Public microdata or published tables | Simulation at reported values | Simulation only |
| Usable output | Drop-in estimator, rule, diagnostic, correction | Guidance | None |
| Corrective (bonus) | - | Overturns or qualifies a published claim | - |

Contribution kinds: bounds, decision_rule, impossibility, refutation, closed_form, design_rule, audit. Shortlist rule: `shortlist_policy` in `cards.json`. Check all leads are covered (the report prints `Leads covered`). Most G4 (method-for-property) leads are co-occurrence artifacts: reject them as `method-transfer artifact` unless an anchor states a provable gap.

Check every formula on a card numerically before committing it.

## Then

- Write `data/verification/<agent>-<batch>.json` (ids, source URLs, versions).
- Refresh the website: `python site/export.py` (after `build.py` and `gapcards.py`) and commit `site/data/`. It is the one generated output that is committed; pushing it to `main` redeploys the GitHub Pages atlas. Agent A runs it at the end of each batch.
- Commit and push (see `HANDOFF.md`); never commit generated files or `fulltext/`.
- Tell the user what changed in two or three lines: papers added, new terms, new or moved shortlist cards.
