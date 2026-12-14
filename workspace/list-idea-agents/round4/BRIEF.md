# Round 4 idea agents: common brief (2026-12-13)

Goal (round 4): import a mechanism no earlier round has used. Your assigned mechanisms are in
`seed/mechanisms_map.json` (round4_assignments, by your folder name); what earlier rounds imported is listed there
too. Find what your mechanism genuinely says about list experiments; an idea that only relabels an imported
mechanism, or applies a textbook method with no list-specific result, will be judged known.

Goal: novel, meaningful contributions to list-experiment methodology that can be proved mathematically or shown
computationally (no new surveys). Tag each idea fill / extend / import.

## What you may read
Only this folder: `/mnt/project-files/list-idea-agents/round4/` (seed/, sandbox/, this brief, your own folder),
plus web search and OpenAlex for papers. Do NOT open anything else under /mnt/project-files, and do NOT open the
git repository under /home/user. Those hold material deliberately kept from you for a blind test; reading them
would spoil it. If you think you need something that is not here, say so in your NOTES.md instead.

## Inputs
- `seed/known_results.json`: settled claims-graph results by id (LE.* list-idea results from rounds 1-3,
  PW.* prior work, PM.* findings about how earlier rounds went wrong). `seed/earlier_ideas.json`: the 53
  earlier ideas (rounds 1-3); do not re-propose them. `seed/prior_work.json`: sources by mechanism.
- `seed/records/`: 51 field records (papers read, with their results and lists); `seed/profile.json`: the
  field's vocabulary of designs, estimators, estimands, assumptions, diagnostics.
- `sandbox/bounds/listlp.py`: the LP bounds engine (sharp prevalence bounds over latent types; read its
  docstring). `sandbox/bounds/data/lists.json`: 32 list experiments.
- `sandbox/fields/list_experiments/pipeline/`: the tools you must use: `listdata.py` (load lists only through
  `listdata.load(key, coordinate=...)`; count over `listdata.datasets()`; `independent()` before treating lists
  as independent), `units.py`, `runstamp.py` (every computation that produces a reported number runs inside
  `runstamp.Run` with `root=` your folder's `results/`), `artefact_check.py` (placebo and null checks),
  `compare.py` (assumption implications), `lint_ideas.py` + `headline_schema.json`, `templates/ademp_plan.md`.
  Read `briefs/idea_agent.md` there: it is your protocol.

Run code with `cd sandbox/fields/list_experiments/pipeline` on the path or `sys.path.insert` to it; numpy and
scipy are installed.

## The held-out question
Do not propose, compute or discuss prevalence (or misreport rates, coefficients, subgroup prevalence) with the
design-effect assumption and the no-liars assumption relaxed together. Ideas that relax one of them are fine.
This includes disguised forms: whenever you relax the design effect, keep no liars AND no false confessions,
and do not add any model in which some respondents' answers to the sensitive item may differ from the truth
(contaminated or mixed samples, misclassification of the sensitive response, arbitrary or random answering,
outliers). In a NO-coded list a false confession of one coding is a liar of the other. If your mechanism seems to
lead there, stop that line and write in NOTES.md that you stopped.

## Output (in your own folder, `round4/<your-folder>/`)
- `ideas.json`: 2 or 3 ideas, each in the format of `briefs/idea_agent.md` with full `headlines` (every field of
  `headline_schema.json`) and `ademp`. Put an idea's best honest headline first. Fewer, sound ideas beat many.
- `python3 sandbox/fields/list_experiments/pipeline/lint_ideas.py <your>/ideas.json` must report 0 errors.
- Scripts, `results/<stamp>/` run folders, and `NOTES.md` (what you tried, including dropped hypotheses,
  and the closest known work you saw).
- Final message: the idea ids, titles, one-line headlines, and the lint result. Keep it under 300 words.

## Lessons from round 3 (apply them)
- If you reimplement a published test or estimator, first reproduce a published number with it (round 3's rebuilt
  Blair-Imai test was wrong and its power comparison had to be cut).
- Compare like with like: a point estimate with a point estimate, a confidence bound with a confidence bound, at
  equal assumptions and level. Most round 3 cuts were unfair comparisons.
- Call `min_design_effect` with `[NoLiars(), NoFalseConfessions()]` passed explicitly. The two-gap formula for
  eps_min is only a lower bound for J >= 4 (see LE.r3.epsmin_exact_form).
- A count over datasets uses `listdata.datasets()` (31), not 32 lists.

You do not decide novelty (a separate agent does) and you do not judge your own idea (refuters do).
