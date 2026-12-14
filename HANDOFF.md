# Handoff: survey paper ingestion, two agents

This repo is the shared workspace for the concept graph of survey-methodology papers (JSSAM, POQ, JRSS A, Survey Practice) and the narrow research-gap cards built from it. Two agents in different accounts work on it:

- **Agent A** (primary, account mmcguire24): runs vocabulary reviews, owns `kg/gapcards/cards.json`, the shortlist and the claude.ai project copy.
- **Agent B** (second account): ingests papers and drafts its own gap cards.

The full procedure is in `PROCESS.md`. Read it first. This file adds the rules for working in parallel.

**Other work in this repo** (list-experiment graph, bounds engine, claims graph, holdout, idea-agent rounds, the 2x2 paper and its data): start at `docs/handoff/INDEX.md`, which links a guide for each piece and the branch map (`docs/handoff/BRANCHES.md`).

**Hard constraint on all research:** every result must be provable mathematically, computationally or theoretically. No new surveys.

## State (2026-12-11, after batch A8)

- 322 papers ingested (reading records in `reading_records/`, encodings in `kg/encodings/`). Batches A5-A8 were read in full with the pipeline below; the first 97 were read through WebFetch summaries.
- Graph: 5,606 nodes, 23,749 edges; 558 leads, all covered by a card or a recorded rejection.
- 69 gap cards (GC01-GC74, GCX1-GCX7, merged cards counted once). Batch A8 (100 papers) added no card: its 94 leads were rejected (see `kg/cards_a8.py`).
- Shortlist rule: every tier A or B card with value 9 or more, no size or per-kind cap, merged cards excluded (`shortlist_policy` in `cards.json`).
- Vocabulary review last run at 222 papers. Overdue (next was due at 247); Agent A runs it before batch A9.
- Queue (`data/queue.json`, 2026-12-11): 322 done, 205 skipped (no legal full text), 179 excluded (non-research, duplicates, front matter), 3,909 open.
- Medium and wide gap groups now live in `kg/gapcards/groups.json` with permanent ids (replaces `kg/hierarchy_test.py`, 2026-12-13). Agent B can ignore them.

## Claims-graph readiness (2026-12-13, branch `claude/claims-graph-readiness`, not yet merged)

- Lead keys: `build.py` gives every lead an id key (`G3|assumption:A.ignorable`) next to the label key. `gapcards.py` accepts either, plus keys built from term aliases, so renaming a term (keep the old label as an alias) no longer orphans leads. `gapcards_uncovered.json` still lists label keys, so batch scripts that match on label text keep working. 117 card lead keys already matched no current lead before this change; the report now lists them as stale.
- Parked leads: every `rejected_leads` entry has a `reopen` condition. New batch scripts add one when they park leads.
- Assumptions form a tree. New provisional children: `A.no_liars`, `A.no_overreport`, `A.no_design_effect`, `A.functional_form`, `A.distribution_family`, `A.covariance_spec`. Nothing was re-tagged; readers use the children from now on. Contributions may carry `relaxes` and `relative_to`; rule G9 uses them.
- Statements: `kg/statements/` is empty until the first set is added. `kg/statements.py` and `kg/groups.py` run after `gapcards.py`; their outputs are generated and gitignored. `cards.json` is never written by them.

## List-experiment field graph (2026-12-13, branch `claude/charming-allen-jalwul` off `claude/claims-graph-readiness`, not merged)

- `fields/list_experiments/` is a narrow graph for list experiments. It has its own profile of designs,
  estimators, estimands and assumptions, a census corpus (861 works from OpenAlex) used as its queue, per-paper
  records, rules F1-F5, and seeds for idea agents. See its README. It does not change `kg/` outputs, and it never
  writes `data/queue.json` or `kg/vocab.json`.
- The one shared script changed is `kg/fetch_fulltext.py`, which gains `--queue` and `--tier`. The default
  behaviour is unchanged.
- Records are written by the agent that claimed the paper in `corpus.json` (`field_queue.py claim`), one file per
  paper, as in the broad graph. Readers use `.claude/agents/list-reader.md`.

## Scope

All 24 journals are in scope, including the 12 econometrics and finance journals. Econometrics papers are read for **methods that could be carried into survey work**. Each one needs at least one transfer question: it names a concrete survey problem, says which of the paper's assumptions fail in survey data, and states what would have to be proved (see the reader prompt). Until the vocabulary has econometrics terms, readers tag these papers with nearest-fit terms and add vocab proposals. Agent A adds the terms at the next review.

## Ingestion pipeline (since batch A5)

Reading used to be the main cost. It now runs as script, then cheap model, then review:

