# Round 2: validation lists as the testbed for F4 (no design effect / no liars)

Folder: round2/validation. Scripts: vset.py (data), analyze.py, check_testability.py, partition_lp.py, amj_and_calib.py,
default_width.py, frontier_width.py, reclassify.py. Results: results_validation.json, results_default_width.json,
results_frontier_width.json, reclassification.json, ideas.json. The engine was imported, never edited. Plug-in
(population) bounds; bootstrap B=200 only for the per-list pure-story minima.

## Validation set (vset.py)
Lists with counts and a truth:
- RIS16 Mississippi personhood (engine; truth 0.653 NO share in the sampled counties).
- AMJ14_1, AMJ14_2 voter impersonation 2012/2013 (engine; truth taken as <= 0.001, an outside judgment).
- KV17_NZ, KV17_LON nonvoting (Kuhn and Vivyan 2022, Political Analysis supplement Table C.4 counts, read on the
  publisher site). Item = voted, so trait = nonvoting (affirmative False). Sample truth not printed: derived from the
  paper's stated gaps (list over sample truth by 4.1 / 1.1 points) and checked with the direct-question FN/FP rates
  (0.051 / 0.152). Intervals used: NZ [0.050, 0.062], London [0.150, 0.182]. Population truth = list + 10.2 / 10.7.
- WL14 fare dodging, driving without licence, drunk driving (Wolter and Laier 2014 Table 8; convicted sample; court
  records give lower bounds only; the short-list arm answered direct questions first).
Means-only (no counts reachable): Austria 2008 turnout, 2013 turnout, 2013 FPOe (official population truth); Swiss
zero-prevalence donated organ (9.6%); Spain paying for sex and Rajasthan abortion (direct question as a lower bound).
Not obtained: Kuhn-Vivyan microdata (Dataverse and doi.org blocked by the session's network), Rajasthan count tables,
Liberia (no truth), alien-abduction AMJ list counts.

## Main numbers
| list | truth | list | what the truth demands |
|---|---|---|---|
| RIS16 | 0.653 | 0.418 | data alone eps 0.031; with truth eps 0.059 at delta 0 (boot 0.034-0.092), 0.031 at delta >= 0.2; liars alone infeasible; deflation only |
| KV NZ, sample truth | 0.05-0.062 | 0.100 | over-report: liars excluded; eps 0.013 (up) or FC 0.040 |
| KV NZ, population truth | 0.202 | 0.100 | under-report: liars 50.5% of nonvoters, or eps 0.033 |
| KV London, sample | 0.15-0.18 | 0.192 | eps 0.003, boot q05 0: not a significant prevalence failure |
| KV London, population | 0.299 | 0.192 | liars 35.7% or eps 0.027 |
| AMJ14_1 / _2 | ~0 | -0.041 / -0.012 | false confessions >= 0.024 / 0.026 (the J+1 cell) AND eps 0.050 / 0.020; no DE-only or liar story |
| WL14 x3 | lower bounds | 0.49-0.80 | truth not binding; data alone need eps 0.010-0.039 |
| AUT08 turnout (means) | 0.212 nonvoting | 0.146 | gap z = -0.74: not a rejection |
| AUT13 FPOe (means) | 0.205 | 0.072 | liars 65% of FPOe voters, or mean DE 0.133 |
| CH organ (means) | 0 | 0.096 | liars excluded; FC 0.096 or upward DE |
| RAJ17, ES22 (means) | DQ lower bound | ~0 | liars alone need >=100% of holders |

Checks: no-liars is untestable from counts (0 disagreements in 32 lists + 2000 random tables). Across the 32 engine
lists eps_min (data alone) has median 0, 90th percentile 0.024, max 0.050; truth demands go to 0.059 (Mississippi).
Bounds at the Mississippi frontier: median width 0.26-0.30 over 32 lists (0.28-0.32 with gamma 0.03); box (0.06, 0.3) 0.51.

## Ideas (ideas.json)
- VAL1 extend, survives (small): BI test = test of no design effect alone; no liars untestable without outside info.
- VAL2 extend, survives: direction and truth-type rules + per-list frontier; sign flip population vs sample truth.
- VAL3 import, weak: validation-calibrated default region (benchmarking); too few two-sided truths.
- VAL4 extend, survives as design/reporting rule: z-split tables separate liars from FC, not DE from misreporting
  (only via floor/ceiling cells or a DE-independent-of-trait assumption). Simulated only.
- VAL5 fill, survives as graph fix: F4 recount (no liars: 0 of 11 singled out; no DE: 6 of 13 rejected by data alone).

## Prior-work checks (short)
Web: Blair-Imai slides (joint null framing), Li 2019 abstract, Kuhn-Vivyan 2022 + supplement, Wolter-Laier 2014,
Li and Van den Noortgate 2022 meta-analysis (ICT vs DQ only), Hatz and Randahl 2024 preprint (non-uniform polarity,
simulations). OpenAlex semantic search: Moshagen et al. 2013 experimental validation method; Hoglinger-Diekmann 2017.
Nothing found that maps validation gaps to violation frontiers; "not found in a short search".

## Memory-worthy (for the main session)
- Kuhn-Vivyan 2022 supplement Table C.4 prints full count tables for NZ and London (source: publisher supplement PDF).
- Dataverse and doi.org are blocked from this session's network.
