# Narrow list-experiment graph

**What.** A narrow version of the gap graph for one field, list experiments (item count technique). It reads the
field as a census, records each paper in list-experiment terms (designs, estimators, estimands, assumptions each
result needs and relaxes), runs gap rules F1-F5 over that model, and writes seeds for idea agents.

**Where.** `fields/list_experiments/` on branch `claude/charming-allen-jalwul` (3f20ee3) and every later branch.
Full guide: `fields/list_experiments/README.md` (files table, workflow, model, rules, state). Built by the Claude
Code session "List-experiment gap graph". Plan Doc: "Narrowing the gap graph to list experiments: big ideas"
https://claude.ai/artifact/NGaXGoPXGNVHRTVhN1kTmL.

**State (2026-12-13, unchanged since).**

- Census `corpus.json`: 861 works from OpenAlex (20 core, 82 methods, 647 applied after cleaning).
- 52 field records (15 core, 34 methods, 3 light), 239 results, 100 lists (24 with public data).
- Leads: 30 F1, 161 F2, 0 F3, 3 F4, 35 F5. Gap pass LE1: cards LE-C1 (design-effect breakdown for the Blair,
  Coppock and Moor 2020 meta-analysis) and LE-C2 (prevalence under ceiling/floor liars plus top-biased error);
  every other lead is covered by a recorded rejection with a reopen condition.
- The F1 lead "design effect and liars relaxed together" is parked as the holdout (`holdout.md`).

**Run and check.**

```bash
python fields/list_experiments/check.py                 # profile and records, 0 errors expected
python fields/list_experiments/build.py                 # build/ (generated): graph, leads, seeds, report.md
python fields/list_experiments/cards_check.py
python -m unittest discover -s fields/list_experiments/tests
python fields/list_experiments/field_queue.py stats
```

New papers: `field_queue.py next/claim`, `kg/fetch_fulltext.py --queue fields/list_experiments/corpus.json`, one
`list-reader` subagent per paper (`.claude/agents/list-reader.md`), `check.py`, `field_queue.py done`, `build.py`.

**Open.**

- 5 core papers have no legal full text (Droitcour et al. 2004, Tsuchiya et al. 2007, Glynn 2013, Trappmann
  et al. 2014, Li 2019); 45 methods papers were skipped. Owner-uploaded PDFs would fill these.
- Unmerged profile proposals from readers (list in the field README).
- Most of the 647 applied papers are unread; seeds say how much of the core and methods tiers were read
  (`field_read`), so "open" means "no record covers it", not "the literature lacks it".
- Rounds 1-5 found corrections the field records do not carry yet (for example a one-list upward-movement
  correction, the two-gap minimum design-effect formula wrong for J >= 4). They live as statements in
  `kg/statements/list_ideas/`.

**Relations.** Seeds feed the idea agents (`idea-agents.md`). The bounds engine (`bounds-engine.md`) checks the
card formulas. Statements about the cards and ideas live in the claims graph (`claims-graph.md`), checked by
`fields/list_experiments/statements_check.py`. Field terms name their nearest broad term, so records project onto
`kg/vocab.json`.
