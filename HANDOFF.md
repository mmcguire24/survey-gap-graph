# Handoff: survey paper ingestion, two agents

This repo is the shared workspace for the concept graph of survey-methodology papers (JSSAM, POQ, JRSS A, Survey Practice) and the narrow research-gap cards built from it. Two agents in different accounts work on it:

- **Agent A** (primary, account mmcguire24): runs vocabulary reviews, owns `kg/gapcards/cards.json`, the shortlist and the claude.ai project copy.
- **Agent B** (second account): ingests papers and drafts its own gap cards.

The full procedure is in `PROCESS.md`. Read it first. This file adds the rules for working in parallel.

**Hard constraint on all research:** every result must be provable mathematically, computationally or theoretically. No new surveys.

## State at handoff (2026-12-03)

- 172 papers ingested (reading records in `reading_records/`, encodings in `kg/encodings/`). The last 75 (batches A5 and A6) were read in full with the new pipeline below; the first 97 were read through WebFetch summaries.
- Graph: 2,741 nodes, 10,869 edges; 392 leads, all covered by a card or a recorded rejection.
- 67 gap cards (GC01-GC72, GCX1-GCX7); 60 pass the closability checks (7 tier A, 53 tier B); 31 shortlisted.
- Shortlist rule: every tier A or B card with value 9 or more, no size or per-kind cap, merged cards excluded (`shortlist_policy` in `cards.json`).
- Vocabulary review last run at 172 papers. Next review at 197.
- Queue (`data/queue.json`, updated 2026-12-10): 222 done, 35 skipped (no legal full text), 164 excluded (non-research), 4,194 open across 24 journals (2025-2026 added from Crossref and OpenAlex; see `harvest/README.md`). No topic filter: every open paper is in scope, including non-survey JRSS A papers.
- Experimental, not yet kept: medium and wide gap lists (`kg/hierarchy_test.py`, `kg/gapcards/hierarchy_test.json`). Agent B can ignore them.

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
python kg/build.py && python kg/gapcards.py   # rebuild generated files (they are not committed)
# claim papers (see below), commit, push
# ... ingest ...
git add -A && git commit -m "B: ingest jssam-smaf039, jssam-smaf038" && git push
```

- Pull before claiming, push the claim before reading, push again after each paper or small batch.
- If `git push` is rejected, `git pull --rebase`, rebuild, rerun `gapcards.py`, then push.
- Generated files except `site/data/` (`kg/graph.json`, reports, `gapcards_ranked.json`, `gapcards_uncovered.json`, `kg/specs/`) are in `.gitignore`. Never commit them; rebuild after every pull.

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
