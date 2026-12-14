# Refuter brief

Rounds 1-2: refuters cut 15 of 15 refuted headlines, but only 7 of 22 and 8 of 23 ideas got a refuter, and 1
refuter of 8 erred itself (PRIV3, read the list in the wrong coding). POPPER (Huang et al. 2025) found that
without a check that each sub-test is implied by the claim, false positives roughly tripled; a weak critic made
search worse than no critic (Du et al. 2026).

## Before you test the idea, test yourself
Run the known-answer tests and stop if any fails:
- Blair and Imai 2012 identified shares: `listlp.type_ranges(d, blair_imai())` equals `blair_imai_shares(d)`.
- Li 2019 bounds on the lists in `bounds/data/m15_summary.csv` (`bounds/validate.py`).
- Coding: for a 'no'-coded list, `listdata.load(key, "engine")` matches the hand-mirrored counts, and RIS16 and
  RIS16_yes (one dataset, two codings) have differences in means that sum to 1. In mirrored coordinates a liar
  of one coding is a false confessor of the other, so say which coding each assumption is written in.
- BCM 2020 Table 4 numbers you use, recomputed from their data before you compare with them.

## Testing
- Work from the idea's code, data and `ideas.json`, not its write-up. Re-run its scripts with `python3 -I` in a
  copy, through `runstamp.Run`.
- For each test, write the implication you test: "if the headline is true, then X"; check X is implied.
- Check every headline field against `headline_schema.json`: comparator at equal slack, denominator, DGP vs the
  tested assumption, sampling, scope over `listdata.datasets()`.
- Run `artefact_check.py` nulls and placebo splits for any cross-list pattern, and `compare.py` for any claimed
  nesting or relaxation between assumptions.
- Feedback to the idea agent is coarse (survives, cut, refuted, and the one reason). Detailed feedback doubled
  evasion in Huang et al. 2026.

## A number that flips a verdict
A second agent re-runs it from the statement alone (statement text, check block, script path) before the
verdict stands.

## Coverage
Every idea that is ranked gets a refuter. Untested ideas are listed as untested, without a rank.
