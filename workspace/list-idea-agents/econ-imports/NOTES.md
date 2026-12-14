# econ-imports: imports from econometrics and partial identification (2026-12-13)

Four ideas, each an LP extension of `engine/listlp.py` (engine untouched). Results are plug-in (population) bounds
on the observed shares unless a bootstrap is named. Everything here: `scripts/`, `results/`, `ideas.json`.

| id | idea | tag | key number | prior work | verdict |
|---|---|---|---|---|---|
| EI1 | Control count as a monotone instrumental variable (Manski-Pepper MIV) for the trait | import | BI + MIV-down rejected at 5% on 17/31 lists where BI alone is not (BI alone: 4); MIV-up rejected on 2. With a 10% liar cap, MIV-down still needs a design effect (lower 95% > 0) on 16 lists vs 3 without MIV. MIV-up narrows the joint bound (delta 0.1) by 8% on average, up to 42% | not found | survives |
| EI2 | Covariate-sharp bounds: cell LPs coupled by population budgets; covariate-sharpened eps_min | import | Real data (4 lists with microdata): 3-15% narrower, but the same as a covariates-irrelevant noise baseline except KCG97_2 (11.6% vs 2.3%); refutation p rises. Simulation: pooled data hide half the detectable design effect (0.024 vs 0.049) | partly done (standard in PI, not in list bounds) | weak |
| EI3 | Non-differential ceiling lying across covariate cells (HASM / Kreider-Pepper) | import | KCG97_1 upper bound 0.499 -> 0.300 (noise baseline: mean drop 0.083, 5% tail 0.151); KCG97_2 0.741 -> 0.612 (noise 0.019 / 0.068); no gain on mexico, mis | partly done (parametric in Blair-Imai 2012 ML) | survives |
| EI4 | Validation-calibrated sensitivity parameters (Mississippi truth) and transport | import | eps*(delta=0) = 0.059 (95% 0.029-0.086), 0.042 at delta 0.1; transported, "pi > 0.1" fails on 6/30 lists | partly done (Chou-Imai-Rosenfeld use truth in estimation) | weak |

## Data note
The CRAN `list` package (9.2.6) ships the microdata behind four lists: `race` = KCG97_1, `affirm` = KCG97_2 (south,
male, college, age), `mexico` = CRAN_mexico (many covariates and a direct question), `mis` = CRAN_mis. Downloaded
the source tarball from CRAN into `dl_cran/` (data only; nothing installed or run from it). Cell counts reproduce
`lists.json` exactly. These are the only covariate data used.

## EI1 details (the main finding)
Coordinates are the engine's analysis coordinates (lists whose sensitive answer is NO are mirrored), so "up" means
holders of the sensitive answer give more same-direction answers to the control items. MIV-down rejections include
affirmative and mirrored lists (MPY14_1, MPY14_2, LPS16_1), i.e. the association runs with the answer direction in
both codings, which is what an acquiescence / same-direction response pattern would produce. Coppock17 rejects both
directions (non-monotone). Test: statistic = eps_min under BI + MIV; null DGP = min-design-effect fit with the moved
types put back (BI + MIV holds exactly); parametric bootstrap B = 100 (`python3 -I scripts/idea1_miv.py 100`, ~45 s).
Caveats: joint test; control-arm pairs (KCG97, MPY14, AALL) are not independent; no multiplicity correction (17
rejections against about 1.5 expected under the null at 5%).
Implication for design: Glynn's advice about control-item correlation and every model that treats the control count
as unrelated to the trait should be checked against this; for analysis, MIV-up is the data-supported tightening.

## EI2 / EI3 details
Block LP in `scripts/common.py` (`CellLP`). EI2 shows the general machinery and that plug-in cell bounds are biased
narrow (needs Chernozhukov-Lee-Rosen intersection inference before use). EI3 is where covariates pay: under a common
ceiling-liar rate the smallest cell cap binds. KCG97_1's pooled r_max 0.85 becomes 0.675. Runtime ~4.5 min
(`scripts/idea3_nondiff.py`; `... sim` for the simulation only).

## EI4 details
YES framing of Mississippi needs eps* = 0.059 whatever the liar cap (an over-report cannot be fixed by liars); NO
framing needs 0.059 with no liars, falling to eps_min 0.031 once 20% liars are allowed.

## Considered and dropped
- Breakdown frontiers (Masten-Poirier) in (eps, delta) / (eps, gamma): the M15 summary already has 1-D
  breakdowns, their lower 95% and false-confession breakdowns; a 2-D frontier would be a fill.
- Imbens-Manski / Stoye CIs and moment-inequality tests: M15 already has CLR inference for eps_min; EI1 and EI2 use
  parametric bootstraps instead. A proper Stoye CI for the joint bound remains open but is not a new idea.
- Log-concavity / MLR shape restrictions on the control count by trait: not linear (bilinear ratios); MIV is the
  linear version.
- Kreider-Pepper misclassification with total error cap: already the liar cap plus false-confession cap of the
  joint bound.

## Prior-work searches (OpenAlex daily budget ran out after two calls; the rest by web search)
OpenAlex semantic: validation/aggregate truth with list experiments; nonparametric sharp bounds list experiment
misreporting covariates. Web: list experiment MIV / partial identification; control-item correlation and
acquiescence; Glynn 2013 design advice; nondifferential misreporting with ceiling liars and covariates; conditional
design-effect tests; Chou-Imai-Rosenfeld auxiliary information. Closest papers per idea are in ideas.json. Novelty
claims are "not found in these searches", not "new".

## Worth remembering (for the main session)
- The CRAN `list` package tarball has microdata (with covariates) for KCG97_1, KCG97_2, CRAN_mexico, CRAN_mis
  (`dl_cran/list/data`); mexico includes a direct question for the same respondents.
