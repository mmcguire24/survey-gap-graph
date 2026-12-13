# List-experiment field graph

A narrow version of the survey gap graph for one field: list experiments (the item count technique). It reads the
whole field as a census rather than the newest papers first. Each paper is recorded in list-experiment terms:
designs, estimators, estimands, and the assumptions each result needs and relaxes. Gap rules then run over that
model. The graph's output is a seed file for idea agents. Each seed is a gap, the papers it rests on, the unread
papers to read next, and public data that could check it.

It sits beside the broad graph and changes nothing in it. Every field term names its nearest broad term (`broad` in
`profile.json`), so records can be projected onto `kg/vocab.json`. Plan: the "Narrowing the gap graph to list
experiments: big ideas" doc (ideas 1, 3, 4 and 6 are built here; 2, the LP identification engine, is not yet built).

## Files

| Path | What | Committed |
| --- | --- | --- |
| `profile.json` | Field model: 10 designs, 17 estimators (each with the assumptions it needs), 9 estimands, 24 assumptions in 11 dimensions with an implication order and a formal statement on response types, 6 diagnostics | yes |
| `core_seeds.json` | The methods core (20 papers, read in full first whatever the year) | yes |
| `harvest.py` | OpenAlex census, no LLM: writes `corpus.json` | yes |
| `corpus.json` | 861 works with tier (core, methods, applied, data, registration, other), reading order, keyword flags, status | yes (it is the field's queue) |
| `field_queue.py` | `next`, `claim`, `done`, `skip`, `out`, `tier`, `release`, `stats` on the corpus | yes |
| `records/<paper_id>.json` | One field record per paper read | yes |
| `EXAMPLE_record.json` | Record format with every field (invented content) | yes |
| `check.py`, `fieldlib.py` | Checks the profile against `kg/vocab.json` and the records against the profile | yes |
| `build.py` | Builds `build/`: graph, coverage table, data catalog, leads, seeds, report | yes |
| `build/` | Generated; rebuild after every pull | no |
| `decisions.json` | Optional: `{"leads": {key: {decision: card, parked, rejected or holdout; reason; reopen}}}` | yes, when added |
| `tests/` | `python -m unittest discover -s fields/list_experiments/tests` | yes |
| `../../.claude/agents/list-reader.md` | Sonnet reader: one paper, full or light, writes its record | yes |

## Workflow

```bash
python fields/list_experiments/harvest.py                    # refresh the census (keeps statuses)
python fields/list_experiments/field_queue.py next 10        # reading order: core, methods, applied; oldest first
python fields/list_experiments/field_queue.py claim A <ids>  # commit and push the claim before reading
python kg/fetch_fulltext.py --queue fields/list_experiments/corpus.json <ids>   # legal full text, no LLM
# one list-reader subagent per paper (paper_id + depth); papers with a main-graph reading record reuse it
python fields/list_experiments/check.py                      # must report 0 errors
python fields/list_experiments/field_queue.py done <ids>
python fields/list_experiments/build.py                      # then read build/report.md and build/seeds.json
```

Depth: core and methods papers are read in full (results, relaxations, questions). Applied papers get a light
record: lists fielded, design, J, arm sizes, estimator, estimate, diagnostics and whether the data are public. The
harvest tier is a keyword guess (about 70% precise for methods). Correct it with `field_queue.py tier` or `out`.

## The model

Each result takes one level per assumption dimension: design effect, liars, nonstrategic error, randomization,
sampling, order, and the model dimensions (control count, sensitive trait, direct question, external quantities,
outcome). Levels are ordered by `implies`. For example, no liars implies liars only at the ceiling or floor, which
implies one-sided concealment. A relaxation `{drop, to, relative_to}` moves one dimension to a weaker level. A result
covers a cell if it targets the estimand (or one that extends it) and is at least as weak in every moved dimension.

| Rule | Fires when |
| --- | --- |
| F1 untried relaxation pair | For one estimand, two dimensions are each relaxed by some result but no result relaxes both. `aim_first` gives the most modest open cell. This is the lattice form of the broad graph's G9. |
| F2 design or estimand transfer | A result exists for design A (or for an estimand), but no result covers a design that generalizes A and is used in the field (or an estimand that extends it). |
| F3 test without a bound | A diagnostic rejected an assumption in some list, or a paper proposes it, and no result for that design (or a base design) says what is identified once it fails. |
| F4 rejected but assumed | A diagnostic rejected an assumption in 2 or more lists, yet the estimators the lists use still assume it. |
| F5 checkable claim | An identification, bound or estimator result is only asserted or simulated. These are targets for the LP engine or a simulation benchmark. |

Each seed in `build/seeds.json` carries: the gap in words, its anchors, related read records, `read_next` (up to 8
unread corpus papers whose keyword flags match the lead's terms, core first), usable public data, broad-vocabulary
terms for searching the broad graph, and `field_read`, the share of the core and methods tiers read so far. A seed
is only as trustworthy as that share. "Open" means no field record covers the gap, not that the literature lacks it.

## Holdout for the blind test

Our own joint sharp set (no liars and no design effect relaxed together) stays out of the records and statements
until the methods core has been read and the rules have run. The test is whether F1 proposes that pair on its own,
and from which papers. Do not put that result, or questions about it, into records or examples.

## State (2026-12-13)

- Census: 861 works from OpenAlex, of which 752 are open to read. That is 20 core, 82 methods and 650 applied after
  removing 30 duplicates, plus 70 datasets and 9 unscreened works (registrations and other).
- Records: 40, all read by Sonnet list-readers on 2026-12-13 and reviewed in the main session. They are 8 core
  papers (Corstange 2009, Blair and Imai 2012, Aronow et al. 2015, Ahlquist 2017, Krumpal et al. 2018, Blair, Coppock
  and Moor 2020, Kuhn and Vivyan 2021, Diaz 2023), the 29 methods papers with legal full text, and 3 light records
  for the Survey Research Methods 20(3) lists. Together they hold 168 results and 63 lists, 15 of them with public
  microdata or count tables. The other 53 methods papers had no legal text by script and are marked skipped.
- Leads: 19 F1, 114 F2 (76 design, 38 estimand), 0 F3, 3 F4, 24 F5. The top leads are F4: no design effect is
  rejected in 13 lists and no liars in 11, and both are still assumed by the estimators used. F1 still proposes
  prevalence with the design effect and liars relaxed together. Its modest open cells are now monotone design
  effect with ceiling/floor liars or with bounded liars, since the methods papers added one-sided (variant Poisson
  ICT) and bounded (Li bounds applied) liar levels. Li 2019 and Blair, Chou and Imai 2019 are still unread.
- Review fixes made by hand: question relaxation tags on Ahlquist, Krumpal et al. and Imai-type control models
  (le-W2300531665 Q1); Corstange's data status. Unsupported relaxations were removed: a Glynn truncation application
  (le-W2913316735 R3), a simulation (le-W4395674487 R4), a Bayesian-prior paper's sampling claim (le-W7124448000 R1)
  and a control-independence claim (le-W4363676797 R2). LA.auxiliary_known was added to le-W2886805920 R1.
  Misprints were confirmed against the text: Study B arm means in le-W2294293221 Table 2, and Table 4's 0.0 vs 1.8
  in le-W2913316735.
- Unmerged profile proposals from readers. From the core papers: a carryover design-effect test for double lists,
  top-biased error as its own term, control count independent of the trait, Aronow et al.'s Placebo Test II, and an
  ML/NLS misspecification test. From the methods papers: Poisson item count terms (design, Poisson control model, EM
  estimator), single-sample designs (count plus distance, OR items) and their moment estimator, a multinomial control
  model, known control-item means, more-is-better as a validation assumption, a no-trend-across-waves assumption
  for longitudinal lists, an order-effect check, a false-positive-rate estimand, a willingness-to-pay share,
  and a Glynn piecewise truncation estimator.
- Legal full text for the core by script: 8 of 20. Closed or unusable: Droitcour et al., Tsuchiya et al., Imai 2011,
  Trappmann et al., Blair, Imai and Lyall, Rosenfeld et al., Imai, Park and Greene, Chou et al., Blair, Chou and
  Imai, Li 2019, Riambau and Ostwald. Glynn 2013 is publisher-only (OUP). Several of these are on authors' own
  sites; uploaded PDFs you can legally use would fill the gap.
