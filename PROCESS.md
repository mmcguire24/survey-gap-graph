---
name: survey-paper-ingestion
description: Ingest survey-methodology papers into the Academic Research concept graph - find a legal full text, write a reading record, encode against the controlled vocabulary, rebuild the graph and run gap cards. Use when adding, re-reading or re-encoding papers from the AAPOR paper database.
---

# Survey paper ingestion

Turns one paper into graph data in five steps: get a legal copy, write a reading record, encode it, rebuild the graph, then draft and check gap cards. The reading record is written once; everything after it can be redone from the record without rereading the paper.

Hard constraint on everything downstream: research questions must be provable mathematically, computationally or theoretically. No new surveys.

## Files (Academic Research project, under `claude/`)

| Path | What |
| --- | --- |
| `reading_records/TEMPLATE.md` | Reading-record template |
| `reading_records/<paper_id>.md` | One record per paper |
| `kg/vocab.json` | Controlled vocabularies, growth policy, encoding conventions, audit log |
| `kg/vocab_tool.py` | `add`, `merge`, `split`, `review` for vocabulary terms |
| `kg/encodings/<paper_id>.json` | One encoding per paper |
| `kg/build.py` | Builds `kg/graph.json` and `kg/vocab_report.md` (gap rules G1-G8) |
| `kg/gapcards/cards.json`, `kg/gapcards.py` | Gap cards and the closability + value checker |

At the start of a session, pull these from the project into a local working folder (`/home/claude/kg`, `/home/claude/reading_records`) with `project_read`. After any change, write the changed files back with `project_write` (same paths).

Paper IDs: `jssam-<doi suffix>` (e.g. `jssam-smae041`), `poq-<doi suffix>`, `sp-<year>-<number>` (e.g. `sp-2025-0016`).

## Step 1 - Get a legal full text

Skip abstract-only papers for now.

- **Survey Practice:** open the publisher PDF URL (tracking parameters removed) with WebFetch and match title, authors, DOI and date.
- **JSSAM / POQ:** WebSearch for arXiv, PMC, institutional repository or author copies. WebFetch only opens URLs that appeared in the conversation or in search results, so search first, then fetch the result URL. Confirm title and DOI match; note publisher version vs preprint and the license.
- "Verified" means the full text was opened and matched, not a landing page.
- PMC returns a download interstitial and some repositories (e.g. ecommons viewcontent) error: mark these for a manual check rather than working around them. Do not use curl, mirrors or caches to get around a declined site.
- User-supplied PDFs: extract text with `pypdf`, and render pages with `pdftoppm` to check equations and tables the text extraction garbles.

## Step 2 - Write the reading record

Copy `TEMPLATE.md` to `reading_records/<paper_id>.md` and fill every section. Read as an expert in survey research and econometrics.

- Front matter: paper_id, doi, title, authors, journal, date, source_url actually read, source_version, read_method (say plainly if the fetch returned a summary rather than the full text), read_date, record_version, gaps_in_reading.
- Sections: Research question; Setup and estimand; Data (name, size, period, **access level**: public / aggregate only / restricted / proprietary); Methods (enough to reconstruct); Assumptions; Evaluation design; Key results with numbers; Stated limitations; Stated future work; Claims and support (one line each: claim | proof / simulation / application / citation / argument / none | where); Reader notes.
- Paraphrase only, no copied passages. Mark anything that is your judgment as `[reader note]` (inconsistencies between text and tables, untested claims, missing multiplicity control).

## Step 3 - Encode

Write `kg/encodings/<paper_id>.json` from the reading record:

- `contributions`: id, text, error_source, structure, regime, methods, estimands, assumptions, datasets.
- `claims`: id, text, properties, evidence, status (`proven` / `simulated` / `empirical` / `asserted`), contribution.
- `limitations`: id, text, concerns (vocab terms).
- `questions` (3-5, each verifiable without new surveys): id, text, structure, error_source, uses, proves, relaxes, targets, tests, resolves.

Conventions (also in `vocab.json` > `encoding_conventions`):
- List a question's primary (fixing) method first in `uses`; the method-transfer rule credits only the first specific method.
- Tag every limitation and question with at least one vocabulary term.
- Report reporting/consistency problems with `P.reporting`, not `P.validity`.

### New vocabulary terms

Reuse an existing term whenever one fits (add an alias if wording differs). Otherwise add through `vocab_tool.py add`, which refuses duplicates and requires:
- the 1-3 nearest existing terms and a one-line distinctness test (`--nearest`, `--distinct`);
- for facets (structure, regime) and error sources, also `--bad-fit` (which paper existing values tag badly, and why) and `--not-combination`.

New terms start provisional. Claude adds and merges terms without asking the user, but every addition is audited as above.

## Step 4 - Rebuild the graph

Run `python kg/build.py`. Check the stats line and the gap counts by rule; read `vocab_report.md` for unused, provisional or queued (split) terms.

Every 25 papers: run `python kg/vocab_tool.py review --papers N`, merge or split terms that overlap or are too broad, re-tag the split queue, rebuild, and log the review in `vocab.json`.

## Step 5 - Gap cards

The graph's ranked gaps are leads, not research topics. Turn each new lead into one or more cards in `kg/gapcards/cards.json`, or record why it produced none in `rejected_leads`.

A card states ONE result in one sentence, anchored to specific claim / assumption / limitation / question IDs in named papers, with: setup (estimand, assumptions, at most one relaxed assumption, at most one transferred method), proof route (known techniques with references), verification (proof, simulation, public-data reanalysis, or published tables), open lemmas, novelty (quick WebSearch: open / partly_done / solved, with references), contribution kinds, and value scores.

Run `python kg/gapcards.py`. It enforces the seven closability checks (anchored, single result, fixed setup, proof route, verifiable, at most one open lemma, not solved), computes reach, and ranks by tier (A: all pass, no open lemma, novelty open; B: all pass otherwise), then value score:

| Criterion | 2 | 1 | 0 |
| --- | --- | --- | --- |
| Consequence | Changes published estimates or common practice across many studies | One design or study type | Technical interest |
| Reach (computed) | 10+ papers | 6-9 | fewer |
| Formal core | Theorem, bound, iff, counterexample with proof | Formula without sharpness/optimality proof | - |
| Demonstrable | Public microdata or published tables | Simulation at reported values | Simulation only |
| Usable output | Drop-in estimator, rule, diagnostic, correction | Guidance | None |
| Corrective (bonus) | - | Overturns or qualifies a published claim | - |

Contribution kinds: bounds, decision_rule, impossibility, refutation, closed_form, design_rule, audit. The shortlist (12) caps each primary kind at 3 so it stays varied. Check all leads are covered (the report prints `Leads covered`).

Where a card carries a formula, check it numerically before reporting it.

## Then

- Write changed files back to the project.
- Update the shortlist doc ("Narrow Gap Shortlist") if the shortlist changed.
- Tell the user what changed in two or three lines: papers added, new terms, new or moved shortlist cards.
