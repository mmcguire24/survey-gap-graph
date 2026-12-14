# f2-transfer (round 2): F2 design and estimand transfers (2026-12-13)

Angle: the designs and estimands practitioners use most. The question is what is sharply identified once no design
effect and no liars fail, and whether the design helps or hurts robustness. All bounds are population (plug-in)
LP bounds unless a bootstrap is named. The engine is untouched. `scripts/common.py` holds a multi-block LP (blocks =
cells or arms sharing population rows) and the data loaders. Machine-readable results are in `ideas.json` and `results/*.json`.

## Data
- **London 2017 turnout list (Kuhn and Vivyan 2021).** From the CRAN `bayeslist` package (`dl/bayeslist`), read by a small
  R-serialization parser (`scripts/rdata.py`, numpy only). n = 3189, J = 4, the sensitive answer is NOT voting. It
  includes individually validated turnout (2595 validated), a post-election direct question in both arms, and
  covariates. This is the only public list I know of with individual truth. Worth adding to `engine/data`.
- **CRAN `list` microdata.** Race, affirm (KCG97_1/2) and mexico (with a direct question), read from round 1's
  `econ-imports/dl_cran`.
- **Double-list data could not be fetched.** The public double-list data (Dataverse SUV8DK, CXHUNT) are on
  dataverse.harvard.edu, which this environment's proxy blocks, so the double-list idea runs on simulation only.

## Ideas
| id | tag | verdict | key numbers |
|---|---|---|---|
| F2T-A subgroups / OLS interaction / trait as predictor under a population budget | extend | survives (modest) | cell bound = single-list bound at eps/s (exact, 12/12 checks); sim 12% cell: pooled-calibrated eps gives [0.10, 0.18] for truth 0.30, global [0.01, 0.82]; London cells need 0.004 to 0.077 vs pooled 0.003 (noise-consistent, p 0.38) |
| F2T-B list + direct question joint set (KV open question) | fill | survives, modest gain | London validated eps .02 lam .07: list [0.013, 0.291] -> joint [0.092, 0.290], truth 0.135; Aronow admitter placebo 0.84 (SE 0.13), 0.80 (0.10), 0.67 (0.27) |
| F2T-C outer treatment: minimum robustly signed effect | fill | weak | median MRSE 0.06 / 0.12 / 0.16 / 0.35 at eps .01 / .02 / .02+delta .1 / .05+delta .1 (27 lists); global vs per-arm differ by about 0.01 |
| F2T-D double list, randomized order, carryover | extend | weak | DL sharp set = single list when carryover is free; pooled bias = same-list - carryover/2; DiD = carryover only (0 under same-list) |

## Answers to the brief's questions
- **Is the double list's pooled estimate more robust under a design effect?** Only when the effect carries over into
  the next list (topic deflation): then the bias is halved, 0.267 vs 0.249 for a target of 0.285. Under a same-list
  effect the bias equals one list's. Under pure carryover the double list adds a bias that one list does not have.
- **Does the second list identify the design effect?** It identifies carryover (its DiD equals the carryover shift).
  It does not identify the same-list effect: the DiD is exactly 0 under a same-list effect. With carryover free, the
  sharp set equals one list's.
- **Outer treatment.** The effect is identified only under common misreporting across arms. Otherwise effects
  smaller than about 6 eps cannot be signed (0.12 at eps 0.02).
- **Subgroups.** A population budget turns into eps/s in a cell. The subgroup claims that practitioners make with
  OLS interactions and subgroup ML (KCG97 south) lose their sign at eps 0.05 to 0.08.

## Caveats
- All numbers are plug-in. The London cells are small (n 170 to 700), so the evidence of heterogeneity there is not
  significant.
- In B, the direct-question answer is treated as unaffected by the list arm, and P(y|d, arm) is reweighted to the
  pooled P(d).
- In C, arm 1 is constructed from Blair-Imai shares. In D, J = 3, simulation only.
- In `results/a_subgroups_output.txt`, each "test of equal list bias" line prints just before the header of the
  grouping it belongs to: satisficer p 0.91, age p 0.38, grade p 0.33, gender p 0.45. Take the values from the JSON.
- Not done: item sum (quantitative item). Under a total-variation design effect its bound scales with the range of
  the control sum. Worth a later pass.

## Prior-work searches
- Web searches:
  - subgroup heterogeneous sensitivity bias in list experiments, which found Hatz and Randahl 2024 (simulation only);
  - double-list carryover tests, which found le-W4386833686 (JEPS 2023, read via fetch: tests only, no bounds, no
    bias formula);
  - list plus direct question misreporting, which found Aronow et al. 2015 and Eady 2017 (parametric).
- OpenAlex semantic searches (2) on joint list and direct-question bounds and on differential misreporting across
  arms returned nothing closer.
- Read "not found in a short search", not "new".

## Worth remembering
- The bayeslist CRAN tarball (Lu and Traunmüller) ships the London validated list and a Sri Lanka list with two
  direct items. The parser is `scripts/rdata.py`.
