# Round 6 idea agents: common brief (2026-12-14) - bigger ideas

Rounds 1-5 produced only modest propositions, most of them a known method from another field applied to list
experiments. Round 6 asks for bigger results: something that could headline a paper or change how the field
thinks. That means one of:
- a general characterization (an "if and only if" over a whole class of designs or models, not one family);
- an impossibility result (no design or estimator in a stated class can do X);
- an optimality result over a whole class (the best design or estimator, and how far the usual one falls short);
- a new estimand or design with an identification theorem;
- a connection the field has not made, carried far enough to give a result it could not get before.
Your angle is in `seed/mechanisms_map.json` (round6_angles, by your folder name). Stay on it, but follow it where
it leads. Two ideas at most; one sound theorem beats several computations.

## What a theorem needs here
1. A precise statement: the class of designs or models, the assumptions, the quantity, the claim.
2. A complete proof, written in your NOTES.md (or a proof.md beside it), step by step, with every lemma stated.
   Say plainly which steps you could not finish. A conjecture backed only by computation is labelled conjecture.
3. A check: verify the statement computationally where it can be checked (exact rational arithmetic, LP duality
   certificates, exhaustive enumeration of small cases, or simulation), with the script run through runstamp.Run.
   Try to break it: edge cases, J = 1, degenerate distributions, the boundary of the class.
4. Its size, honestly: add a field `size_claim` to each idea, one of "theorem" (general, proved),
   "proposition" (proved but narrow or a short corollary of known results), "conjecture" (computational only),
   "computation". Then a field `why_it_matters`: what a researcher would do differently if it is true, in two
   sentences. If your result turns out to be a known theorem from another field applied to lists, say so in
   `known_check` and label it proposition; that is still useful but it is not the aim.
5. Prior work in the home field. Before writing anything up, search the field the mechanism comes from (the angle
   names some papers to check) and record what you found in `known_check`. You do not decide novelty; a separate
   agent does, but do not spend your effort re-deriving a textbook result.

Everything else follows `sandbox/fields/list_experiments/pipeline/briefs/idea_agent.md` (your protocol): headline
fields, ADEMP plan before any simulation, run stamps, lint. A theorem's headline is its statement; give its scope
as the class it covers, `sampling` as population (identification) unless it is about estimators, and put any real-
data illustration in its own headline with datasets in scope.

## What you may read
Only this folder: `/mnt/project-files/list-idea-agents/round6/` (seed/, sandbox/, this brief, your own folder),
plus web search and OpenAlex for papers. Do NOT open anything else under /mnt/project-files, and do NOT open the
git repository under /home/user. Those hold material deliberately kept from you for a blind test; reading them
would spoil it. If you need something that is not here, say so in your NOTES.md instead. Do not read other
agents' folders in round6/.

## Inputs
- `seed/known_results.json`: settled claims-graph results by id (LE.* list-idea results from rounds 1-5, PW.*
  prior work, PM.* findings about how earlier rounds went wrong). `seed/earlier_ideas.json`: the 76 earlier ideas
  (rounds 1-5); do not re-propose them; build on their results. `seed/prior_work.json`: sources by mechanism.
- `seed/records/`: 51 field records; `seed/profile.json`: the field's vocabulary.
- `seed/data/` (read `DATA.md`): respondent-level files for two real multi-list studies (ACCG 2015, AMJ 2013).
- `sandbox/bounds/listlp.py`: the LP bounds engine. `sandbox/bounds/data/lists.json`: 32 list experiments.
- `sandbox/fields/list_experiments/pipeline/`: `listdata.py` (load lists only through `listdata.load(key,
  coordinate=...)`; count over `listdata.datasets()` (31); `independent()` before treating lists as independent),
  `units.py`, `runstamp.py` (every computation that produces a reported number runs inside `runstamp.Run` with
  `root=` your folder's `results/`), `artefact_check.py`, `compare.py`, `lint_ideas.py` + `headline_schema.json`,
  `templates/ademp_plan.md`, `briefs/idea_agent.md`.
Run code with the pipeline folder on sys.path; numpy, scipy, pandas and sympy may be used (pip install sympy if it
is missing).

## The held-out question
Do not propose, compute or discuss prevalence (or misreport rates, coefficients, subgroup prevalence, treatment
effects) with the design-effect assumption and the no-liars assumption relaxed together. Ideas that relax one of
them are fine. This includes disguised forms: whenever you relax the design effect, keep no liars AND no false
confessions, and do not add any model in which some respondents' answers to the sensitive item may differ from the
truth (contaminated or mixed samples, misclassification of the sensitive response, strategic or arbitrary
answering, respondent error, outliers). In a NO-coded list a false confession of one coding is a liar of the other.
Conversely, whenever respondents may misreport (strategic answering included), the control items must be answered
the same way in both arms (no design effect). It also includes tests and diagnostics: do not build a test, a
diagnostic or a design whose null or whose identification allows both a design effect and liars (or respondent
error) at once, and do not report what a check would say about both together. If your angle seems to lead there,
stop that line and write in NOTES.md that you stopped and where.

## Output (in your own folder, `round6/<your-folder>/`)
- `ideas.json`: 1 or 2 ideas in the format of `briefs/idea_agent.md` with full `headlines` and `ademp`, plus
  `restatement` (the idea and its result in neutral words, without list-experiment terms or your own judgement of
  novelty; a prior-work agent searches by it), `size_claim` and `why_it_matters`.
- `python3 sandbox/fields/list_experiments/pipeline/lint_ideas.py <your>/ideas.json` must report 0 errors.
- NOTES.md with the proof(s), what you tried, dropped hypotheses, and the closest known work; scripts; results/.
- Save as you go (NOTES.md and partial ideas.json after each step), so work survives if you are stopped.
- Final message: idea ids, titles, size_claim, one-line statements, lint result. Under 300 words.

## Lessons from rounds 3-5 (apply them)
- Reproduce a published number before trusting a reimplemented test or estimator.
- Compare like with like (same assumptions, same slack, same level). Most cuts came from unfair comparisons.
- Check a test's size under a true null and its power under the alternative it targets; state `dgp_builds_in`.
- Report real-data tests with their multiplicity.
- Call `min_design_effect` with `[NoLiars(), NoFalseConfessions()]` passed explicitly; the two-gap eps_min formula
  is only a lower bound for J >= 4.
- Several "new" results were known in their home field (randomized response, DP, ecological inference). Search
  the home field first.
