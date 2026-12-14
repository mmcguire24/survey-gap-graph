# What was left out of `workspace/` and why

`workspace/` is a copy of the project's shared folder (`/mnt/project-files/`) taken on 2026-12-14. These files
and folders exist there but were not copied into the repo.

## Held-out material (blind test)

Every file below was flagged by `fields/list_experiments/pipeline/holdout_guard.py` (run with `--files` and the
value sentinels kept outside the repo). `combo` means the file uses a design-effect relaxation and a liar
relaxation together; `value` means a number in it equals a held-out value (to 4 decimals). Some value hits may
be coincidences, but the rule is to leave out anything the guard flags. They stay in the project folder.

| File (under `workspace/`) | Guard hit |
|---|---|
| `claims-from-list-ideas/reports/core-REPORT.md` | value |
| `list-idea-agents/designs/NOTES.md` | combo |
| `list-idea-agents/designs/d1_mirror.py` | combo |
| `list-idea-agents/designs/d1_results.json` | value |
| `list-idea-agents/designs/d2_correlated.py` | combo |
| `list-idea-agents/designs/d2_double_list.py` | combo |
| `list-idea-agents/designs/d3_control_design.py` | combo |
| `list-idea-agents/designs/d4_benchmark.py` | combo |
| `list-idea-agents/diagnostics/d4_prereg.py` | combo |
| `list-idea-agents/diagnostics/d4_results.json` | value |
| `list-idea-agents/econ-imports/results/idea1_miv.json` | value |
| `list-idea-agents/econ-imports/scripts/idea1_miv.py` | combo |
| `list-idea-agents/econ-imports/scripts/idea2_cells.py` | combo |
| `list-idea-agents/econ-imports/scripts/idea4_validation.py` | combo |
| `list-idea-agents/engine/README.md` | combo, value |
| `list-idea-agents/engine/check_statements.py` | combo, value |
| `list-idea-agents/engine/data/m15_summary.csv` | value |
| `list-idea-agents/engine/examples/mississippi_eps_min.json` | combo, value |
| `list-idea-agents/engine/findings.py` | combo |
| `list-idea-agents/engine/listlp.py` | combo |
| `list-idea-agents/engine/tests/test_listlp.py` | combo, value |
| `list-idea-agents/engine/validate.py` | combo |
| `list-idea-agents/estimands/ideas.json` | value |
| `list-idea-agents/estimands/make_ideas.py` | value |
| `list-idea-agents/privacy/floorseek.py` | combo |
| `list-idea-agents/refute-EI1/results/interior.json` | value |
| `list-idea-agents/round2/expand/x1_nested_sim.py` | combo |
| `list-idea-agents/round2/expand/x1_results.json` | value |
| `list-idea-agents/round2/expand/x1b_binding.py` | combo |
| `list-idea-agents/round2/f1-pairs/e4_cluster.py` | combo |
| `list-idea-agents/round2/f1-pairs/test_xlp.py` | combo |
| `list-idea-agents/round2/f2-transfer/results/a_subgroups_output.txt` | value |
| `list-idea-agents/round2/f2-transfer/scripts/c_outer_treatment.py` | combo |
| `list-idea-agents/round2/f2-transfer/scripts/d_double_list.py` | combo |
| `list-idea-agents/round2/seed/graph_lists.json` | value |
| `list-idea-agents/round2/seed/records/le-W2155630254.json` | value |
| `list-idea-agents/round2/validation/default_width.py` | combo |
| `list-idea-agents/round2/validation/frontier_width.py` | combo |
| `list-idea-agents/round3/a3/ideas.json` | value |
| `list-idea-agents/round3/a4/ideas.json` | value |
| `list-idea-agents/round3/refute/r1/work/sandbox/bounds/listlp.py` | combo |
| `list-idea-agents/round3/refute/r4/NOTES.md` | value |
| `list-idea-agents/round3/refute/r4/verdicts.json` | value |
| `list-idea-agents/round3/refute/r4/work/results/20261213T191509699058Z-65dce139/placebo.json` | value |
| `list-idea-agents/round3/refute/r4/work/write_verdicts.py` | value |
| `list-idea-agents/round3/sandbox/bounds/listlp.py` | combo |
| `list-idea-agents/round4/ROUND4.md` | value |
| `list-idea-agents/round4/b2/results/20261213T201330719630Z-85e25f18/sim_ri.json` | value |
| `list-idea-agents/round4/b2/results/20261213T202352080620Z-565031a0/sim_ri.json` | value |
| `list-idea-agents/round4/rerun/A/work/c1_c2_log.txt` | value |
| `list-idea-agents/round4/rerun/A/work/results/20261214T073047017025Z-1a8cf18c/c1_c2.json` | value |
| `list-idea-agents/round4/rerun/work/results/20261214T023119917113Z-7d0a522c/c1_c2.json` | value |
| `list-idea-agents/round4/sandbox/bounds/listlp.py` | combo |
| `list-idea-agents/round5/refute/r1/work/sandbox/bounds/listlp.py` | combo |
| `list-idea-agents/round5/refute/r2/work/sandbox/bounds/listlp.py` | combo |
| `list-idea-agents/round5/refute/r3/work/sandbox/bounds/listlp.py` | combo |
| `list-idea-agents/round5/refute/r4/work/c5/sim_adm.log` | value |
| `list-idea-agents/round5/refute/r4/work/sandbox/bounds/listlp.py` | combo |
| `list-idea-agents/round5/sandbox/bounds/listlp.py` | combo |
| `method-improvements/README.md` | combo |
| `method-improvements/ai-research/NOTES.md` | value |
| `method-improvements/own-misses/NOTES.md` | combo, value |
| `paper-2x2/inference/coverage_results.json` | value |

