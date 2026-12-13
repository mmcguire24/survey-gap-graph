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
| `fetch_url.py`, `found_sources.json` | Saves a legal full text found by hand or web search (strict title check, no shadow libraries or ResearchGate/Academia); the log of where each came from | yes |
| `cards_le1.py` | Gap pass LE1: writes `gapcards/cards.json` (cards in the broad card schema with field ids, plus rejected lead groups with reopen conditions) | yes |
| `gapcards/cards.json` | The field's gap cards | yes |
| `cards_check.py` | Seven closability checks, reach, tier, value, and lead coverage for the field cards | yes |
| `checks/` | Numerical checks of the formulas on the cards (`le_c2_lp.py` needs scipy) | yes |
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
`pipeline/holdout_guard.py` checks this by file content across `bounds/`, this folder and `kg/statements/`;
`pipeline/exposure_log.json` records where the result has already been seen. Whether the test is kept with those
exposures recorded or a new holdout is chosen is still open.

## Pipeline for idea agents

`pipeline/` holds the briefs, checks and data layer for idea agents, prior-work agents and refuters, and the prior
work registry that feeds `kg/statements/prior_work/`. Run `python fields/list_experiments/pipeline/check_all.py`
before pushing. See `pipeline/README.md`.

## State (2026-12-13)

- Census: 861 works from OpenAlex, of which 749 are open to read. That is 20 core, 82 methods and 647 applied after
  removing 30 duplicates and 3 off-topic works (multiple price list studies the query matched on "list"), plus 70
  datasets and 9 unscreened works (registrations and other).
- Records: 52, all read by Sonnet list-readers on 2026-12-13 and reviewed in the main session. They are 15 core
  papers, 34 methods papers and 3 light records for the Survey Research Methods 20(3) lists. Together they hold
  239 results and 100 lists, 24 of them with public microdata or count tables.
- Full text: 37 papers by kg/fetch_fulltext.py. The other 15 were found by web search on author pages, university
  repositories and working-paper series, then saved with fetch_url.py. Their sources are in found_sources.json.
  fetch_url.py refuses shadow libraries and ResearchGate/Academia uploads. It also requires the title to open the
  text: a looser check let 5 papers that only cite the target pass, and those were caught and removed.
- Still without legal text:
  - 5 core papers: Droitcour et al. 2004, Tsuchiya et al. 2007, Glynn 2013, Trappmann et al. 2014, and Li 2019.
    The Trappmann manuscript on BORIS Bern sits behind a bot wall. Li 2019 is chapter II of the author's Caltech
    dissertation, which did not respond from this network.
  - 45 methods papers: marked skipped.
  Uploaded PDFs you can legally use would fill these gaps.
- Leads: 30 F1, 161 F2 (118 design, 43 estimand), 0 F3, 3 F4, 35 F5.
  - Top leads are F4: no design effect is rejected in 25 lists and no liars in 24, and both are still assumed by
    the estimators used.
  - F1 still proposes prevalence with the design effect and liars relaxed together. Its first cells are a
    monotone design effect with ceiling/floor liars, or with bounded liars. Li 2019, which holds the bounded-liars
    result, is still unread.
- Review fixes made by hand:
  - Question relaxation tags on Ahlquist, Krumpal et al. and le-W2300531665 Q1; Corstange's data status.
  - Unsupported relaxations removed:
    - a Glynn truncation application (le-W2913316735 R3);
    - simulations (le-W4395674487 R4, le-W2773298992 R9);
    - a Bayesian-prior paper's sampling claim (le-W7124448000 R1);
    - a control-independence claim (le-W4363676797 R2);
    - conditional randomization in Imai 2011 R2;
    - a stated hypothesis (le-W4417478273 R5).
  - le-W4417478273 R3 retagged from the design effect to response error.
  - LA.auxiliary_known added to le-W2886805920 R1.
  - Misprints confirmed against the text: Study B arm means in le-W2294293221 Table 2, and Table 4's 0.0 vs 1.8 in
    le-W2913316735.
- Unmerged profile proposals from readers:
  - From the core papers: a carryover design-effect test for double lists, top-biased error as its own term, control
    count independent of the trait, Aronow et al.'s Placebo Test II, an ML/NLS (Hausman-type) misspecification test,
    an overidentification test for auxiliary moments, a probit sensitive-item model, and an endorsement-experiment
    assumption.
  - From the methods papers:
    - Poisson item count terms: design, Poisson control model and EM estimator.
    - Single-sample designs (count plus distance, OR items) and their moment estimator.
    - Control-model and auxiliary terms: a multinomial control model, and known control-item means.
    - Validation and design assumptions: more-is-better as a validation assumption, no trend across waves for
      longitudinal lists, and error independent of truth.
    - An order-effect check.
    - Estimands: a false-positive rate, and a willingness-to-pay share.
    - A Glynn piecewise truncation estimator.
- Gap pass LE1 (2026-12-13, `cards_le1.py`): 2 cards, both tier A. All 229 leads are covered by a card or a
  recorded rejection.
  - LE-C1 (value 10, reach 40): a design-effect breakdown value and the 95% coverage formula for the Blair,
    Coppock and Moor meta-analysis. It can be checked on their public replication data (ISPS D157).
  - LE-C2 (value 7): the sharp prevalence set under ceiling and floor liars plus top-biased error. It is
    [(DiM - m)/(1 - m), U_BI] with m = min(p_bar, P(Y=J|T=0), P(Y=J+1|T=1)). A linear program confirms the set.
  - Rejections:
    - Design effect + liars: parked as the holdout.
    - Design effect + response error: parked next to it.
    - Pairs with sampling or conditional randomization: textbook compositions.
    - No liars rejected but assumed: solved by Li 2019 and Blair and Imai 2012 R8.
    - All 161 F2 transfers: co-occurrence artifacts.
    - All F5 checkable claims: reproductions of the papers' own methods, not new results.
