# Refuter r2, round 5 (ideas c2-1, c2-2, c3-1, c3-2)

## Setup
- Resumed: known-answer tests had already passed (work/r2/results/20261214T075750114801Z-388f05fc):
  Blair-Imai type_ranges = shares (31 datasets), RIS16/RIS16_yes coding, Li 2019 by hand (validate.py absent).
- scipy 1.18.1 is installed; all c3 LPs and chi-square tails re-run with real scipy (no shim). c2 used no scipy.
- Copies of scripts in work/c2, work/c3 are byte-identical to the agents' own. Symlinks fail on this mount, so
  seed/data was copied into work/seed/data for c3's relative paths. c3 scripts import a sibling `common`, so
  they were run under `python3 -I` via runpy with their own folder put on sys.path.
- All re-runs used the agents' seeds; every c2 and c3 number in the headlines reproduced exactly.

## Runs (work/<...>/results)
- c2: 20261214T122323640166Z-595d33de (sim), ...640139Z-e1d74549 (design), ...482165Z-2524c7c5 (real)
- c3: ...122627719790Z-6241cc7a (validate), ...629846177Z-d9e98b13 (c3-1 LP), ...644789309Z-3e9eb4fc (c3-1 sim),
  ...635485968Z-a9a99026 (c3-2 ident), ...645101405Z-29aafd57 (c3-2 sim), ...643838011Z-a73b50a7 (c3-2 real)
- r2 independent code: work/r2/indep_checks.py -> work/r2/results/20261214T122752809192Z-2a37085e

## Verdict-flipping number (re-run work/r2/indep_checks.py; key c22_accg)
c2-2 headline 4 says gamma is Holm-significant in 3 of 6 ACCG neutral list-waves, pooled over block order, and that
W (direct answer) is pre-treatment. Among list-first respondents the list treatment moves the direct answer
(main list 5: 0.56 vs 0.43, balance_z = 3.03; replication list 5 z = 2.08; main list 1 z = -1.94), so pooled W is
post-treatment. On direct-first respondents only 1 of 6 survives Holm (main list 2: -0.40, Holm p 0.016).
-> headline refuted as stated.

## Holdout
- c2-1: reading A only (DE allowed; no liars, no false confessions on every added item). Support checks have
  reading A as null. DGM4 (false confessions) has no DE. Compliant.
- c2-2: AMJ read once under reading A (support check) and once under reading B (no DE held), each in its own
  model and headline; nothing combines them. ACCG parts are reading A + truthful direct answers only. Compliant.
  My balance check is about the direct answer's dependence on list treatment, not a DE-or-liar model.
- c3-1: NoLiars and NoFalseConfessions held; record error is about control items only. Compliant.
- c3-2: NoDesignEffect held; liars / false confessions only. Compliant.
- I did not compute or discuss any model with both relaxed. I stopped short of asking what share of c2-2's
  gamma could be direct-answer error, because that needs a model with both a DE and misreporting.

## Other findings
- c2-1: exact population means (own quadrature) confirm the ratio is exact under GT and the additive bias is
  pi*gamma. Comparator for the CT test ("no existing test") is wrong: Kiewiet de Jonge and Nickerson 2014 test
  a certain item against 1. Headline 5 repeats LE.des5.placebo_silent_failure.
- c2-2: AMJ headlines repeat LE.val2.amj14_false_confessions, Ahlquist 2018 Sec. 3 and Blair-Chou-Imai 2019.
- c3-1: with exact records and no DE, Y - r = z for every treated respondent (c3's own E statistic is identically
  0), so the design reveals each sensitive answer to the analyst; its gains hold only if respondents do not know
  the records exist, which is also when NoLiars is plausible. D's power is 0.68-0.78 for two of the four move
  patterns, not 0.80-0.91, and it has no power against mean-zero moves. "Exactly the moves that bias the DiM" is
  wrong: every move biases the DiM.
- Mississippi: the counts in lists.json (n 676/643, means 1.544/2.126) give a NO share of 41.8%; the record's 43.8%
  is the paper's Table 1 (means 1.544/2.106, n 686/666). Both are right for their own sample; the counts are not
  the Table 1 sample (the gap is in the treated arm). Not used in any verdict-flipping way.
- c3-2: the AMJ uniform rejection does not rest on the delta method: even at the 99.9% upper bounds of rate and
  p4 the expected count at 5 is <= 12 vs 37 observed. Its overall admitter rate reproduces ACCG Placebo Test I
  (1.054).