1. `python kg/fetch_fulltext.py ...` fetches legal open-access text via OpenAlex into `fulltext/` (gitignored, no Claude usage). OUP pages block scripts; those papers are `publisher_only` and use the old WebFetch route.
2. One `paper-reader` subagent (Sonnet, `.claude/agents/paper-reader.md`) per paper reads the whole text and writes `kg/drafts/<id>.json`. About 50k tokens per paper (35-71k in batch A5).
3. The main session runs `kg/check_draft.py`, reviews a compact view of each draft, fixes small problems, then `kg/ingest.py`.

Details in `PROCESS.md`. Start each batch in a fresh session; the main session's context is the hidden cost.

## Sync routine

```bash
git pull --rebase                      # always first
pip install -r requirements.txt        # once per fresh container
python kg/build.py && python kg/gapcards.py && python kg/statements.py && python kg/groups.py   # rebuild generated files (not committed)
# claim papers (see below), commit, push
# ... ingest ...
git add -A && git commit -m "B: ingest jssam-smaf039, jssam-smaf038" && git push
```

- Pull before claiming, push the claim before reading, push again after each paper or small batch.
- If `git push` is rejected, `git pull --rebase`, rebuild, rerun `gapcards.py`, then push.
- Generated files except `site/data/` (`kg/graph.json`, reports, `gapcards_ranked.json`, `gapcards_uncovered.json`, `card_progress.json`, `reopened_leads.json`, `may_be_answered.json`, `groups_built.json`, `kg/specs/`) are in `.gitignore`. Never commit them; rebuild after every pull.

## Claiming papers

`data/queue.json` lists every paper with `status`: `open`, `claimed`, `done`, `skipped`, `excluded`.

1. Pick open papers **from the top of the queue**: claim the first open papers in file order, whole blocks of 5 where you can. The queue is sorted in interleaved blocks of 5 per journal (24 journals), each journal newest first, so working from the top covers every journal evenly. Both agents work from the top; claiming before reading keeps them from colliding. After adding papers, re-sort with `python harvest/queue_sort.py`. Change this rule only by editing this paragraph.
2. Claim with `python kg/queue_tool.py claim B <ids>` (sets `status: "claimed"`, `agent`, `claimed` date), commit and push before reading.
3. When finished run `python kg/queue_tool.py done <ids>`; if no legal full text, `python kg/queue_tool.py skip <id> --note "what was tried"`. `release <ids>` gives up a claim.
4. A claim older than 3 days with no commit may be taken over; say so in the commit message.

## Who writes what

| Files | Rule |
|---|---|
| `reading_records/<id>.md`, `kg/encodings/<id>.json`, `kg/drafts/<id>.json` | Written only by the agent that claimed the paper. One file per paper, so no conflicts. |
| `fulltext/` | Local cache, gitignored. Never commit (licences vary). |
| `kg/vocab.json` | **Agent A only.** Agent B proposes terms in `kg/vocab_proposals_B.json` (same fields `vocab_tool.py add` requires: nearest terms, distinctness test, and for facets/error sources bad fit and not-combination). Until merged, tag with the nearest existing term and note the proposal id in the limitation or question text. Agent A merges proposals at each 25-paper review. |
| `kg/gapcards/cards.json` | **Agent A only.** IDs GC65 onward. |
| `kg/gapcards/cards_B.json` | **Agent B only.** Same schema; IDs `GCB01`, `GCB02`, ... `gapcards.py` merges it automatically and fails on duplicate IDs. |
| `data/verification/<agent>-<batch>.json` | One file per batch per agent (for example `B-b1.json`): ingested ids, sources used, skipped DOIs with reasons. `data/verification_log.json` is the frozen record of batches 2-4. |
| `kg/gapcards/groups.json` | **Agent A only.** Ids are permanent: retire or merge a group, never reuse or renumber its id. |
| `kg/statements/<set>/<id>.json` | Written by the agent working that set; one file per statement, so no conflicts. Statement ids are unique across sets. |
| `site/data/` | **Agent A only**, regenerated by `python site/export.py` at the end of each batch. The one generated output that is committed (it feeds GitHub Pages). |
| `kg/*.py` scripts | Change only with a note in the commit message; tell the other agent if behaviour changes. |
| `PROCESS.md`, `HANDOFF.md` | Agent A, or both by agreement. |

## Per-paper workflow (summary of PROCESS.md)

