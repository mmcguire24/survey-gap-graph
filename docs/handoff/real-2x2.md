# Real data for the 2x2 idea (two cross-randomized list experiments)

**What.** Tests of round 3 idea A1-FACT on real data: when two list experiments are asked of the same
respondents with factorial (cross-randomized) assignment, the joint prevalence of the two traits is identified.
Searches for datasets that used such a design, estimates on them, and checks of what other designs can and cannot
identify.

**Where.** `workspace/list-idea-agents/real-2x2/` (copied from the project's shared folder). Main notes:
`NOTES.md` (results, files, how to run, sources). Scripts in `scripts/`, run-stamped results in `results/`.

**Data.**

| Data | Source | In the repo |
|---|---|---|
| Aronow, Coppock, Crawford and Green 2015, main wave (1,014) and replication wave (1,012) | Harvard Dataverse doi:10.7910/DVN/29984 (CC0) | yes, `data/dv29984/` |
| Ahlquist, Mayer and Jackman 2013 wave (3,000) | Harvard Dataverse doi:10.7910/DVN/ELHTWJ (CC0), Ahlquist 2017 archive | yes, `data/dvELHTWJ/AMJ_wave_2.sav` |
| `combinedListExps` (main wave) | CRAN package `list` 9.2.6 (GPL >= 2) | no: unpack the CRAN tarball into `data/cran_list/` |

**State (2026-12-13).**

- Main wave: joint prevalence 0.053 (SE 0.023), association 0.033 (95% CI -0.004 to 0.071) vs 0.032 from direct
  questions. Replication wave: association 0.039. Pooled: 0.030, bootstrap CI 0.002 to 0.064 (borderline).
- Only the factorial design pins the sign of the association on fitted populations (10 of 10 pairs per wave).
- Ahlquist, Mayer and Jackman: one draw sets all four lists' arms, so no 2x2; its impossible-event placebo list
  shows a positive association lower bound where the truth is 0, so respondent error can mimic association.
  Recommendation: field a placebo list with any 2x2 design.
- Karlan and Zinman 2012 fielded the 2x2 design (journal version read in full; 149 citing papers screened) but
  never estimated joint prevalence; no joint estimate was found anywhere.
- **Superseded in part by the paper:** a null simulation later showed the association estimator is biased upward
  (about 0.025 under no association at these n). The paper's bias-corrected test cannot rule out no association.
  Read `paper-2x2.md` before quoting the numbers above.

**Run.** See `NOTES.md` (Files). Scripts import round 3 `a1/factorial_id.py` and the round 3 sandbox engine, and
use `/mnt/project-files/...` paths (see `workspace/README.md`).

**Open.** Karlan-Zinman microdata not obtained; the per-pair checks use the no-liars, no-own-list-design-effect
model only (the held-out joint relaxation is not used).

**Relations.** Comes from round 3 (`idea-agents.md`, `LE.r3.*` factorial statement); feeds the 2x2 paper.
