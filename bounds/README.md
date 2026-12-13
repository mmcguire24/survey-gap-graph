# List-experiment bounds engine

`listlp.py` computes sharp bounds on the prevalence of a sensitive trait in a list experiment, for any set of
assumptions that can be written as linear restrictions on latent response types. Each respondent has a type
(control count in control, control count in treatment, holds the trait, misreports the sensitive item); the observed
count distributions fix linear equalities on the type shares; the bounds are the minimum and maximum prevalence over
the feasible shares, and an empty feasible set means the data refute the assumptions.

```bash
pip install -r bounds/requirements.txt
python -m unittest discover -s bounds/tests -v   # 12 tests, a few seconds
python bounds/validate.py [--slow]               # every column of the joint-bound replication summary
python bounds/findings.py                        # two results the replication did not compute
python bounds/check_statements.py [paths]        # re-run statements that carry a "check" block
```

```python
import listlp as L
d = L.ListData(J=4, n0=[102, 210, 272, 78, 14], n1=[60, 154, 184, 168, 44, 33], affirmative=False)  # Mississippi
L.min_design_effect(d)                                                        # 0.0306
L.bounds(d, [L.NoFalseConfessions(), L.DesignEffectTV(0.05), L.LiarCap(0.1)])  # [0.3939, 0.6871]
L.bounds(d, L.blair_imai())                                                   # refuted
```

## Assumptions

| Class | Restriction | vocab.json |
|---|---|---|
| `NoDesignEffect` | control answers do not move when the sensitive item is added | `A.no_design_effect` |
| `DesignEffectTV(eps)` | at most a share eps of respondents' control answers move | relaxes `A.no_design_effect` |
| `DesignEffectMean(eta)` | the mean control count moves by at most eta | relaxes `A.no_design_effect` |
| `DesignEffectSign("down"/"up")` | control answers move in one direction only | |
| `NoLiars` | holders count the sensitive item | `A.no_liars` |
| `LiarCap(delta, "global"/"stratum")` | at most delta of holders leave it out, overall or in every control-count stratum | relaxes `A.no_liars` |
| `LiarsOnlyAt(strata)` | liars only at the given control counts (Blair and Imai 2012 ceiling `[J]`, floor `[0]`) | relaxes `A.no_liars` |
| `NoFalseConfessions` | non-holders do not count it | `A.no_overreport` |
| `FalseConfessionCap(gamma, scope)` | at most gamma of non-holders count it | relaxes `A.no_overreport` |
| `PrevalenceAtMost(c)` / `PrevalenceAtLeast(c)` | used for breakdown questions | |

Other entry points: `type_ranges` (sharp range of every type share; collapses to Blair and Imai's identified
shares under `blair_imai()`), `min_share` / `min_design_effect` (smallest violation that makes the data fit),
`breakdown` / `breakdown_design_effect` (largest parameter at which "prevalence > c" survives), `li2019` and
`li_monotone_upper` (Li 2019's monotone-liar bounds), `lattice` (bounds for every subset of a menu of assumptions),
`from_spec` (assumptions from JSON).

## Validation (2026-12-13)

`validate.py` recomputes, with the generic LP only, the columns of the M15 joint-bound replication summary
(`data/m15_summary.csv`, from closed forms and Li's R code ported to Python) for 32 lists (`data/lists.json`):
difference in means, eps_min, the sharp lower bound at eps_min and eps 0.025 to 0.2, the upper bound at eps 0.05 for
liar caps 0 to 0.4, design-effect breakdown points, one-signed design effects, false-confession breakdown,
Li's bounds and lambda, and (with `--slow`) Li's assumption with a design effect. All agree to the CSV's 4 places.
Li's columns are compared on the 17 lists where his no-design-effect model fits: on the other 15 his formulas clip
negative cells and still print numbers, while the engine reports the model as refuted. The tests also check the
Blair and Imai (2012) identified type shares on every consistent list and the closed form for a mean-shift design
effect (Proposition 5 of the joint-bound work).

Types grow as (J+1)^2 x 4, so J up to about 10 solves in milliseconds. The engine gives population (plug-in)
bounds only; it does no inference.
