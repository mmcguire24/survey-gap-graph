# Handoff: survey paper ingestion, two agents

This repo is the shared workspace for the concept graph of survey-methodology papers (JSSAM, POQ, JRSS A, Survey Practice) and the narrow research-gap cards built from it. Two agents in different accounts work on it:

- **Agent A** (primary, account mmcguire24): runs vocabulary reviews, owns `kg/gapcards/cards.json`, the shortlist and the claude.ai project copy.
- **Agent B** (second account): ingests papers and drafts its own gap cards.

The full procedure is in `PROCESS.md`. Read it first. This file adds the rules for working in parallel.

**Hard constraint on all research:** every result must be provable mathematically, computationally or theoretically. No new surveys.

## State at handoff (2026-12-02)

- 97 papers ingested (reading records in `reading_records/`, encodings in `kg/encodings/`).
- Graph: 1,323 nodes, 4,343 edges; 234 leads, all covered by a card or a recorded rejection.
- 59 gap cards (GC01-GC64, GCX1-GCX7); 52 pass the closability checks (7 tier A, 45 tier B).
- Shortlist rule: every tier A or B card with value 9 or more, no size or per-kind cap, merged cards excluded (`shortlist_policy` in `cards.json`).
- Vocabulary review last run at 97 papers. Next review at 122.
- Queue (`data/queue.json`): 97 done, 39 skipped (no legal full text), 78 excluded (non-research), 796 open.
- Experimental, not yet kept: medium and wide gap lists (`kg/hierarchy_test.py`, `kg/gapcards/hierarchy_test.json`). Agent B can ignore them.

## Sync routine

```bash
git pull --rebase                      # always first
python kg/build.py && python kg/gapcards.py   # rebuild generated files (they are not committed)
# claim papers (see below), commit, push
# ... ingest ...
git add -A && git commit -m "B: ingest jssam-smaf039, jssam-smaf038" && git push
```

- Pull before claiming, push the claim before reading, push again after each paper or small batch.
- If `git push` is rejected, `git pull --rebase`, rebuild, rerun `gapcards.py`, then push.
- Generated files (`kg/graph.json`, reports, `gapcards_ranked.json`, `gapcards_uncovered.json`, `kg/specs/`) are in `.gitignore`. Never commit them; rebuild after every pull.

## Claiming papers

`data/queue.json` lists every paper with `status`: `open`, `claimed`, `done`, `skipped`, `excluded`.

1. Pick open papers. **Default split:** Agent B takes JSSAM, Agent A takes POQ and JRSS A, each most recent first. Change the split only by editing this paragraph.
2. Set `status: "claimed"`, `agent: "B"`, `claimed: "<date>"`, commit and push before reading.
3. When finished set `done`; if no legal full text, set `skipped` with a `note` (what was tried).
4. A claim older than 3 days with no commit may be taken over; say so in the commit message.

## Who writes what

| Files | Rule |
|---|---|
| `reading_records/<id>.md`, `kg/encodings/<id>.json` | Written only by the agent that claimed the paper. One file per paper, so no conflicts. |
| `kg/vocab.json` | **Agent A only.** Agent B proposes terms in `kg/vocab_proposals_B.json` (same fields `vocab_tool.py add` requires: nearest terms, distinctness test, and for facets/error sources bad fit and not-combination). Until merged, tag with the nearest existing term and note the proposal id in the limitation or question text. Agent A merges proposals at each 25-paper review. |
| `kg/gapcards/cards.json` | **Agent A only.** IDs GC65 onward. |
| `kg/gapcards/cards_B.json` | **Agent B only.** Same schema; IDs `GCB01`, `GCB02`, ... `gapcards.py` merges it automatically and fails on duplicate IDs. |
| `data/verification/<agent>-<batch>.json` | One file per batch per agent (for example `B-b1.json`): ingested ids, sources used, skipped DOIs with reasons. `data/verification_log.json` is the frozen record of batches 2-4. |
| `kg/*.py` scripts | Change only with a note in the commit message; tell the other agent if behaviour changes. |
| `PROCESS.md`, `HANDOFF.md` | Agent A, or both by agreement. |

## Per-paper workflow (summary of PROCESS.md)

1. **Legal full text.** OUP publisher HTML pages often serve full text when the PDF link fails. Otherwise search for arXiv, PMC, repository or author copies. WebFetch only opens URLs that appeared in search results, so search first. Match title, authors, DOI; note preprint vs publisher version. Never use mirrors or caches to get around a block. Abstract-only papers are skipped.
2. **Reading record** from `reading_records/TEMPLATE.md`: read as an expert in survey research and econometrics; paraphrase only; mark your judgments `[reader note]`; record partial reads in `gaps_in_reading`.
3. **Encode** with `kg/specgen.py` helpers in a `kg/specs_<agent>_<batch>.py` script, then `python kg/ingest.py kg/specs/<id>.json`. 3-5 questions per paper, each verifiable without new surveys. Primary (fixing) method first in `uses`. Report reporting/consistency problems with `P.reporting`, not `P.validity`.
4. **Rebuild** `python kg/build.py`; check the stats line and `kg/vocab_report.md`.
5. **Gap cards.** Cover every new lead in `gapcards_uncovered.json` with a card or a recorded rejection, in a `kg/cards_<agent>_<batch>.py` script modelled on `kg/cards_b4.py` (Agent B writes to `cards_B.json`). Run a quick novelty search per card, check any formula numerically, run `python kg/gapcards.py` until `Leads covered` is complete.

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
