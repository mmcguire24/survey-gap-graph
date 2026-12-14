# Round 5 idea agents: common brief (2026-12-13)

Goal (round 5): three questions about the assumptions list experiments rest on (no design effect, no liars, no
false confessions, independence and no spillover across lists, the assumptions used to combine list and direct
answers, item-count models):
1. How can each assumption be checked, with tests or diagnostics that have proper statistical inference?
2. Which designs make an assumption unnecessary, or verify it directly instead of assuming it?
3. Out of the box: ideas inspired by list experiments but outside their usual bounds.
Your assigned angle is in `seed/mechanisms_map.json` (round5_angles, by your folder name). Stay on it, but follow
it wherever it leads inside the three questions.

Goal for every idea: a novel, meaningful contribution to list-experiment methodology (or, for question 3, to a
neighbouring measurement problem) that can be proved mathematically or shown computationally. No new surveys.
Tag each idea fill / extend / import. An idea that only relabels an imported mechanism, or applies a textbook
method with no list-specific result, will be judged known.

## What you may read
Only this folder: `/mnt/project-files/list-idea-agents/round5/` (seed/, sandbox/, this brief, your own folder),
plus web search and OpenAlex for papers. Do NOT open anything else under /mnt/project-files, and do NOT open the
git repository under /home/user. Those hold material deliberately kept from you for a blind test; reading them
would spoil it. If you think you need something that is not here, say so in your NOTES.md instead. Do not read
other agents' folders in round5/ either.

## Inputs
- `seed/known_results.json`: settled claims-graph results by id (LE.* list-idea results from rounds 1-3, PW.*
  prior work, PM.* findings about how earlier rounds went wrong). `seed/earlier_ideas.json`: the 62 earlier ideas
  (rounds 1-4); do not re-propose them. `seed/prior_work.json`: sources by mechanism.
- `seed/records/`: 51 field records (papers read, with their results and lists); `seed/profile.json`: the
  field's vocabulary of designs, estimators, estimands, assumptions, diagnostics.
- `seed/data/` (read `DATA.md`): respondent-level files for two real multi-list studies. Aronow, Coppock,
  Crawford and Green 2015 (five lists with independent draws, the same items asked directly, randomized order of
  the list and direct blocks, a main and a replication wave) and Ahlquist, Mayer and Jackman 2013 (four lists set
  by one draw, one of them an impossible-event placebo; randomized block order; randomized item position).
  These are data, not results: earlier rounds' readings of them are deliberately not given.
- `sandbox/bounds/listlp.py`: the LP bounds engine (sharp prevalence bounds over latent types; read its
  docstring). `sandbox/bounds/data/lists.json`: 32 list experiments (aggregate counts).
- `sandbox/fields/list_experiments/pipeline/`: the tools you must use: `listdata.py` (load lists only through
  `listdata.load(key, coordinate=...)`; count over `listdata.datasets()`; `independent()` before treating lists
  as independent), `units.py`, `runstamp.py` (every computation that produces a reported number runs inside
  `runstamp.Run` with `root=` your folder's `results/`), `artefact_check.py` (placebo and null checks),
  `compare.py` (assumption implications), `lint_ideas.py` + `headline_schema.json`, `templates/ademp_plan.md`.
  Read `briefs/idea_agent.md` there: it is your protocol. The respondent files in seed/data/ are not in
  `listdata`; load them with pandas and say so in each headline's scope.

Run code with `cd sandbox/fields/list_experiments/pipeline` on the path or `sys.path.insert` to it; numpy, scipy
and pandas are installed.

## The held-out question
Do not propose, compute or discuss prevalence (or misreport rates, coefficients, subgroup prevalence) with the
design-effect assumption and the no-liars assumption relaxed together. Ideas that relax one of them are fine.
This includes disguised forms: whenever you relax the design effect, keep no liars AND no false confessions,
and do not add any model in which some respondents' answers to the sensitive item may differ from the truth
(contaminated or mixed samples, misclassification of the sensitive response, arbitrary or random answering,
respondent error, outliers). In a NO-coded list a false confession of one coding is a liar of the other.
It also includes tests and diagnostics: do not build a test, a diagnostic or a design whose null or whose
identification allows both a design effect and liars (or respondent error) at once, and do not report what a
check would say about both together. A placebo list or a validation record may be read as evidence about a
design effect (with no liars and no false confessions held) or about misreporting (with no design effect held),
never both in one model. If your angle seems to lead there, stop that line and write in NOTES.md that you
stopped and where.

## Output (in your own folder, `round5/<your-folder>/`)
- `ideas.json`: 2 or 3 ideas, each in the format of `briefs/idea_agent.md` with full `headlines` (every field of
  `headline_schema.json`) and `ademp`. Add a field `restatement`: the idea and its result in neutral words,
  without list-experiment terms or your own judgement of novelty (a prior-work agent searches by it). Put an
  idea's best honest headline first. Fewer, sound ideas beat many.
- `python3 sandbox/fields/list_experiments/pipeline/lint_ideas.py <your>/ideas.json` must report 0 errors.
- Scripts, `results/<stamp>/` run folders, and `NOTES.md` (what you tried, including dropped hypotheses,
  and the closest known work you saw).
- Final message: the idea ids, titles, one-line headlines, and the lint result. Keep it under 300 words.

## Lessons from rounds 3 and 4 (apply them)
- If you reimplement a published test or estimator, first reproduce a published number with it (round 3's rebuilt
  Blair-Imai test was wrong and its power comparison had to be cut).
- Compare like with like: a point estimate with a point estimate, a confidence bound with a confidence bound, at
  equal assumptions and level. Most round 3 cuts were unfair comparisons.
- A test's size must be checked under a null that is true in the data-generating process, and its power under an
  alternative the test is meant to see; say which assumptions the DGP builds in (`dgp_builds_in`).
- On real data, report a test with its multiplicity (how many lists or pairs you tested) and do not call a
  nominal p below 0.05 a finding when a correction removes it.
- Call `min_design_effect` with `[NoLiars(), NoFalseConfessions()]` passed explicitly. The two-gap formula for
  eps_min is only a lower bound for J >= 4 (see LE.r3.epsmin_exact_form).
- A count over datasets uses `listdata.datasets()` (31), not 32 lists.
- Placebo items are an existing design (LE.des5.placebo_known) and can fail silently (LE.des5.placebo_silent_failure);
  two cross-randomized lists identify joint prevalence (LE.r3.factorial_joint_identified). Build on these, do not
  re-derive them.

You do not decide novelty (a separate agent does) and you do not judge your own idea (refuters do).