1. **Legal full text.** `python kg/fetch_fulltext.py` (OpenAlex open-access locations; no LLM). For `publisher_only` papers, fall back to WebFetch of the OUP page (search first; WebFetch only opens URLs from search results) and say in `read_method` that it was a fetched summary. Never use mirrors or caches to get around a block. Papers with no legal full text are skipped with a note.
2. **Draft** with the `paper-reader` subagent, one paper per call: it reads `fulltext/<id>.txt` in full and writes `kg/drafts/<id>.json` (reading record sections plus encoding), then runs `kg/check_draft.py`.
3. **Review and ingest.** `python kg/check_draft.py` then review the questions, limitations and reader notes; grep the full text before accepting a reader note that says the paper is wrong; `python kg/ingest.py kg/drafts/<id>.json`. 3-5 questions per paper, each verifiable without new surveys.
4. **Rebuild** `python kg/build.py` (must report no build errors); check the stats line and `kg/vocab_report.md`.
5. **Gap cards.** Cover every new lead in `gapcards_uncovered.json` with a card or a recorded rejection, in a `kg/cards_<agent>_<batch>.py` script modelled on `kg/cards_a5.py` (Agent B writes to `cards_B.json`). Run a quick novelty search per card, check any formula numerically, run `python kg/gapcards.py` until `Leads covered` is complete.

## Lessons from batch A6 (50 papers, five waves of 10)

- Readers ran as foreground waves of 10 parallel subagents, so each wave cost one main-session turn. Sonnet use was about 58k tokens per paper (36-110k); review, ingest and push took one or two turns per wave.
- `check_draft.py` now also rejects non-S.* structure tags (build.py failed on one draft) and joins thousands that PDF extraction splits across lines.
- The 50 papers produced 104 leads but only 2 cards (GC71, GC72, both tier B). 74 of the leads were G4 method-transfer artifacts, inflated because readers list EVAL.simulation first on questions (46 of 50 papers) instead of the fixing method. POQ questions were again mostly template audits (multiplicity, TOST, minimum detectable effects).
- Reader notes flagged text-versus-table errors in many papers; all ten spot-checked against the full text were confirmed.

## Lessons from batch A8 (100 papers, first batch from the 24-journal queue)

- 48 of the 100 papers were econometrics. In 42 of them, every contribution had error source `NA`, and readers tagged them with nearest-fit terms. The 94 leads gave no card: 67 were G4 method-transfer artifacts and 25 were G1 restatements of performance claims. The methods are often transferable (randomized-regressor standard errors, MinP multiple testing, changes-in-changes with underreporting, tighter Lee bounds), but questions stayed in each paper's own setting and the vocabulary has no terms for the methods. Hence the transfer-question rule in Scope and the econometrics terms planned for the next vocabulary review.
- About half of the questions on applied papers were generic audits (multiplicity, TOST, power, bounds). On theory papers, questions mostly asked for the paper's own proofs to be checked.
- From batch A9 on, every question needs `stakes` (which conclusion of the paper changes, and how) and `known` (what is already established). `check_draft.py` errors without them and warns when more than one question is a generic audit. The rules are in the Questions section of `.claude/agents/paper-reader.md`. When reviewing a wave, read the questions first: rewrite or drop any whose stakes are vague or whose `known` shows the answer already exists.
- Reader notes again found reporting errors that held up against the text (e.g. a statistic printed as 78.73 where the paper's own numbers give 74.73). One note of 40 spot-checked was wrong and was removed.

## Lessons from batch A5 (first full-text batch)

- Full-text reading surfaced about 15 concrete reporting errors (counts, sample sizes, a figure printed as 26 million where the paper's own formula gives 2.5 million) that summaries had hidden. Spot-check such reader notes against the text before accepting them.
- Readers misuse vocabulary terms whose definition is blank or vague (THEORY.design was used for asymptotic theory). Keep every definition filled.
- POQ survey experiments tend to produce template questions (multiplicity, TOST, Lee bounds) that end as textbook rejections; JRSS A papers produce more distinctive questions.
- Papers without a survey error source yield cards at the same rate as survey papers (54% vs 57% anchor a card; 8 of 28 shortlisted cards). Do not filter them out.

## Lessons from batches 1-4

- Paywalls cut JSSAM and POQ hit rates a lot; arXiv and institutional repositories (Southampton, UCL, White Rose, author sites) recovered many. If OpenAlex or alphaXiv connectors are available, use them to find open-access copies first.
- `specgen.py` accepts lists for reading-record sections and joins them as bullets.
- Card setups must use vocabulary ids (`A.correct_spec`, `A.ignorable`, `E.fp_mean`, ...); the checker rejects unknown terms. Verification modes: `proof`, `simulation`, `reanalysis_public`, `reanalysis_tables`.
- Mark novelty `partly_done` when the maths is textbook and only the application is new, so one-paper corrections do not crowd the shortlist.
- Method-for-property (G4) leads are often artifacts of co-occurrence; reject them with reason `method-transfer artifact` when no anchor states a provable gap. G8 empty facet cells are `direction-level`.

## Not to do

- Do not edit another agent's papers, card file or proposals file.
- Do not hand-edit generated files or commit them.
- Do not run new surveys or propose results that need them.