Also left out for the same reason:

- `list-idea-agents/round2/seed/known_extra.md`: logged exposure X3 (it gave round 2 agents the held-out result).
  The guard does not flag it, but `fields/list_experiments/pipeline/exposure_log.json` lists it as an exposure.
- `list-idea-agents/round3/a3/` (whole folder) and `list-idea-agents/round3/EXPOSURE_X5.md`: logged exposure X5,
  where agent a3 re-derived a held-out value. The cleaned copy the refuters used, `round3/refute/a3_view/`, is
  included.
- `method-improvements/holdout-sentinels/` (the held-out values themselves).
- `claims-from-list-ideas/holdout/` (the held-out statements, five files).
- `claims-from-list-ideas/list-claims.bundle` and `patches/0002-...`: an earlier version of commit 0e50372 on
  `claude/list-claims` that still held the holdout check scripts (`checks/claims/r1b/ei_holdout_checks.py` and
  `ei_holdout_checks.out`). The pushed commit is the same work with those removed.

## Already on GitHub

- `list-bounds-engine/` (bundle and patch): the same commit as branch `claude/list-bounds-engine` (b894bd5).
- `claims-from-list-ideas/patches/0001-...`: the engine commit, on `claude/list-claims` as ea5425b.

## Third-party packages (get them from the source)

| Not copied | What it is | Where to get it |
|---|---|---|
| `list-idea-agents/econ-imports/dl_cran/` | CRAN package `list` 9.2.6 tarball and its data (`affirm`, `mexico`, `mis`, `multi`, `race`) | `https://cran.r-project.org/package=list` (GPL >= 2); unpack into that folder |
| `list-idea-agents/real-2x2/data/cran_list/` | `combinedListExps.rdata`, `DESCRIPTION`, `man/combinedListExps.Rd` from the same `list` 9.2.6 tarball | same; copy `list/data/combinedListExps.rdata` there |
| `list-idea-agents/round2/f2-transfer/dl/bayeslist/` | GitHub/CRAN package `bayeslist` 0.0.1.6 tarball with `london.rda`, `srilanka.RData` | `https://cran.r-project.org/package=bayeslist` (MIT) |

Included because their licence allows it: Harvard Dataverse doi:10.7910/DVN/29984 (Aronow, Coppock, Crawford
and Green 2015 replication files) and doi:10.7910/DVN/ELHTWJ (Ahlquist 2017, `AMJ_wave_2.sav`), both CC0 1.0
(checked on the Dataverse API, 2026-12-14). `round2/expand/downloads/bcm2020/bcm_appendixG.csv` is a transcription
of a published appendix table and is already on the pushed branches.

## Not copied for other reasons

- `.task-notes/`: session working notes (unchecked claims, not project material).
- `.archived-files/`: one file the user archived (`round4/novelty/pwA/make.py`).
- `__pycache__/` and `*.pyc` everywhere.
- `list-idea-agents/round6/`: round 6 was still running when this copy was taken.
